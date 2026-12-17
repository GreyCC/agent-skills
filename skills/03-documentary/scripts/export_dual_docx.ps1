param(
    [Parameter(Mandatory = $true)]
    [string]$InputDocx,
    [string]$SupervisorSuffix = "_Supervisor_Printout",
    [string]$TipSuffix = "_IEEE_TIP_Format",
    [string]$VenueName = "IEEE Transactions on Image Processing",
    [string[]]$ExtraBannedTerms = @()
)

$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

$resolvedInput = (Resolve-Path -Path $InputDocx).Path
$dir = Split-Path -Path $resolvedInput -Parent
$stem = [System.IO.Path]::GetFileNameWithoutExtension($resolvedInput)

$supDocx = Join-Path $dir ($stem + $SupervisorSuffix + ".docx")
$tipDocx = Join-Path $dir ($stem + $TipSuffix + ".docx")

# Check for Microsoft Office lock files
foreach ($p in @($resolvedInput, $supDocx, $tipDocx)) {
    $lockFile = Join-Path (Split-Path $p -Parent) ("~$" + (Split-Path $p -Leaf))
    if (Test-Path $lockFile) {
        throw "Office lock file detected: $lockFile. Please close the open Word document before running."
    }
}

$verLabel = "draft"
if ($stem -match "(v\d+)") {
    $verLabel = $Matches[1]
}

$wNs = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

function Save-XmlEntry {
    param($zipObj, [string]$entryName, [xml]$xmlDoc)
    $oldEntry = $zipObj.GetEntry($entryName)
    if ($oldEntry) { $oldEntry.Delete() }
    $newEntry = $zipObj.CreateEntry($entryName)
    $mem = New-Object System.IO.MemoryStream
    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    $sw = New-Object System.IO.StreamWriter($mem, $utf8NoBom)
    $xmlDoc.Save($sw)
    $sw.Flush()
    $mem.Position = 0
    $s = $newEntry.Open()
    $mem.CopyTo($s)
    $s.Close()
    $sw.Close()
    $mem.Dispose()
}

function Read-XmlEntry {
    param($zipObj, [string]$entryName)
    $e = $zipObj.GetEntry($entryName)
    if (-not $e) { return $null }
    $r = New-Object System.IO.StreamReader($e.Open(), [System.Text.Encoding]::UTF8)
    [xml]$xd = $r.ReadToEnd()
    $r.Close()
    return $xd
}

function Set-Attr {
    param($el, [string]$localName, [string]$val)
    $el.SetAttribute($localName, $wNs, $val) | Out-Null
}

function Ensure-Child {
    param([xml]$doc, $parent, [string]$localName)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $child = $parent.SelectSingleNode("w:$localName", $nsMgr)
    if (-not $child) {
        $child = $doc.CreateElement("w", $localName, $wNs)
        $parent.AppendChild($child) | Out-Null
    }
    return $child
}

function Get-NodeText {
    param([xml]$doc, $node)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $nsMgr.AddNamespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
    return (($node.SelectNodes(".//w:t | .//m:t", $nsMgr) | ForEach-Object { $_.InnerText }) -join "").Trim()
}

function Set-RunsStyle {
    param(
        [xml]$doc,
        $container,
        [int]$newSz,
        [int]$consolasSz = -1,
        [string]$forceColor = "",
        [bool]$clearBold = $false,
        [bool]$forceBold = $false
    )
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    foreach ($r in $container.SelectNodes(".//w:r", $nsMgr)) {
        $rPr = Ensure-Child -doc $doc -parent $r -localName "rPr"
        $rFonts = $rPr.SelectSingleNode("w:rFonts", $nsMgr)
        $targetSz = $newSz
        if ($consolasSz -gt 0 -and $rFonts -and $rFonts.ascii -eq "Consolas") {
            $targetSz = $consolasSz
        }
        $szEl = Ensure-Child -doc $doc -parent $rPr -localName "sz"
        Set-Attr $szEl "val" "$targetSz"
        $szCsEl = $rPr.SelectSingleNode("w:szCs", $nsMgr)
        if ($szCsEl) { Set-Attr $szCsEl "val" "$targetSz" }
        if ($forceColor -ne "") {
            $cEl = Ensure-Child -doc $doc -parent $rPr -localName "color"
            Set-Attr $cEl "val" $forceColor
        }
        if ($clearBold) {
            $bEl = $rPr.SelectSingleNode("w:b", $nsMgr)
            if ($bEl) { $rPr.RemoveChild($bEl) | Out-Null }
        }
        if ($forceBold) {
            Ensure-Child -doc $doc -parent $rPr -localName "b" | Out-Null
        }
    }
}

