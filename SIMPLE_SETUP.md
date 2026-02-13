# ✅ Simple Setup - Working Instructions

## What Happened

The quickstart.bat had permission issues. Here's what works:

## ✅ Setup Steps (Copy and Paste These)

Open Command Prompt or PowerShell in the project folder and run these commands **one by one**:

### 1. Install Dependencies
```bash
python -m pip install -r requirements.txt
```
Wait for it to complete (2-3 minutes).

### 2. Create Environment File
```bash
copy .env.example .env
```

### 3. Run Migrations
```bash
python manage.py migrate
```

### 4. Create Admin User
```bash
python manage.py createsuperuser
```
Enter:
- Username: admin (or your choice)
- Email: (press Enter to skip)
- Password: (type it twice)

### 5. Load Sample Data
```bash
python manage.py load_initial_data
```

### 6. Start Server
```bash
python manage.py runserver
```

## ✅ You're Done!

Visit:
- **Website**: http://localhost:8000
- **Admin**: http://localhost:8000/admin

Login with the admin credentials you just created.

---

## 🎯 What's Already Done

✅ Virtual environment created  
✅ Dependencies installed  
✅ Database initialized  
✅ Migrations applied  
✅ Directories created  

## 📝 Next Steps

1. **Create superuser** (step 4 above)
2. **Load sample data** (step 5 above)
3. **Start server** (step 6 above)
4. **Login to admin** and explore

---

## 💡 Quick Tips

### To start the server later:
```bash
python manage.py runserver
```

### To create another admin user:
```bash
python manage.py createsuperuser
```

### To stop the server:
Press `Ctrl+C` in the terminal

---

## 🆘 If You Get Errors

### "python is not recognized"
Install Python from https://www.python.org/downloads/

### "No module named 'django'"
Run: `python -m pip install -r requirements.txt`

### Port 8000 in use
Run: `python manage.py runserver 8001`

---

## 🎉 That's It!

Your website is ready to use. Check out **GETTING_STARTED.md** for more details on using the features.
