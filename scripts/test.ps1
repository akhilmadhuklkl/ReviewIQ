$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Push-Location $repo
python -m pytest -q -p no:langsmith -p no:asyncio
Push-Location frontend
npm run build
Pop-Location
Pop-Location