function Rescale-Table {
    param([xml]$doc, $tbl, [int[]]$newWidths)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $cols = $tbl.SelectNodes("w:tblGrid/w:gridCol", $nsMgr)
    for ($ci = 0; $ci -lt $cols.Count -and $ci -lt $newWidths.Count; $ci++) {
        $cols[$ci].SetAttribute("w", $wNs, "$($newWidths[$ci])") | Out-Null
    }
    foreach ($tr in $tbl.SelectNodes("w:tr", $nsMgr)) {
        $tcs = $tr.SelectNodes("w:tc", $nsMgr)
        for ($ci = 0; $ci -lt $tcs.Count -and $ci -lt $newWidths.Count; $ci++) {
            $tcPr = Ensure-Child -doc $doc -parent $tcs[$ci] -localName "tcPr"
            $tcW = Ensure-Child -doc $doc -parent $tcPr -localName "tcW"
            Set-Attr $tcW "w" "$($newWidths[$ci])"
            Set-Attr $tcW "type" "dxa"
        }
    }
}

function Rescale-TableToTotal {
    param([xml]$doc, $tbl, [int]$targetTotal)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $cols = $tbl.SelectNodes("w:tblGrid/w:gridCol", $nsMgr)
    $origSum = 0
    foreach ($c in $cols) { $origSum += [int]$c.w }
    if ($origSum -le 0 -or $cols.Count -eq 0) { return }
    $wArr = @()
    $acc = 0
    for ($ci = 0; $ci -lt $cols.Count; $ci++) {
        if ($ci -eq ($cols.Count - 1)) {
            $nw = $targetTotal - $acc
        } else {
            $nw = [int][Math]::Round(([int]$cols[$ci].w / $origSum) * $targetTotal)
            $acc += $nw
        }
        $wArr += $nw
    }
    Rescale-Table -doc $doc -tbl $tbl -newWidths $wArr
}

function Test-TabEquationParagraph {
    param([xml]$doc, $p)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $cTab = $p.SelectSingleNode("w:pPr/w:tabs/w:tab[@w:val='center']", $nsMgr)
    $rTab = $p.SelectSingleNode("w:pPr/w:tabs/w:tab[@w:val='right']", $nsMgr)
    return ($null -ne $cTab -and $null -ne $rTab)
}

function Update-TabEquationParagraph {
    param([xml]$doc, $p, [int]$centerPos, [int]$rightPos, [int]$normalSz, [int]$longSz, [int]$lineVal, [int]$beforeAfter)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $cTab = $p.SelectSingleNode("w:pPr/w:tabs/w:tab[@w:val='center']", $nsMgr)
    $rTab = $p.SelectSingleNode("w:pPr/w:tabs/w:tab[@w:val='right']", $nsMgr)
    Set-Attr $cTab "pos" "$centerPos"
    Set-Attr $rTab "pos" "$rightPos"
    $txt = Get-NodeText -doc $doc -node $p
    $useSz = if ($txt.Length -gt 95) { $longSz } else { $normalSz }
    Set-RunsStyle -doc $doc -container $p -newSz $useSz -forceColor "000000"
    $pPr = Ensure-Child -doc $doc -parent $p -localName "pPr"
    $ind = $pPr.SelectSingleNode("w:ind", $nsMgr)
    if ($ind) { $pPr.RemoveChild($ind) | Out-Null }
    $sp = Ensure-Child -doc $doc -parent $pPr -localName "spacing"
    Set-Attr $sp "before" "$beforeAfter"
    Set-Attr $sp "after" "$beforeAfter"
    Set-Attr $sp "line" "$lineVal"
    Set-Attr $sp "lineRule" "auto"
}

function Test-EquationTable {
    param([xml]$doc, $tbl)
    $nsMgr = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
    $nsMgr.AddNamespace("w", $wNs)
    $cols = $tbl.SelectNodes("w:tblGrid/w:gridCol", $nsMgr)
    $rows = $tbl.SelectNodes("w:tr", $nsMgr)
    if ($cols.Count -ne 2 -or $rows.Count -ne 1) { return $false }
    $cells = $rows[0].SelectNodes("w:tc", $nsMgr)
    if ($cells.Count -ne 2) { return $false }
    $c2Text = Get-NodeText -doc $doc -node $cells[1]
    return ($c2Text -match "^\(\d+\)$")
}

