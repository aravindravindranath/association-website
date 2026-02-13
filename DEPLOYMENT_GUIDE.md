# Free Hosting Deployment Guide

## Recommended: PythonAnywhere (Best for Django)

**Why PythonAnywhere?**
- ✅ Free tier available (always free)
- ✅ Django pre-configured
- ✅ Easy setup (no credit card required)
- ✅ 512MB storage, 100MB database
- ✅ Custom domain support (on free tier: yourusername.pythonanywhere.com)
- ✅ Built-in MySQL/PostgreSQL
- ✅ File upload support

**Limitations:**
- CPU time limited (100 seconds/day)
- No HTTPS on custom domains (free tier)
- Must reload app every 3 months

### Step-by-Step Deployment

#### 1. Sign Up

1. Go to: https://www.pythonanywhere.com/registration/register/beginner/
2. Create free account (no credit card needed)
3. Verify email

#### 2. Upload Your Code

**Option A: Using Git (Recommended)**

```bash
# On PythonAnywhere Bash console
git clone https://github.com/yourusername/association_website.git
cd association_website
```

**Option B: Upload Files**

1. Go to "Files" tab
2. Upload your project as ZIP
3. Extract in home directory

#### 3. Set Up Virtual Environment

```bash
# In PythonAnywhere Bash console
cd association_website
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 4. Configure Database

**Create .env file:**

```bash
nano .env
```

Add:
```
SECRET_KEY=your-secret-key-here-change-this
DEBUG=False
ALLOWED_HOSTS=yourusername.pythonanywhere.com
DATABASE_URL=sqlite:///db.sqlite3
```

#### 5. Run Migrations

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

#### 6. Configure Web App

1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select "Python 3.11"
5. Set paths:

**Source code:** `/home/yourusername/association_website`

**Working directory:** `/home/yourusername/association_website`

**Virtualenv:** `/home/yourusername/association_website/venv`

#### 7. Edit WSGI File

Click on WSGI configuration file link, replace content with:

```python
import os
import sys

# Add your project directory to the sys.path
path = '/home/yourusername/association_website'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variables
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

# Activate virtual environment
activate_this = '/home/yourusername/association_website/venv/bin/activate_this.py'
with open(activate_this) as file_:
    exec(file_.read(), dict(__file__=activate_this))

# Import Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

#### 8. Configure Static Files

In "Web" tab, add static files mapping:

**URL:** `/static/`
**Directory:** `/home/yourusername/association_website/static`

**URL:** `/media/`
**Directory:** `/home/yourusername/association_website/media`

#### 9. Reload Web App

Click green "Reload" button

#### 10. Visit Your Site

https://yourusername.pythonanywhere.com

---

## Alternative: Render.com

**Pros:**
- Free tier with 750 hours/month
- Automatic deployments from Git
- HTTPS included
- PostgreSQL database included

**Cons:**
- Spins down after 15 min inactivity (slow first load)
- 512MB RAM limit

### Render Deployment

#### 1. Prepare Your Project

Create `render.yaml`:

```yaml
services:
  - type: web
    name: association-website
    env: python
    buildCommand: pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
    startCommand: gunicorn config.wsgi:application
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: SECRET_KEY
        generateValue: true
      - key: DEBUG
        value: False
```

#### 2. Add Gunicorn

Add to `requirements.txt`:
```
gunicorn>=21.0.0
```

#### 3. Update Settings

In `config/settings.py`, add:

```python
import dj_database_url

# For Render
if 'DATABASE_URL' in os.environ:
    DATABASES['default'] = dj_database_url.config(
        conn_max_age=600,
        conn_health_checks=True,
    )
```

#### 4. Deploy

1. Push code to GitHub
2. Go to https://render.com
3. Sign up (free)
4. Click "New +" → "Web Service"
5. Connect GitHub repo
6. Render auto-detects Django
7. Click "Create Web Service"

---

## Alternative: Railway.app

**Pros:**
- $5 free credit/month
- PostgreSQL included
- Easy deployment
- No sleep time

**Cons:**
- Credit card required (for verification)
- Limited free tier

### Railway Deployment

1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repo
5. Add PostgreSQL database
6. Set environment variables:
   - `SECRET_KEY`
   - `DEBUG=False`
   - `ALLOWED_HOSTS=*.railway.app`
7. Deploy automatically

---

## Alternative: Vercel (with Serverless)

**Note:** Django on Vercel requires serverless configuration (more complex)

**Pros:**
- Free tier generous
- Fast CDN
- Automatic HTTPS

**Cons:**
- Requires serverless setup
- No persistent storage (need external DB)
- More complex configuration

---

## Comparison Table

| Service | Free Tier | Database | Storage | Sleep Time | Setup Difficulty |
|---------|-----------|----------|---------|------------|------------------|
| **PythonAnywhere** | Always free | SQLite/MySQL | 512MB | No | Easy ⭐⭐⭐⭐⭐ |
| **Render** | 750hrs/mo | PostgreSQL | Limited | 15min inactive | Medium ⭐⭐⭐ |
| **Railway** | $5 credit/mo | PostgreSQL | Limited | No | Easy ⭐⭐⭐⭐ |
| **Vercel** | Generous | External | No | No | Hard ⭐⭐ |

---

## Recommended Choice

**For your non-profit association website, I recommend PythonAnywhere because:**

1. ✅ Completely free forever
2. ✅ No credit card required
3. ✅ Django-optimized
4. ✅ Easy file uploads (profile pictures, documents)
5. ✅ No sleep time (always available)
6. ✅ Simple setup
7. ✅ Good for community websites

**When to upgrade:**
- If you get >100k hits/month → Consider paid PythonAnywhere ($5/mo)
- If you need custom domain with HTTPS → Render or Railway
- If you need more storage → Paid hosting

---

## Next Steps

1. Choose hosting service (recommend PythonAnywhere)
2. Follow deployment steps above
3. Test all features
4. Share URL with community members!

Need help with deployment? Let me know which service you choose!
