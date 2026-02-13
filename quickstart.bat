@echo off
echo ========================================
echo Non-Profit Association Website Setup
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error creating virtual environment!
    pause
    exit /b 1
)

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing dependencies!
    pause
    exit /b 1
)

echo Step 4: Creating .env file...
if not exist .env (
    copy .env.example .env
    echo Please edit .env file with your settings before continuing!
    pause
)

echo Step 5: Running migrations...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo Error running migrations!
    pause
    exit /b 1
)

echo Step 6: Creating static and media directories...
if not exist static mkdir static
if not exist media mkdir media

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Create a superuser: python manage.py createsuperuser
echo 2. Run the server: python manage.py runserver
echo 3. Visit: http://localhost:8000
echo 4. Admin panel: http://localhost:8000/admin
echo.
echo See SETUP_GUIDE.md for detailed instructions
echo.
pause