function New-SectPr {
    param(
        [xml]$doc,
        [int]$numCols,
        [string]$secType = "",
        $clonedRefs = @(),
        [int]$top = 1080,
        [int]$right = 900,
        [int]$bottom = 1440,
        [int]$left = 900,
        [int]$header = 540,
        [int]$footer = 720,
        [int]$colSpace = 360
    )
    $sp = $doc.CreateElement("w", "sectPr", $wNs)
    foreach ($refNode in $clonedRefs) {
        $sp.AppendChild($doc.ImportNode($refNode, $true)) | Out-Null
    }
    if ($secType -ne "") {
        $tp = $doc.CreateElement("w", "type", $wNs)
        Set-Attr $tp "val" $secType
        $sp.AppendChild($tp) | Out-Null
    }
    $pgSz = $doc.CreateElement("w", "pgSz", $wNs)
    Set-Attr $pgSz "w" "12240"
    Set-Attr $pgSz "h" "15840"
    $sp.AppendChild($pgSz) | Out-Null
    $pgMar = $doc.CreateElement("w", "pgMar", $wNs)
    Set-Attr $pgMar "top" "$top"
    Set-Attr $pgMar "right" "$right"
    Set-Attr $pgMar "bottom" "$bottom"
    Set-Attr $pgMar "left" "$left"
    Set-Attr $pgMar "header" "$header"
    Set-Attr $pgMar "footer" "$footer"
    Set-Attr $pgMar "gutter" "0"
    $sp.AppendChild($pgMar) | Out-Null
    $cols = $doc.CreateElement("w", "cols", $wNs)
    if ($numCols -eq 2) {
        Set-Attr $cols "num" "2"
        Set-Attr $cols "space" "$colSpace"
    } else {
        Set-Attr $cols "num" "1"
        Set-Attr $cols "space" "720"
    }
    $sp.AppendChild($cols) | Out-Null
    $dg = $doc.CreateElement("w", "docGrid", $wNs)
    Set-Attr $dg "linePitch" "240"
    $sp.AppendChild($dg) | Out-Null
    return $sp
}

# ============================================================================
# 1. BUILD SUPERVISOR PRINTOUT EDITION
# ============================================================================
Copy-Item -Path $resolvedInput -Destination $supDocx -Force
$zipSup = [System.IO.Compression.ZipFile]::Open($supDocx, [System.IO.Compression.ZipArchiveMode]::Update)

$hdrSup = Read-XmlEntry -zipObj $zipSup -entryName "word/header1.xml"
if ($hdrSup) {
    $hNs = New-Object System.Xml.XmlNamespaceManager($hdrSup.NameTable)
    $hNs.AddNamespace("w", $wNs)
    $ht = $hdrSup.SelectSingleNode("//w:t", $hNs)
    if ($ht) { $ht.InnerText = "$VenueName | Supervisor Printout Draft ($verLabel)" }
    Set-RunsStyle -doc $hdrSup -container $hdrSup.DocumentElement -newSz 20
    Save-XmlEntry -zipObj $zipSup -entryName "word/header1.xml" -xmlDoc $hdrSup
}

$ftrSup = Read-XmlEntry -zipObj $zipSup -entryName "word/footer1.xml"
if ($ftrSup) {
    Set-RunsStyle -doc $ftrSup -container $ftrSup.DocumentElement -newSz 20
    Save-XmlEntry -zipObj $zipSup -entryName "word/footer1.xml" -xmlDoc $ftrSup
}

$xmlSup = Read-XmlEntry -zipObj $zipSup -entryName "word/document.xml"
$nsSup = New-Object System.Xml.XmlNamespaceManager($xmlSup.NameTable)
$nsSup.AddNamespace("w", $wNs)
$bodySup = $xmlSup.SelectSingleNode("//w:body", $nsSup)

$sectSup = $bodySup.SelectSingleNode("w:sectPr", $nsSup)
$pgMarSup = $sectSup.SelectSingleNode("w:pgMar", $nsSup)
Set-Attr $pgMarSup "top" "1440"
Set-Attr $pgMarSup "right" "1440"
Set-Attr $pgMarSup "bottom" "1440"
Set-Attr $pgMarSup "left" "1440"

