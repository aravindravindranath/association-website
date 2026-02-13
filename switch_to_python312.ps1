Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Switch to Python 3.12" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Step 1: Checking for Python 3.12..." -ForegroundColor Yellow
try {
    $version = & py -3.12 --version 2>&1
    Write-Host "Python 3.12 found: $version" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python 3.12 not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python 3.12 from:" -ForegroundColor Yellow
    Write-Host "https://www.python.org/downloads/" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "After installation, run this script again." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Step 2: Deactivating current virtual environment..." -ForegroundColor Yellow
try { deactivate } catch {}

Write-Host "Step 3: Backing up current venv..." -ForegroundColor Yellow
if (Test-Path venv) {
    if (Test-Path venv_old) {
        Write-Host "Removing old backup..." -ForegroundColor Gray
        Remove-Item -Recurse -Force venv_old
    }
    Write-Host "Renaming venv to venv_old..." -ForegroundColor Gray
    Rename-Item venv venv_old
}

Write-Host "Step 4: Creating new virtual environment with Python 3.12..." -ForegroundColor Yellow
& py -3.12 -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to create virtual environment!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Step 5: Activating new virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

Write-Host "Step 6: Verifying Python version..." -ForegroundColor Yellow
python --version

Write-Host "Step 7: Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet

Write-Host "Step 8: Installing packages..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet

Write-Host "Step 9: Checking for errors..." -ForegroundColor Yellow
python manage.py check

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Switch Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Python version:" -ForegroundColor Cyan
python --version
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Start the server: python manage.py runserver" -ForegroundColor White
Write-Host "2. Visit: http://localhost:8000/admin/members/member/" -ForegroundColor White
Write-Host "3. Everything should work without errors!" -ForegroundColor White
Write-Host ""
Write-Host "Old virtual environment backed up to: venv_old" -ForegroundColor Gray
Write-Host "You can delete it later if everything works." -ForegroundColor Gray
Write-Host ""
Read-Host "Press Enter to exit"
