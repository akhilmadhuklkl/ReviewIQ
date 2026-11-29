$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Push-Location $repo
python -m pytest backend/tests/test_staging_acceptance.py backend/tests/test_review_pipeline_e2e.py -q -p no:langsmith -p no:asyncio
Pop-Location
Write-Host "Automated representative acceptance passed. Run GET /health and GET /ready against the deployed staging API and attach the sign-off before production launch."