for ($i = 0; $i -lt $bodySup.ChildNodes.Count; $i++) {
    $node = $bodySup.ChildNodes[$i]
    if ($node.LocalName -eq "p") {
        $text = Get-NodeText -doc $xmlSup -node $node
        if ($text -eq "") { continue }
        $pPr = Ensure-Child -doc $xmlSup -parent $node -localName "pPr"
        $sp = Ensure-Child -doc $xmlSup -parent $pPr -localName "spacing"

        if ($i -eq 0) {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 36
            Set-Attr $sp "line" "300"
            Set-Attr $sp "lineRule" "auto"
            Set-Attr $sp "after" "140"
        }
        elseif ($i -eq 1 -and ($text -match "^Target Venue:" -or $text -match "Draft")) {
            $tSub = $node.SelectSingleNode(".//w:t", $nsSup)
            if ($tSub) {
                $tSub.InnerText = [regex]::Replace($tSub.InnerText, "\([^)]*Draft[^)]*\)", "(Supervisor Printout Draft, $verLabel)")
            }
            Set-RunsStyle -doc $xmlSup -container $node -newSz 22
            Set-Attr $sp "after" "260"
        }
        elseif ($text -match "^(ABSTRACT|REFERENCES|APPENDIX|[IVX]+\.\s+)") {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 27
            Set-Attr $sp "before" "320"
            Set-Attr $sp "after" "140"
        }
        elseif ($text -match "^[A-Z]\.\s+") {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 25
            Set-Attr $sp "before" "240"
            Set-Attr $sp "after" "100"
        }
        elseif ($text -match "^Fig\.\s+\d+\." -or $text -match "^TABLE\s+[IVX]+") {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 21 -consolasSz 19
            Set-Attr $sp "line" "300"
            Set-Attr $sp "lineRule" "auto"
            if ($text -match "^Fig\.") {
                Set-Attr $sp "before" "100"
                Set-Attr $sp "after" "200"
            } else {
                Set-Attr $sp "before" "140"
                Set-Attr $sp "after" "100"
            }
        }
        elseif (Test-TabEquationParagraph -doc $xmlSup -p $node) {
            Update-TabEquationParagraph -doc $xmlSup -p $node -centerPos 4680 -rightPos 9360 -normalSz 24 -longSz 21 -lineVal 260 -beforeAfter 120
        }
        else {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 24 -consolasSz 22
            Set-Attr $sp "line" "360"
            Set-Attr $sp "lineRule" "auto"
            Set-Attr $sp "after" "140"
        }
    }
    elseif ($node.LocalName -eq "tbl") {
        Rescale-TableToTotal -doc $xmlSup -tbl $node -targetTotal 9360
        $cols = $node.SelectNodes("w:tblGrid/w:gridCol", $nsSup)
        if (Test-EquationTable -doc $xmlSup -tbl $node) {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 24 -consolasSz 22
        }
        elseif ($cols.Count -ge 3) {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 19 -consolasSz 17
            foreach ($p in $node.SelectNodes(".//w:p", $nsSup)) {
                $pPr = Ensure-Child -doc $xmlSup -parent $p -localName "pPr"
                $sp = Ensure-Child -doc $xmlSup -parent $pPr -localName "spacing"
                Set-Attr $sp "line" "276"
                Set-Attr $sp "lineRule" "auto"
            }
        }
        elseif ($cols.Count -eq 2) {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 21 -consolasSz 19
            foreach ($p in $node.SelectNodes(".//w:p", $nsSup)) {
                $pPr = Ensure-Child -doc $xmlSup -parent $p -localName "pPr"
                $sp = Ensure-Child -doc $xmlSup -parent $pPr -localName "spacing"
                Set-Attr $sp "line" "276"
                Set-Attr $sp "lineRule" "auto"
            }
        }
        else {
            Set-RunsStyle -doc $xmlSup -container $node -newSz 21 -consolasSz 19
            foreach ($p in $node.SelectNodes(".//w:p", $nsSup)) {
                $pPr = Ensure-Child -doc $xmlSup -parent $p -localName "pPr"
                $sp = Ensure-Child -doc $xmlSup -parent $pPr -localName "spacing"
                Set-Attr $sp "line" "300"
                Set-Attr $sp "lineRule" "auto"
            }
        }
    }
}

Save-XmlEntry -zipObj $zipSup -entryName "word/document.xml" -xmlDoc $xmlSup
$zipSup.Dispose()

# ============================================================================
# 2. BUILD IEEE TWO-COLUMN EDITION
# ============================================================================
Copy-Item -Path $resolvedInput -Destination $tipDocx -Force
$zipTip = [System.IO.Compression.ZipFile]::Open($tipDocx, [System.IO.Compression.ZipArchiveMode]::Update)

$hdrTip = Read-XmlEntry -zipObj $zipTip -entryName "word/header1.xml"
if ($hdrTip) {
    $hNs = New-Object System.Xml.XmlNamespaceManager($hdrTip.NameTable)
    $hNs.AddNamespace("w", $wNs)
    $ht = $hdrTip.SelectSingleNode("//w:t", $hNs)
    if ($ht) { $ht.InnerText = "$($VenueName.ToUpperInvariant()) (PREPRINT DRAFT, $verLabel)" }
    Set-RunsStyle -doc $hdrTip -container $hdrTip.DocumentElement -newSz 16
    Save-XmlEntry -zipObj $zipTip -entryName "word/header1.xml" -xmlDoc $hdrTip
}

$ftrTip = Read-XmlEntry -zipObj $zipTip -entryName "word/footer1.xml"
if ($ftrTip) {
    Set-RunsStyle -doc $ftrTip -container $ftrTip.DocumentElement -newSz 16
    Save-XmlEntry -zipObj $zipTip -entryName "word/footer1.xml" -xmlDoc $ftrTip
}

