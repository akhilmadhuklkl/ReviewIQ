$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot

if (-not (Test-Path "$repo\.env")) {
    Copy-Item "$repo\.env.example" "$repo\.env"
    Write-Host "Created .env from .env.example; add local credentials before starting services."
}

Push-Location "$repo\backend"
python -m pip install -r requirements.txt
Pop-Location

Push-Location "$repo\frontend"
npm install
Pop-Location
Write-Host "ReviewIQ dependencies are installed."
