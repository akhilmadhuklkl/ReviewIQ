$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
$fixture = Join-Path $repo "test-fixtures\sample-review.json"
if (-not (Test-Path $fixture)) { throw "Seed fixture not found: $fixture" }
Write-Host "Seed fixture ready: $fixture"
Write-Host "The current local seed is a review payload fixture; database seeding will be wired when persistent demo accounts are enabled."
