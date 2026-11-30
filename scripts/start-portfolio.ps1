$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$backendPort = 18001
$frontendPort = 5174

foreach ($port in @($backendPort, $frontendPort)) {
  $listener = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
  if ($listener) {
    $owners = ($listener | Select-Object -ExpandProperty OwningProcess -Unique) -join ', '
    throw "Port $port is already in use by process $owners. Stop the stale service before starting ReviewIQ."
  }
}

$backend = Start-Process -FilePath 'python' -ArgumentList '-m','uvicorn','app.main:app','--host','::1','--port',$backendPort -WorkingDirectory (Join-Path $root 'backend') -PassThru
$frontend = Start-Process -FilePath 'npm.cmd' -ArgumentList 'start' -WorkingDirectory (Join-Path $root 'frontend') -PassThru
Start-Sleep -Seconds 3

$activePorts = Get-NetTCPConnection -LocalPort $backendPort,$frontendPort -ErrorAction SilentlyContinue
if (($activePorts.LocalPort | Sort-Object -Unique) -notcontains $backendPort -or ($activePorts.LocalPort | Sort-Object -Unique) -notcontains $frontendPort) {
  throw "ReviewIQ did not start both services. Backend PID: $($backend.Id); frontend PID: $($frontend.Id)."
}

Write-Host "ReviewIQ backend started on http://localhost:$backendPort (PID $($backend.Id))"
Write-Host "ReviewIQ frontend started on http://localhost:$frontendPort (PID $($frontend.Id))"
Write-Host "Portfolio demo: http://localhost:$frontendPort/?demo=1"
