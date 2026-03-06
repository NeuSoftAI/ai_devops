$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot\..

if (!(Test-Path .env)) {
  Copy-Item .env.example .env
  Write-Host "已生成 .env，请先填入 FIGMA_TOKEN" -ForegroundColor Yellow
}

if (Get-Command uv -ErrorAction SilentlyContinue) {
  uv run server.py
} else {
  python -m pip install -r requirements.txt
  python server.py
}
