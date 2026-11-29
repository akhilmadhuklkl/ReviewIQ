$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Push-Location $repo
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue backend\__pycache__, backend\app\__pycache__, backend\tests\__pycache__, frontend\dist
Pop-Location
Write-Host "Removed generated local build/test artifacts. Docker volumes were preserved."
