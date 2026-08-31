# 写作流水线一键跑（PowerShell）
# 用法：在小说根目录执行  .\流水线\run.ps1
# 可选参数会原样传给 run_pipeline.py，例如：
#   .\流水线\run.ps1 --chapters 1 --cycles 1
#   .\流水线\run.ps1 --skip-generate --only-review-chapters 16,17,18

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not $env:CURSOR_API_KEY) {
    Write-Host "请先设置: `$env:CURSOR_API_KEY = 'cursor_你的key'" -ForegroundColor Red
    exit 1
}

Write-Host "工作目录: $Root"
Write-Host "改动将自动写入正文.txt（SDK 本地模式，无需点接受）" -ForegroundColor Cyan

py -3 "$PSScriptRoot\run_pipeline.py" @args
exit $LASTEXITCODE
