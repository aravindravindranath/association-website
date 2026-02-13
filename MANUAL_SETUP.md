# Manual Setup Guide - Step by Step

If the automated scripts don't work, follow these manual steps:

## Step 1: Create Virtual Environment

Open Command Prompt or PowerShell in the project folder and run:

```bash
python -m venv venv
```

Wait for it to complete (may take 1-2 minutes).

## Step 2: Activate Virtual Environment

### For Command Prompt (cmd):
```bash
venv\Scripts\activate.bat
```

### For PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

**Note:** If you get a PowerShell execution policy error, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

You should see `(venv)` at the beginning of your command line.

## Step 3: Install Dependencies

With the virtual environment activated, run:

```bash
pip install -r requirements.txt
```

This will take 2-3 minutes. You'll see packages being installed.

## Step 4: Create Environment File

Copy the example environment file:

```bash
copy .env.example .env
```

You can edit `.env` later if needed, but the defaults work for development.

## Step 5: Initialize Database

Run these commands one by one:

```bash
python manage.py makemigrations
```

Then:

```bash
python manage.py migrate
```

You should see "Applying migrations..." messages.

## Step 6: Create Admin User

Run:

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- Username (e.g., admin)
- Email (optional, press Enter to skip)
- Password (type it twice, won't show on screen)

## Step 7: Load Sample Data

Run:

```bash
python manage.py load_initial_data
```

This creates sample membership plans and welfare programs.

## Step 8: Create Media Directories

```bash
mkdir static
mkdir media
```

## Step 9: Start the Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

## Step 10: Visit Your Site

Open your browser and go to:
- **Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

Login to admin with the superuser credentials you created.

---

## Troubleshooting

### "python is not recognized"
- Install Python from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

### "pip is not recognized"
- Python should include pip
- Try: `python -m pip install -r requirements.txt`

### "Access is denied" or Permission errors
- Run Command Prompt or PowerShell as Administrator
- Or use PowerShell with: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### "No module named 'django'"
- Make sure virtual environment is activated (you should see `(venv)`)
- Run: `pip install -r requirements.txt` again

### "Port already in use"
- Another program is using port 8000
- Use a different port: `python manage.py runserver 8001`

### Virtual environment activation fails
- Try using Command Prompt instead of PowerShell
- Or run PowerShell as Administrator

---

## Quick Command Reference

### Always activate virtual environment first:
```bash
venv\Scripts\activate.bat
```

### Common commands:
```bash
# Start server
python manage.py runserver

# Create admin user
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Access Django shell
python manage.py shell

# Collect static files (for production)
python manage.py collectstatic
```

### To deactivate virtual environment:
```bash
deactivate
```

---

## Next Steps

Once setup is complete:

1. ✅ Visit http://localhost:8000
2. ✅ Login to admin at http://localhost:8000/admin
3. ✅ Create your first event
4. ✅ Post a news article
5. ✅ Test member registration
6. ✅ Customize the site

See **GETTING_STARTED.md** for detailed next steps!

---

## Still Having Issues?

1. Make sure Python 3.8+ is installed
2. Check that you're in the project directory
3. Ensure virtual environment is activated
4. Try running commands one by one
5. Check for error messages and search online

**Common fix:** Delete the `venv` folder and start over from Step 1.
