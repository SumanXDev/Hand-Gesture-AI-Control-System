# AI Gesture Control System - Quick Start
# Double-click this file to run the application

Write-Host "================================" -ForegroundColor Cyan
Write-Host "AI Gesture Control System" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Change to script directory
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# Activate virtual environment if it exists
if (Test-Path ".\.venv311\Scripts\Activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Green
    .\.venv311\Scripts\Activate.ps1
}

Write-Host "Starting gesture control..." -ForegroundColor Green
Write-Host ""

# Run the application
python main.py

# Keep window open on error
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Application exited with errors. Press any key to close..." -ForegroundColor Red
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}
