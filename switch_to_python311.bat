@echo off
echo ========================================
echo Switching to Python 3.11
echo ========================================
echo.

echo Step 1: Backing up current virtual environment...
if exist venv_backup_314 (
    echo Removing old backup...
    rmdir /s /q venv_backup_314
)
if exist venv (
    echo Renaming venv to venv_backup_314...
    ren venv venv_backup_314
)
echo.

echo Step 2: Creating new virtual environment with Python 3.11...
py -3.11 -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    echo Restoring backup...
    if exist venv_backup_314 (
        ren venv_backup_314 venv
    )
    pause
    exit /b 1
)
echo.

echo Step 3: Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Step 4: Upgrading pip...
python -m pip install --upgrade pip
echo.

echo Step 5: Installing requirements...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install requirements
    pause
    exit /b 1
)
echo.

echo Step 6: Verifying Python version...
python --version
echo.

echo ========================================
echo SUCCESS! Python 3.11 is now active
echo ========================================
echo.
echo Next steps:
echo 1. Run: python manage.py runserver
echo 2. Visit: http://localhost:8000/admin/members/member/
echo.
echo The admin panel should now work without errors!
echo.
pause
