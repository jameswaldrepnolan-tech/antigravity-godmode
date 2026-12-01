<#
.SYNOPSIS
    One-command Windows installer for Antigravity Godmode.
.DESCRIPTION
    Clones or updates antigravity-godmode, syncs all skills and deterministic
    engines into ~/.gemini/config/skills/, and verifies installation health
    with skill-studio's Config Doctor (ag_doctor.py).
.EXAMPLE
    irm https://raw.githubusercontent.com/jameswaldrepnolan-tech/antigravity-godmode/main/scripts/install.ps1 | iex
.EXAMPLE
    .\scripts\install.ps1 -InstallDir "$HOME\antigravity-godmode"
#>
[CmdletBinding()]
param(
    [string]$RepoUrl = $(if ($env:GODMODE_REPO_URL) { $env:GODMODE_REPO_URL } else { "https://github.com/jameswaldrepnolan-tech/antigravity-godmode.git" }),
    [string]$InstallDir = $(if ($env:GODMODE_INSTALL_DIR) { $env:GODMODE_INSTALL_DIR } else { Join-Path $HOME "antigravity-godmode" }),
    [string]$SkillsDir = $(if ($env:GODMODE_SKILLS_DIR) { $env:GODMODE_SKILLS_DIR } else { Join-Path $HOME ".gemini\config\skills" }),
    [switch]$SkipDoctor
)

$ErrorActionPreference = "Stop"

function Write-Step {
    param([string]$Message)
    Write-Host "==> $Message" -ForegroundColor Cyan
}

function Find-Python {
    foreach ($cmd in @("python", "python3", "py")) {
        $found = Get-Command $cmd -ErrorAction SilentlyContinue
        if ($found) {
            return $cmd
        }
    }
    return $null
}

Write-Host "Antigravity Godmode Installer (Windows)" -ForegroundColor Green
Write-Host "  Repo:       $RepoUrl"
Write-Host "  InstallDir: $InstallDir"
Write-Host "  SkillsDir:  $SkillsDir"
Write-Host ""

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "git is required but was not found on PATH. Install Git for Windows and retry."
}

if (Test-Path (Join-Path $InstallDir ".git")) {
    Write-Step "Updating existing repository in $InstallDir"
    git -C $InstallDir pull --ff-only
} elseif (Test-Path $InstallDir) {
    throw "Directory '$InstallDir' already exists and is not a git repository. Set GODMODE_INSTALL_DIR or remove it first."
} else {
    Write-Step "Cloning repository into $InstallDir"
    git clone --depth 1 $RepoUrl $InstallDir
}

$sourceSkills = Join-Path $InstallDir "skills"
if (-not (Test-Path $sourceSkills)) {
    throw "Expected skills directory not found at $sourceSkills"
}

Write-Step "Syncing skills into $SkillsDir"
New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null

$skillDirs = Get-ChildItem -Path $sourceSkills -Directory
$syncedCount = 0
foreach ($dir in $skillDirs) {
    $dest = Join-Path $SkillsDir $dir.Name
    if (Test-Path $dest) {
        Remove-Item -Path $dest -Recurse -Force
    }
    Copy-Item -Path $dir.FullName -Destination $dest -Recurse -Force
    $syncedCount++
}
Write-Host "  Synced $syncedCount skills to $SkillsDir" -ForegroundColor Green

$skipDoc = $SkipDoctor.IsPresent -or ($env:GODMODE_SKIP_DOCTOR -eq "1")
if (-not $skipDoc) {
    $py = Find-Python
    $doctor = Join-Path $SkillsDir "skill-studio\scripts\ag_doctor.py"
    if ($py -and (Test-Path $doctor)) {
        Write-Step "Running Config Doctor verification"
        & $py $doctor audit --skills-root $SkillsDir
        & $py $doctor collisions --skills-root $SkillsDir
    } else {
        Write-Warning "Skipping Config Doctor (Python or ag_doctor.py not found)."
    }
}

Write-Host ""
Write-Host "Antigravity Godmode installed successfully!" -ForegroundColor Green
Write-Host "Next step — retrofit any repo with AGENTS.md, rules, hooks, and optional CI:"
Write-Host "  python `"$InstallDir\scripts\bootstrap_repo.py`" --target <path-to-repo> --with-ci" -ForegroundColor Yellow