$xmlTip = Read-XmlEntry -zipObj $zipTip -entryName "word/document.xml"
$nsTip = New-Object System.Xml.XmlNamespaceManager($xmlTip.NameTable)
$nsTip.AddNamespace("w", $wNs)
$bodyTip = $xmlTip.SelectSingleNode("//w:body", $nsTip)

$origSect = $bodyTip.SelectSingleNode("w:sectPr", $nsTip)
$clonedRefs = @($origSect.SelectNodes("w:headerReference | w:footerReference", $nsTip))

$pTitle = $bodyTip.ChildNodes[0]
$pTitlePr = Ensure-Child -doc $xmlTip -parent $pTitle -localName "pPr"
$spTitle = Ensure-Child -doc $xmlTip -parent $pTitlePr -localName "spacing"
Set-Attr $spTitle "after" "120"
Set-Attr $spTitle "line" "260"
Set-Attr $spTitle "lineRule" "auto"
Set-RunsStyle -doc $xmlTip -container $pTitle -newSz 48 -forceColor "000000"

$headerEndNode = $pTitle
$bodyStartIndex = 1
if ($bodyTip.ChildNodes.Count -gt 1 -and $bodyTip.ChildNodes[1].LocalName -eq "p") {
    $subText = Get-NodeText -doc $xmlTip -node $bodyTip.ChildNodes[1]
    if ($subText -match "^Target Venue:" -or $subText -match "Draft") {
        $pSub = $bodyTip.ChildNodes[1]
        $tSub = $pSub.SelectSingleNode(".//w:t", $nsTip)
        if ($tSub) {
            $tSub.InnerText = [regex]::Replace($tSub.InnerText, "\([^)]*Draft[^)]*\)", "(IEEE Two-Column Format Draft, $verLabel)")
        }
        $pSubPr = Ensure-Child -doc $xmlTip -parent $pSub -localName "pPr"
        $spSub = Ensure-Child -doc $xmlTip -parent $pSubPr -localName "spacing"
        Set-Attr $spSub "after" "200"
        Set-RunsStyle -doc $xmlTip -container $pSub -newSz 20
        $headerEndNode = $pSub
        $bodyStartIndex = 2
    }
}

$absPara = $null
for ($i = $bodyStartIndex; $i -lt [Math]::Min($bodyStartIndex + 3, $bodyTip.ChildNodes.Count); $i++) {
    $cand = $bodyTip.ChildNodes[$i]
    if ($cand.LocalName -eq "p") {
        $ct = Get-NodeText -doc $xmlTip -node $cand
        if ($ct -eq "ABSTRACT" -and ($i + 1) -lt $bodyTip.ChildNodes.Count -and $bodyTip.ChildNodes[$i + 1].LocalName -eq "p") {
            $absPara = $bodyTip.ChildNodes[$i + 1]
            $bodyTip.RemoveChild($cand) | Out-Null
            break
        }
        elseif ($ct -match "^Abstract:") {
            $absPara = $cand
            break
        }
    }
}

$hEndPr = Ensure-Child -doc $xmlTip -parent $headerEndNode -localName "pPr"
$hEndPr.AppendChild((New-SectPr -doc $xmlTip -numCols 1 -clonedRefs $clonedRefs)) | Out-Null

if ($absPara) {
    Set-RunsStyle -doc $xmlTip -container $absPara -newSz 18 -consolasSz 17 -forceColor "000000" -forceBold $true
    $absText = Get-NodeText -doc $xmlTip -node $absPara
    if ($absText -notmatch "^Abstract:") {
        $rAbsPrefix = $xmlTip.CreateElement("w", "r", $wNs)
        $rAbsPr = $xmlTip.CreateElement("w", "rPr", $wNs)
        $rf = $xmlTip.CreateElement("w", "rFonts", $wNs)
        $rf.SetAttribute("ascii", $wNs, "Times New Roman") | Out-Null
        $rf.SetAttribute("hAnsi", $wNs, "Times New Roman") | Out-Null
        $rf.SetAttribute("cs", $wNs, "Times New Roman") | Out-Null
        $rAbsPr.AppendChild($rf) | Out-Null
        $rAbsPr.AppendChild($xmlTip.CreateElement("w", "b", $wNs)) | Out-Null
        $rAbsPr.AppendChild($xmlTip.CreateElement("w", "i", $wNs)) | Out-Null
        $cAbs = $xmlTip.CreateElement("w", "color", $wNs)
        Set-Attr $cAbs "val" "000000"
        $rAbsPr.AppendChild($cAbs) | Out-Null
        $szAbs = $xmlTip.CreateElement("w", "sz", $wNs)
        Set-Attr $szAbs "val" "18"
        $rAbsPr.AppendChild($szAbs) | Out-Null
        $rAbsPrefix.AppendChild($rAbsPr) | Out-Null
        $tAbs = $xmlTip.CreateElement("w", "t", $wNs)
        $tAbs.SetAttribute("xml:space", "preserve") | Out-Null
        $tAbs.InnerText = "Abstract: "
        $rAbsPrefix.AppendChild($tAbs) | Out-Null
        $firstRunAbs = $absPara.SelectSingleNode("w:r", $nsTip)
        $absPara.InsertBefore($rAbsPrefix, $firstRunAbs) | Out-Null
    }
    $pAbsPr = Ensure-Child -doc $xmlTip -parent $absPara -localName "pPr"
    $spAbs = Ensure-Child -doc $xmlTip -parent $pAbsPr -localName "spacing"
    Set-Attr $spAbs "before" "40"
    Set-Attr $spAbs "after" "140"
    Set-Attr $spAbs "line" "228"
    Set-Attr $spAbs "lineRule" "auto"
}

