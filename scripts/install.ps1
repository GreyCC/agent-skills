param(
    [ValidateSet("all", "windows", "minimal")]
    [string]$Profile = "all",
    [string[]]$Targets = @("codex", "antigravity"),
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$SkillsRoot = Join-Path $RepoRoot "skills"

$TargetPaths = @{
    "codex"       = Join-Path $env:USERPROFILE ".codex\skills"
    "antigravity" = Join-Path $env:USERPROFILE ".gemini\antigravity\skills"
    "agents"      = Join-Path $env:USERPROFILE ".agents\skills"
}

$AllowedGroups = switch ($Profile) {
    "all"     { @("00-core", "01-ideation-battle", "02-experiment-runner", "03-documentary") }
    "windows" { @("00-core", "01-ideation-battle", "02-experiment-runner", "03-documentary") }
    "minimal" { @("00-core", "01-ideation-battle", "02-experiment-runner") }
}

function Get-SkillDirs {
    $found = @()
    foreach ($grp in $AllowedGroups) {
        $grpPath = Join-Path $SkillsRoot $grp
        if (-not (Test-Path $grpPath)) { continue }
        if (Test-Path (Join-Path $grpPath "SKILL.md")) {
            $found += (Get-Item $grpPath)
        } else {
            foreach ($sub in Get-ChildItem -Path $grpPath -Directory) {
                if (Test-Path (Join-Path $sub.FullName "SKILL.md")) {
                    $found += $sub
                }
            }
        }
    }
    if ($Profile -ne "minimal") { $found += Get-Item (Join-Path $SkillsRoot "bestpaper-writing") }
    return $found
}

if (($Targets -contains "codex") -and ($Targets -contains "agents")) {
    throw "Choose one Codex discovery root, codex or agents."
}
$skillDirs = Get-SkillDirs
Write-Host "Found $($skillDirs.Count) skill(s) for profile '$Profile'."

foreach ($t in $Targets) {
    if (-not $TargetPaths.ContainsKey($t)) {
        Write-Warning "Unknown target '$t', skipping."
        continue
    }
    $destBase = $TargetPaths[$t]
    if (-not $DryRun -and -not (Test-Path $destBase)) {
        New-Item -ItemType Directory -Path $destBase -Force | Out-Null
    }
    Write-Host "`nTarget: $t -> $destBase"
    foreach ($sd in $skillDirs) {
        $linkPath = Join-Path $destBase $sd.Name
        if ($t -in @("codex","agents")) {
            $other = if ($t -eq "codex") { "agents" } else { "codex" }
            $aliasPath = Join-Path $TargetPaths[$other] $sd.Name
            if (Test-Path -LiteralPath $aliasPath) { throw "Duplicate discovery risk at $aliasPath" }
        }
        $existing = Get-Item -LiteralPath $linkPath -Force -ErrorAction SilentlyContinue
        if ($existing) {
            if ($existing.LinkType -eq "Junction" -and $existing.Target -contains $sd.FullName) {
                Write-Host "  [KEEP] $linkPath"
                continue
            }
            throw "Conflict at $linkPath. Preserve and inspect it before linking."
        }
        if ($DryRun) {
            Write-Host "  [DRY-RUN] JUNCTION $linkPath -> $($sd.FullName)"
            continue
        }
        New-Item -ItemType Junction -Path $linkPath -Target $sd.FullName | Out-Null
        Write-Host "  [LINKED] $($sd.Name) -> $($sd.FullName)"
    }
}

Write-Host "`nDone. Run 'git pull' inside $RepoRoot to update all linked agents."
