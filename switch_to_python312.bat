@echo off
echo ========================================
echo Switch to Python 3.12
echo ========================================
echo.

echo Step 1: Checking for Python 3.12...
py -3.12 --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3.12 not found!
    echo.
    echo Please install Python 3.12 from:
    echo https://www.python.org/downloads/
    echo.
    echo After installation, run this script again.
    pause
    exit /b 1
)

echo Python 3.12 found!
echo.

echo Step 2: Deactivating current virtual environment...
call deactivate 2>nul

echo Step 3: Backing up current venv...
if exist venv (
    if exist venv_old (
        echo Removing old backup...
        rmdir /s /q venv_old
    )
    echo Renaming venv to venv_old...
    move venv venv_old >nul
)

echo Step 4: Creating new virtual environment with Python 3.12...
py -3.12 -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment!
    pause
    exit /b 1
)

echo Step 5: Activating new virtual environment...
call venv\Scripts\activate.bat

echo Step 6: Verifying Python version...
python --version

echo Step 7: Upgrading pip...
python -m pip install --upgrade pip --quiet

echo Step 8: Installing packages...
pip install -r requirements.txt --quiet

echo Step 9: Checking for errors...
python manage.py check

echo.
echo ========================================
echo Switch Complete!
echo ========================================
echo.
echo Python version:
python --version
echo.
echo Next steps:
echo 1. Start the server: python manage.py runserver
echo 2. Visit: http://localhost:8000/admin/members/member/
echo 3. Everything should work without errors!
echo.
echo Old virtual environment backed up to: venv_old
echo You can delete it later if everything works.
echo.
pause
