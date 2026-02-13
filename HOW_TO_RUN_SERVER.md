# 🚀 How to Run the Server

## The Error You're Seeing

```
ModuleNotFoundError: No module named 'django'
ImportError: Did you forget to activate a virtual environment?
```

This means the virtual environment is not activated.

## ✅ Solution - Activate Virtual Environment First

### For Command Prompt (cmd):
```bash
venv\Scripts\activate.bat
python manage.py runserver
```

### For PowerShell:
```powershell
venv\Scripts\Activate.ps1
python manage.py runserver
```

### If PowerShell gives an error:
Run this first (one time only):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate:
```powershell
venv\Scripts\Activate.ps1
python manage.py runserver
```

## 📝 Step by Step

### 1. Open Terminal
- Open Command Prompt or PowerShell
- Navigate to your project folder

### 2. Activate Virtual Environment
You'll know it's activated when you see `(venv)` at the start of your command line.

**Command Prompt**:
```bash
venv\Scripts\activate.bat
```

**PowerShell**:
```powershell
venv\Scripts\Activate.ps1
```

### 3. Run Server
```bash
python manage.py runserver
```

### 4. Visit Your Site
Open browser and go to: http://localhost:8000

## 🎯 Quick Commands

### Start Everything (Command Prompt):
```bash
venv\Scripts\activate.bat
python manage.py runserver
```

### Start Everything (PowerShell):
```powershell
venv\Scripts\Activate.ps1
python manage.py runserver
```

### Stop Server:
Press `Ctrl+C` in the terminal

### Deactivate Virtual Environment:
```bash
deactivate
```

## 🔍 How to Know If Virtual Environment is Active

Look at your command prompt. You should see:

**Before activation**:
```
C:\Users\...\association_website>
```

**After activation**:
```
(venv) C:\Users\...\association_website>
```

The `(venv)` at the beginning means it's active!

## 🆘 Troubleshooting

### "Activate.ps1 cannot be loaded"
**Solution**: Run this in PowerShell as Administrator:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "python is not recognized"
**Solution**: Install Python from https://python.org/downloads/
Make sure to check "Add Python to PATH" during installation

### "Port 8000 is already in use"
**Solution**: Use a different port:
```bash
python manage.py runserver 8001
```

### Virtual environment not found
**Solution**: Create it again:
```bash
python -m venv venv
```

## 📋 Complete Workflow

Every time you want to work on the project:

1. **Open terminal** in project folder
2. **Activate virtual environment**:
   - Command Prompt: `venv\Scripts\activate.bat`
   - PowerShell: `venv\Scripts\Activate.ps1`
3. **Run server**: `python manage.py runserver`
4. **Open browser**: http://localhost:8000
5. **When done**: Press `Ctrl+C` to stop server

## 💡 Pro Tips

### Create a Shortcut Script

**For Command Prompt** - Create `start.bat`:
```batch
@echo off
call venv\Scripts\activate.bat
python manage.py runserver
```

Then just run: `start.bat`

**For PowerShell** - Create `start.ps1`:
```powershell
& .\venv\Scripts\Activate.ps1
python manage.py runserver
```

Then just run: `.\start.ps1`

## ✅ Quick Check

To verify everything is working:

```bash
# 1. Activate virtual environment
venv\Scripts\activate.bat

# 2. Check Django is installed
python -c "import django; print(django.get_version())"

# 3. Run server
python manage.py runserver
```

If step 2 shows a version number (like 5.0.14), you're good to go!

---

**Remember**: Always activate the virtual environment before running Django commands! 🎯
