$ErrorActionPreference = 'Stop'
$backendPort = 18001
$listener = Get-NetTCPConnection -LocalPort $backendPort -ErrorAction SilentlyContinue
if ($listener) {
  $owners = ($listener | Select-Object -ExpandProperty OwningProcess -Unique) -join ', '
  throw "Backend port $backendPort is already in use by process $owners. Stop it before starting ReviewIQ."
}
Set-Location (Join-Path $PSScriptRoot '..\backend')
python -m uvicorn app.main:app --host 127.0.0.1 --port $backendPort --reload