$wideTables = @()
$snapshot = @($bodyTip.ChildNodes)
foreach ($node in $snapshot) {
    if ($node -eq $pTitle -or $node -eq $headerEndNode -or $node -eq $absPara -or $node.LocalName -eq "sectPr") { continue }
    if ($node.LocalName -eq "p") {
        if ($node.SelectSingleNode(".//w:drawing", $nsTip)) {
            $dNs = New-Object System.Xml.XmlNamespaceManager($xmlTip.NameTable)
            $dNs.AddNamespace("wp", "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing")
            $dNs.AddNamespace("a", "http://schemas.openxmlformats.org/drawingml/2006/main")
            foreach ($ext in $node.SelectNodes(".//wp:extent | .//a:ext", $dNs)) {
                $cxOld = [long]$ext.GetAttribute("cx")
                $cyOld = [long]$ext.GetAttribute("cy")
                if ($cxOld -gt 3154680L) {
                    $cyNew = [long][Math]::Round($cyOld * (3154680.0 / $cxOld))
                    $ext.SetAttribute("cx", "3154680")
                    $ext.SetAttribute("cy", "$cyNew")
                }
            }
            continue
        }
        $text = Get-NodeText -doc $xmlTip -node $node
        if ($text -eq "") { continue }
        $pPr = Ensure-Child -doc $xmlTip -parent $node -localName "pPr"
        $sp = Ensure-Child -doc $xmlTip -parent $pPr -localName "spacing"

        if (Test-TabEquationParagraph -doc $xmlTip -p $node) {
            Update-TabEquationParagraph -doc $xmlTip -p $node -centerPos 2520 -rightPos 5040 -normalSz 18 -longSz 16 -lineVal 220 -beforeAfter 80
        }
        elseif ($text -match "^(REFERENCES|APPENDIX|[IVX]+\.\s+)") {
            Set-RunsStyle -doc $xmlTip -container $node -newSz 20 -forceColor "000000"
            Set-Attr $sp "before" "180"
            Set-Attr $sp "after" "80"
            Set-Attr $sp "line" "235"
            Set-Attr $sp "lineRule" "auto"
        }
        elseif ($text -match "^[A-Z]\.\s+") {
            Set-RunsStyle -doc $xmlTip -container $node -newSz 20 -forceColor "000000" -clearBold $true
            Set-Attr $sp "before" "140"
            Set-Attr $sp "after" "60"
            Set-Attr $sp "line" "235"
            Set-Attr $sp "lineRule" "auto"
        }
        elseif ($text -match "^Fig\.\s+\d+\." -or $text -match "^TABLE\s+[IVX]+") {
            Set-RunsStyle -doc $xmlTip -container $node -newSz 16 -consolasSz 15 -forceColor "000000"
            Set-Attr $sp "line" "220"
            Set-Attr $sp "lineRule" "auto"
            if ($text -match "^Fig\.") {
                Set-Attr $sp "before" "60"
                Set-Attr $sp "after" "120"
            } else {
                Set-Attr $sp "before" "100"
                Set-Attr $sp "after" "60"
            }
        }
        elseif ($text -match "^•" -or $text -match "^\d+\.\s+") {
            Set-RunsStyle -doc $xmlTip -container $node -newSz 20 -consolasSz 18 -forceColor "000000"
            Set-Attr $sp "before" "20"
            Set-Attr $sp "after" "40"
            Set-Attr $sp "line" "235"
            Set-Attr $sp "lineRule" "auto"
            $ind = Ensure-Child -doc $xmlTip -parent $pPr -localName "ind"
            Set-Attr $ind "left" "260"
            Set-Attr $ind "hanging" "180"
        }
        else {
            Set-RunsStyle -doc $xmlTip -container $node -newSz 20 -consolasSz 18 -forceColor "000000"
            Set-Attr $sp "before" "0"
            Set-Attr $sp "after" "40"
            Set-Attr $sp "line" "235"
            Set-Attr $sp "lineRule" "auto"
            if ($text -notmatch "^(where\s|Substituting\s|Equation\s|The main contributions|Let\s|Applying\s)") {
                $ind = Ensure-Child -doc $xmlTip -parent $pPr -localName "ind"
                Set-Attr $ind "firstLine" "200"
            }
        }
    }
    elseif ($node.LocalName -eq "tbl") {
        $cols = $node.SelectNodes("w:tblGrid/w:gridCol", $nsTip)
        if (Test-EquationTable -doc $xmlTip -tbl $node) {
            Rescale-Table -doc $xmlTip -tbl $node -newWidths @(4440, 600)
            Set-RunsStyle -doc $xmlTip -container $node -newSz 18 -consolasSz 17 -forceColor "000000"
        }
        elseif ($cols.Count -ge 3) {
            Rescale-TableToTotal -doc $xmlTip -tbl $node -targetTotal 10440
            Set-RunsStyle -doc $xmlTip -container $node -newSz 16 -consolasSz 15
            foreach ($p in $node.SelectNodes(".//w:p", $nsTip)) {
                $pPr = Ensure-Child -doc $xmlTip -parent $p -localName "pPr"
                $sp = Ensure-Child -doc $xmlTip -parent $pPr -localName "spacing"
                Set-Attr $sp "line" "216"
                Set-Attr $sp "lineRule" "auto"
            }
            $wideTables += $node
        }
        elseif ($cols.Count -eq 2) {
            Rescale-TableToTotal -doc $xmlTip -tbl $node -targetTotal 5040
            Set-RunsStyle -doc $xmlTip -container $node -newSz 16 -consolasSz 15
            foreach ($p in $node.SelectNodes(".//w:p", $nsTip)) {
                $pPr = Ensure-Child -doc $xmlTip -parent $p -localName "pPr"
                $sp = Ensure-Child -doc $xmlTip -parent $pPr -localName "spacing"
                Set-Attr $sp "line" "216"
                Set-Attr $sp "lineRule" "auto"
            }
        }
        else {
            Rescale-Table -doc $xmlTip -tbl $node -newWidths @(5040)
            Set-RunsStyle -doc $xmlTip -container $node -newSz 16 -consolasSz 15
            foreach ($p in $node.SelectNodes(".//w:p", $nsTip)) {
                $pPr = Ensure-Child -doc $xmlTip -parent $p -localName "pPr"
                $sp = Ensure-Child -doc $xmlTip -parent $pPr -localName "spacing"
                Set-Attr $sp "line" "220"
                Set-Attr $sp "lineRule" "auto"
            }
        }
    }
}

