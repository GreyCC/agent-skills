param(
    [ValidateSet("all", "windows", "minimal")]
    [string]$Profile = "all",
    [string[]]$Targets = @("codex", "antigravity"),
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$SkillsRoot = Join-Path $RepoRoot "skills"

$CodexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE ".codex" }
$AntigravityHome = if ($env:ANTIGRAVITY_CONFIG_HOME) { $env:ANTIGRAVITY_CONFIG_HOME } else { Join-Path $env:USERPROFILE ".gemini\config" }
$TargetPaths = @{
    "codex"       = Join-Path $CodexHome "skills"
    "antigravity" = Join-Path $AntigravityHome "skills"
    "gemini"      = Join-Path $env:USERPROFILE ".gemini\skills"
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
    foreach ($name in "agent-prompt", "project-markdown") {
        $found += Get-Item -LiteralPath (Join-Path $SkillsRoot $name)
    }
    return $found
}

$Targets = @($Targets | Select-Object -Unique)
if ("agents" -in $Targets -and ($Targets | Where-Object { $_ -ne "agents" })) {
    throw "Choose a shared agents root or dedicated host roots."
}
$skillDirs = Get-SkillDirs
$expected = if ($Profile -eq "minimal") { 7 } else { 9 }
if ($skillDirs.Count -ne $expected) { throw "Incomplete profile $Profile" }
Write-Host "Found $($skillDirs.Count) skill(s) for profile '$Profile'."

# Preflight the whole request before creating anything.
$plan = foreach ($t in $Targets) {
    if (!$TargetPaths.ContainsKey($t)) { throw "Unknown target $t" }
    $destBase = $TargetPaths[$t]
    if ((Test-Path -LiteralPath $destBase) -and !(Test-Path -LiteralPath $destBase -PathType Container)) {
        throw "Invalid root at $destBase"
    }
    foreach ($sd in $skillDirs) {
        if (!(Test-Path -LiteralPath (Join-Path $sd.FullName "SKILL.md") -PathType Leaf)) {
            throw "Missing SKILL.md in $sd"
        }
        $linkPath = Join-Path $destBase $sd.Name
        $aliases = if ($t -eq "agents") { @("codex","gemini","antigravity") } else { @("agents") }
        foreach ($other in $aliases) {
            $aliasPath = Join-Path $TargetPaths[$other] $sd.Name
            if (Get-Item -LiteralPath $aliasPath -Force -ErrorAction SilentlyContinue) {
                throw "Duplicate discovery risk at $aliasPath"
            }
        }
        $existing = Get-Item -LiteralPath $linkPath -Force -ErrorAction SilentlyContinue
        if ($existing) {
            if ($existing.LinkType -in @("Junction","SymbolicLink") -and $existing.Target -contains $sd.FullName) {
                Write-Host "  [KEEP] $linkPath"
                continue
            }
            throw "Conflict at $linkPath. Preserve and inspect it before linking."
        }
        [PSCustomObject]@{Base=$destBase; Path=$linkPath; Source=$sd.FullName}
    }
}
foreach ($item in $plan) {
    if ($DryRun) {
        Write-Host "  [DRY-RUN] $($item.Path) -> $($item.Source)"
        continue
    }
    if (!(Test-Path -LiteralPath $item.Base)) {
        New-Item -ItemType Directory -Path $item.Base -Force | Out-Null
    }
    New-Item -ItemType Junction -Path $item.Path -Target $item.Source | Out-Null
    Write-Host "  [LINKED] $($item.Path) -> $($item.Source)"
}
