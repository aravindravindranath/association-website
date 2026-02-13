Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Non-Profit Association Website Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create virtual environment
Write-Host "Step 1: Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error creating virtual environment!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Step 2: Activate virtual environment
Write-Host "Step 2: Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Step 3: Install dependencies
Write-Host "Step 3: Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error installing dependencies!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Step 4: Create .env file
Write-Host "Step 4: Creating .env file..." -ForegroundColor Yellow
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "Created .env file. You can edit it later if needed." -ForegroundColor Green
}

# Step 5: Run migrations
Write-Host "Step 5: Running migrations..." -ForegroundColor Yellow
python manage.py makemigrations
python manage.py migrate
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error running migrations!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Step 6: Create directories
Write-Host "Step 6: Creating static and media directories..." -ForegroundColor Yellow
if (-not (Test-Path static)) { New-Item -ItemType Directory -Path static | Out-Null }
if (-not (Test-Path media)) { New-Item -ItemType Directory -Path media | Out-Null }

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Create a superuser: python manage.py createsuperuser" -ForegroundColor White
Write-Host "2. Load sample data: python manage.py shell < init_data.py" -ForegroundColor White
Write-Host "3. Run the server: python manage.py runserver" -ForegroundColor White
Write-Host "4. Visit: http://localhost:8000" -ForegroundColor White
Write-Host "5. Admin panel: http://localhost:8000/admin" -ForegroundColor White
Write-Host ""
Write-Host "See GETTING_STARTED.md for detailed instructions" -ForegroundColor Yellow
Write-Host ""
Read-Host "Press Enter to exit"