foreach ($wt in $wideTables) {
    $spanStart = $wt
    $prev = $wt.PreviousSibling
    if ($prev -and $prev.LocalName -eq "p") {
        $pt = Get-NodeText -doc $xmlTip -node $prev
        if ($pt -match "^TABLE\s+[IVX]+") {
            $spanStart = $prev
        }
    }
    $beforeSpan = $spanStart.PreviousSibling
    if ($beforeSpan -and $beforeSpan.LocalName -eq "p") {
        $bPr = Ensure-Child -doc $xmlTip -parent $beforeSpan -localName "pPr"
        if (-not $bPr.SelectSingleNode("w:sectPr", $nsTip)) {
            $bPr.AppendChild((New-SectPr -doc $xmlTip -numCols 2 -secType "continuous")) | Out-Null
        } else {
            $pBrk = $xmlTip.CreateElement("w", "p", $wNs)
            $pBrkPr = $xmlTip.CreateElement("w", "pPr", $wNs)
            $pBrkPr.AppendChild((New-SectPr -doc $xmlTip -numCols 2 -secType "continuous")) | Out-Null
            $pBrk.AppendChild($pBrkPr) | Out-Null
            $bodyTip.InsertBefore($pBrk, $spanStart) | Out-Null
        }
    } else {
        $pBrk = $xmlTip.CreateElement("w", "p", $wNs)
        $pBrkPr = $xmlTip.CreateElement("w", "pPr", $wNs)
        $pBrkPr.AppendChild((New-SectPr -doc $xmlTip -numCols 2 -secType "continuous")) | Out-Null
        $pBrk.AppendChild($pBrkPr) | Out-Null
        $bodyTip.InsertBefore($pBrk, $spanStart) | Out-Null
    }

    $pAfter = $xmlTip.CreateElement("w", "p", $wNs)
    $pAfterPr = $xmlTip.CreateElement("w", "pPr", $wNs)
    $spAfter = $xmlTip.CreateElement("w", "spacing", $wNs)
    Set-Attr $spAfter "before" "0"
    Set-Attr $spAfter "after" "80"
    Set-Attr $spAfter "line" "120"
    Set-Attr $spAfter "lineRule" "auto"
    $pAfterPr.AppendChild($spAfter) | Out-Null
    $rPrAfter = $xmlTip.CreateElement("w", "rPr", $wNs)
    $szAfter = $xmlTip.CreateElement("w", "sz", $wNs)
    Set-Attr $szAfter "val" "4"
    $rPrAfter.AppendChild($szAfter) | Out-Null
    $pAfterPr.AppendChild($rPrAfter) | Out-Null
    $pAfterPr.AppendChild((New-SectPr -doc $xmlTip -numCols 1 -secType "continuous")) | Out-Null
    $pAfter.AppendChild($pAfterPr) | Out-Null
    $bodyTip.InsertAfter($pAfter, $wt) | Out-Null
}

