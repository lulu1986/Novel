# 当前工作区的番茄草稿上传入口。
# 不上传时用 -Action check。真正存草稿必须显式 -One 或 -AllNew。
param(
    [ValidateSet("doctor", "discover", "self-test", "check", "login", "bind", "upload", "mark-batch-ok")]
    [string]$Action = "check",
    [string]$Project = "",
    [string]$BookId = "",
    [switch]$One,
    [switch]$AllNew,
    [switch]$ShowBrowser
)

$ErrorActionPreference = "Stop"
$py = Join-Path $env:USERPROFILE ".local\fanqie-publisher\.venv\Scripts\python.exe"
$script = Join-Path $PSScriptRoot "fanqie_oneclick.py"
if (-not (Test-Path -LiteralPath $py)) {
    Write-Error "找不到 Python 虚拟环境：$py"
}
$argList = @($script, $Action)
if ($Project) { $argList += @("--project", $Project) }
if ($BookId) { $argList += @("--book-id", $BookId) }
if ($One) { $argList += "--one" }
if ($AllNew) { $argList += "--all-new" }
if ($ShowBrowser) { $argList += "--show-browser" }
$env:PYTHONIOENCODING = "utf-8"
$browserDir = Join-Path $env:USERPROFILE ".local\fanqie-publisher\browsers"
if (Test-Path -LiteralPath $browserDir) {
    $env:PLAYWRIGHT_BROWSERS_PATH = $browserDir
}
& $py @argList
exit $LASTEXITCODE
