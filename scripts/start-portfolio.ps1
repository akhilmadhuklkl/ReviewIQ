$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$backendPort = 18001
$frontendPort = 5174
$workerCommand = 'celery.*app\.celery_app\.celery.*worker'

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
$workerError = Join-Path $root 'backend\reviewiq-worker.err.log'
$staleWorkers = @()
try {
  $staleWorkers = Get-CimInstance Win32_Process -ErrorAction Stop | Where-Object { [string]$_.CommandLine -match $workerCommand }
} catch {
  Write-Warning "Could not inspect existing worker command lines; stale-worker cleanup skipped."
}
foreach ($worker in $staleWorkers) {
  Stop-Process -Id $worker.ProcessId -Force -ErrorAction SilentlyContinue
}
$backend = Start-Process -FilePath 'python' -ArgumentList '-m','uvicorn','app.main:app','--host','127.0.0.1','--port',$backendPort -WorkingDirectory (Join-Path $root 'backend') -RedirectStandardError $backendError -PassThru
$worker = Start-Process -FilePath 'python' -ArgumentList '-m','celery','-A','app.celery_app.celery','worker','--loglevel=info','--pool=solo','-Q','reviews' -WorkingDirectory (Join-Path $root 'backend') -RedirectStandardError $workerError -PassThru
$frontend = Start-Process -FilePath 'npm.cmd' -ArgumentList 'start' -WorkingDirectory (Join-Path $root 'frontend') -RedirectStandardError $frontendError -PassThru
Start-Sleep -Seconds 3

$activePorts = Get-NetTCPConnection -LocalPort $backendPort,$frontendPort -ErrorAction SilentlyContinue
if (($activePorts.LocalPort | Sort-Object -Unique) -notcontains $backendPort -or ($activePorts.LocalPort | Sort-Object -Unique) -notcontains $frontendPort) {
  $backendDetail = (Get-Content $backendError -ErrorAction SilentlyContinue | Select-Object -Last 3) -join ' '
  throw "ReviewIQ did not start frontend/backend. Backend PID: $($backend.Id); worker PID: $($worker.Id); frontend PID: $($frontend.Id). Backend detail: $backendDetail"
}

Start-Sleep -Seconds 2
if ($worker.HasExited) {
  $workerDetail = (Get-Content $workerError -ErrorAction SilentlyContinue | Select-Object -Last 5) -join ' '
  throw "ReviewIQ Celery worker exited during startup. Worker detail: $workerDetail"
}

Write-Host "ReviewIQ backend started on http://localhost:$backendPort (PID $($backend.Id))"
Write-Host "ReviewIQ review worker started (PID $($worker.Id))"
Write-Host "ReviewIQ frontend started on http://localhost:$frontendPort (PID $($frontend.Id))"
Write-Host "Portfolio demo: http://localhost:$frontendPort/?demo=1"