$newFinalSect = New-SectPr -doc $xmlTip -numCols 2 -secType "continuous"
$bodyTip.ReplaceChild($newFinalSect, $origSect) | Out-Null

Save-XmlEntry -zipObj $zipTip -entryName "word/document.xml" -xmlDoc $xmlTip
$zipTip.Dispose()

# ============================================================================
# 3. BUILT-IN VERIFICATION ON BOTH OUTPUTS
# ============================================================================
$checks = @(
    @{ Name = "Em-dash"; Pattern = "—" },
    @{ Name = "En-dash"; Pattern = "–" },
    @{ Name = "Double hyphen"; Pattern = "--" },
    @{ Name = "Semicolon"; Pattern = ";" },
    @{ Name = "Banned word: opaque"; Pattern = "\bopaque\b" },
    @{ Name = "Banned word: novel/revolutionary/groundbreaking"; Pattern = "\b(novel|revolutionary|groundbreaking)\b" },
    @{ Name = "Leaked markup"; Pattern = '(\*|_\{|\^\{|`)' },
    @{ Name = "Unfilled Paste tags"; Pattern = "\[Paste" }
)
foreach ($term in $ExtraBannedTerms) {
    if ($term.Trim() -ne "") {
        $checks += @{ Name = "Extra banned term: $term"; Pattern = [regex]::Escape($term) }
    }
}

$totalFailures = 0
foreach ($outPath in @($supDocx, $tipDocx)) {
    $z = [System.IO.Compression.ZipFile]::OpenRead($outPath)
    foreach ($e in $z.Entries) {
        if ($e.FullName -match "\.(xml|rels)$") {
            $r = New-Object System.IO.StreamReader($e.Open(), [System.Text.Encoding]::UTF8)
            [xml]$testXml = $r.ReadToEnd()
            $r.Close()
        }
    }
    $dx = Read-XmlEntry -zipObj $z -entryName "word/document.xml"
    $hx = Read-XmlEntry -zipObj $z -entryName "word/header1.xml"
    $z.Dispose()

    $dxNs = New-Object System.Xml.XmlNamespaceManager($dx.NameTable)
    $dxNs.AddNamespace("w", $wNs)
    $dxNs.AddNamespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
    $lines = @()
    if ($hx) {
        $hxNs = New-Object System.Xml.XmlNamespaceManager($hx.NameTable)
        $hxNs.AddNamespace("w", $wNs)
        $lines += (($hx.SelectNodes("//w:t", $hxNs) | ForEach-Object { $_.InnerText }) -join "")
    }
    foreach ($n in $dx.SelectSingleNode("//w:body", $dxNs).ChildNodes) {
        $t = ($n.SelectNodes(".//w:t | .//m:t", $dxNs) | ForEach-Object { $_.InnerText }) -join ""
        if ($t.Trim() -ne "") { $lines += $t }
    }
    $fullText = $lines -join "`n"
    $fCount = 0
    foreach ($c in $checks) {
        $m = [regex]::Matches($fullText, $c.Pattern, [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)
        if ($m.Count -gt 0) {
            Write-Output "FAIL [$outPath -> $($c.Name)]: $($m.Count)"
            $fCount++
            $totalFailures++
        }
    }
    $sectCount = $dx.SelectNodes("//w:sectPr", $dxNs).Count
    Write-Output "VERIFIED: $(Split-Path $outPath -Leaf) | Sections=$sectCount | Failures=$fCount"
}

Write-Output "TOTAL FAILURES: $totalFailures"
if ($totalFailures -gt 0) { exit 1 }
