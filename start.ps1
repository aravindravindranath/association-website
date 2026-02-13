Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Association Website Server" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host ""
Write-Host "Starting Django server..." -ForegroundColor Yellow
Write-Host "Visit: http://localhost:8000" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""
python manage.py runserver
