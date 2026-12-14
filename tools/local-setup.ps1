# Verdict Picks / Prof H Lab - Windows PC setup (safe to re-run).
# Run in PowerShell:  powershell -ExecutionPolicy Bypass -File local-setup.ps1
# It installs Git, Python, Node.js and FFmpeg if missing, clones the project into $Dir,
# installs the helper packages, and asks for each key that is not set yet.
# Keys are typed into a hidden prompt and stored as Windows user environment variables;
# they are never written into the project folder.
param([string]$Dir = "D:\Claude_Work2\미국구글블로그")
$ErrorActionPreference = "Stop"
$Repo = "https://github.com/actsb/claudefold.git"
$Branch = "claude/sharp-lovelace-n7vhzq"

# 1. Programs
$need = @(
  @{cmd = "git";    id = "Git.Git"},
  @{cmd = "python"; id = "Python.Python.3.12"},
  @{cmd = "node";   id = "OpenJS.NodeJS.LTS"},
  @{cmd = "ffmpeg"; id = "Gyan.FFmpeg"}
)
$installed = $false
foreach ($p in $need) {
  if (-not (Get-Command $p.cmd -ErrorAction SilentlyContinue)) {
    Write-Host "Installing $($p.id) ..."
    winget install -e --id $p.id --accept-source-agreements --accept-package-agreements
    $installed = $true
  }
}
if ($installed) {
  Write-Host "`nPrograms were installed. Close this window, open a new PowerShell, and run this script again." -ForegroundColor Yellow
  exit 0
}

# 2. Project folder
if (Test-Path (Join-Path $Dir ".git")) {
  Write-Host "Project already cloned: updating"
  git -C $Dir checkout $Branch
  git -C $Dir pull --ff-only origin $Branch
} else {
  if ((Test-Path $Dir) -and (Get-ChildItem -Force $Dir | Select-Object -First 1)) {
    Write-Host "$Dir exists and is not empty. Move its files elsewhere (or empty it) and run again." -ForegroundColor Red
    exit 1
  }
  New-Item -ItemType Directory -Force -Path $Dir | Out-Null
  Write-Host "Cloning the project (about 1 GB) ..."
  git clone -c core.autocrlf=false -c core.longpaths=true -b $Branch $Repo $Dir
}

# 3. Helper packages (Pillow for images; Playwright + Chromium for previews; sharp for image tools)
python -m pip install --quiet --upgrade pillow
Push-Location $Dir
if (-not (Test-Path "node_modules\playwright")) { npm install --no-save --no-audit --no-fund playwright sharp }
npx playwright install chromium
Pop-Location

# 4. Settings and keys (user environment variables)
[Environment]::SetEnvironmentVariable("PYTHONUTF8", "1", "User")   # project files are UTF-8
$ff = (Get-Command ffmpeg).Source
[Environment]::SetEnvironmentVariable("FFMPEG", $ff, "User")
$keys = "BLOGGER_CLIENT_ID","BLOGGER_CLIENT_SECRET","BLOGGER_REFRESH_TOKEN",
        "YOUTUBE_CLIENT_ID","YOUTUBE_CLIENT_SECRET","YOUTUBE_REFRESH_TOKEN",
        "GEMINI_API_KEY","GSC_REFRESH_TOKEN"
foreach ($k in $keys) {
  if ([Environment]::GetEnvironmentVariable($k, "User")) { Write-Host "$k : set"; continue }
  $s = Read-Host "$k (paste and press Enter; leave empty to skip)" -AsSecureString
  $v = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($s))
  if ($v) { [Environment]::SetEnvironmentVariable($k, $v.Trim(), "User"); Write-Host "$k : saved" } else { Write-Host "$k : skipped" }
}

Write-Host "`nDone. Open the Claude desktop app, start a new Claude Code session in:" -ForegroundColor Green
Write-Host "  $Dir"
Write-Host "and paste the first message from daily\local-migration.md."
