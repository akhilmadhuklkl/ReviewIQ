$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$backendPort = 18001
$frontendPort = 5174

foreach ($port in @($backendPort, $frontendPort)) {
  $listener = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
  if ($listener) {
    $ownerIds = $listener | Select-Object -ExpandProperty OwningProcess -Unique
    foreach ($ownerId in $ownerIds) {
      $process = Get-CimInstance Win32_Process -Filter "ProcessId = $ownerId" -ErrorAction SilentlyContinue
      $commandLine = [string]$process.CommandLine
      $isReviewIq = ($port -eq $backendPort -and $commandLine -match 'uvicorn.*app\.main:app') -or ($port -eq $frontendPort -and $commandLine -match 'vite.*5174')
      if ($isReviewIq) {
        Stop-Process -Id $ownerId -Force -ErrorAction SilentlyContinue
      } else {
        throw "Port $port is already in use by unrelated process $ownerId. Stop it before starting ReviewIQ."
      }
    }
  }
}

$backendError = Join-Path $root 'backend\reviewiq-launcher.err.log'
$frontendError = Join-Path $root 'frontend\reviewiq-launcher.err.log'
$backend = Start-Process -FilePath 'python' -ArgumentList '-m','uvicorn','app.main:app','--host','127.0.0.1','--port',$backendPort -WorkingDirectory (Join-Path $root 'backend') -RedirectStandardError $backendError -PassThru
$frontend = Start-Process -FilePath 'npm.cmd' -ArgumentList 'start' -WorkingDirectory (Join-Path $root 'frontend') -RedirectStandardError $frontendError -PassThru
Start-Sleep -Seconds 3

$activePorts = Get-NetTCPConnection -LocalPort $backendPort,$frontendPort -ErrorAction SilentlyContinue
if (($activePorts.LocalPort | Sort-Object -Unique) -notcontains $backendPort -or ($activePorts.LocalPort | Sort-Object -Unique) -notcontains $frontendPort) {
  $backendDetail = (Get-Content $backendError -ErrorAction SilentlyContinue | Select-Object -Last 3) -join ' '
  throw "ReviewIQ did not start both services. Backend PID: $($backend.Id); frontend PID: $($frontend.Id). Backend detail: $backendDetail"
}

Write-Host "ReviewIQ backend started on http://localhost:$backendPort (PID $($backend.Id))"
Write-Host "ReviewIQ frontend started on http://localhost:$frontendPort (PID $($frontend.Id))"
Write-Host "Portfolio demo: http://localhost:$frontendPort/?demo=1"
