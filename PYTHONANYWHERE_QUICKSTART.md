# PythonAnywhere Quick Start Guide

## Why PythonAnywhere?

✅ **Completely FREE forever** (no credit card required)
✅ **Django pre-configured** (easiest Django hosting)
✅ **No sleep time** (always available)
✅ **File uploads supported** (profile pictures work)
✅ **Simple setup** (15 minutes to deploy)

Your site will be at: `https://yourusername.pythonanywhere.com`

---

## Step 1: Sign Up (2 minutes)

1. Go to: https://www.pythonanywhere.com/registration/register/beginner/
2. Choose a username (this will be in your URL)
3. Enter email and password
4. Click "Register"
5. Verify your email

---

## Step 2: Upload Your Code (3 minutes)

### Option A: Upload ZIP (Easiest)

1. On your computer, create a ZIP of your project folder
2. In PythonAnywhere, go to "Files" tab
3. Click "Upload a file"
4. Upload the ZIP file
5. Open a Bash console (from "Consoles" tab)
6. Extract: `unzip association_website.zip`

### Option B: Git Clone (Recommended)

1. Push your code to GitHub first
2. In PythonAnywhere, open a Bash console
3. Run:
```bash
git clone https://github.com/yourusername/association_website.git
cd association_website
```

---

## Step 3: Set Up Virtual Environment (3 minutes)

In the Bash console:

```bash
cd association_website
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Wait for packages to install (2-3 minutes).

---

## Step 4: Configure Environment (2 minutes)

Create `.env` file:

```bash
nano .env
```

Paste this (update SECRET_KEY):

```
SECRET_KEY=change-this-to-random-string-abc123xyz789
DEBUG=False
ALLOWED_HOSTS=yourusername.pythonanywhere.com
```

Press `Ctrl+X`, then `Y`, then `Enter` to save.

**Generate a secure SECRET_KEY:**
- Visit: https://djecrety.ir/
- Copy the generated key
- Replace `change-this-to-random-string-abc123xyz789` with it

---

## Step 5: Set Up Database (2 minutes)

Still in Bash console:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Enter admin credentials when prompted:
- Username: (your choice)
- Email: (your email)
- Password: (strong password)

Load initial data:

```bash
python manage.py load_initial_data
```

Collect static files:

```bash
python manage.py collectstatic --noinput
```

---

## Step 6: Configure Web App (3 minutes)

1. Go to "Web" tab
2. Click "Add a new web app"
3. Click "Next" (accept domain)
4. Choose "Manual configuration"
5. Select "Python 3.11"
6. Click "Next"

### Configure Paths

In the "Code" section:

**Source code:**
```
/home/yourusername/association_website
```

**Working directory:**
```
/home/yourusername/association_website
```

**Virtualenv:**
```
/home/yourusername/association_website/venv
```

(Replace `yourusername` with your actual PythonAnywhere username)

---

## Step 7: Edit WSGI File (2 minutes)

1. In "Web" tab, find "Code" section
2. Click on the WSGI configuration file link (blue link)
3. **Delete everything** in the file
4. Paste this (replace `yourusername`):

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
try:
    with open(activate_this) as file_:
        exec(file_.read(), dict(__file__=activate_this))
except FileNotFoundError:
    pass

# Import Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

5. Click "Save" (top right)

---

## Step 8: Configure Static Files (1 minute)

In "Web" tab, scroll to "Static files" section:

Click "Enter URL" and add:

**First mapping:**
- URL: `/static/`
- Directory: `/home/yourusername/association_website/staticfiles`

**Second mapping:**
- URL: `/media/`
- Directory: `/home/yourusername/association_website/media`

(Replace `yourusername` with your actual username)

---

## Step 9: Launch! (1 minute)

1. Scroll to top of "Web" tab
2. Click the big green **"Reload yourusername.pythonanywhere.com"** button
3. Wait 10 seconds
4. Click the link to visit your site!

---

## Step 10: Test Your Site (2 minutes)

Visit: `https://yourusername.pythonanywhere.com`

Test these:
- [ ] Homepage loads
- [ ] Click "Register" and create a test member account
- [ ] Login with test account
- [ ] View member directory
- [ ] View events page
- [ ] Logout

Test admin:
- [ ] Visit: `https://yourusername.pythonanywhere.com/admin/`
- [ ] Login with superuser credentials
- [ ] Go to "Pending Approvals" (or Members section)
- [ ] Approve the test member you created
- [ ] Check member directory shows the approved member

---

## Troubleshooting

### Site shows "Something went wrong"

1. Go to "Web" tab
2. Click "Error log" link
3. Check the last few lines for errors
4. Common fixes:
   - Check WSGI file has correct username
   - Check virtual environment path is correct
   - Check .env file exists and has correct settings

### Static files not loading (no CSS)

1. In Bash console:
```bash
cd association_website
source venv/bin/activate
python manage.py collectstatic --noinput
```

2. Check static files mapping in "Web" tab
3. Click "Reload" button

### Can't login to admin

1. In Bash console:
```bash
cd association_website
source venv/bin/activate
python manage.py createsuperuser
```

2. Create new superuser
3. Try logging in again

### Database errors

1. In Bash console:
```bash
cd association_website
source venv/bin/activate
python manage.py migrate
```

2. Reload web app

---

## Updating Your Site

When you make changes to your code:

1. Upload new files or `git pull`
2. In Bash console:
```bash
cd association_website
source venv/bin/activate
python manage.py migrate  # If database changed
python manage.py collectstatic --noinput  # If static files changed
```

3. Go to "Web" tab
4. Click "Reload" button

---

## Free Tier Limits

- **Storage:** 512MB (plenty for your site)
- **CPU time:** 100 seconds/day (enough for community site)
- **Database:** SQLite (included)
- **Bandwidth:** Reasonable for small-medium traffic
- **Custom domain:** Not on free tier (use .pythonanywhere.com)

**When to upgrade ($5/month):**
- Need custom domain (yoursite.com)
- Get >100k hits/month
- Need more storage
- Need MySQL/PostgreSQL

---

## Next Steps

1. **Share your site:** Give members the URL
2. **Create content:**
   - Add events
   - Post news/announcements
   - Create welfare programs
3. **Approve members:** Check pending approvals regularly
4. **Customize:** Update homepage, add your logo
5. **Set up email:** Configure Gmail SMTP for notifications

---

## Important Notes

### Reload Every 3 Months

PythonAnywhere free tier requires you to reload your web app every 3 months:
1. Go to "Web" tab
2. Click "Reload" button
3. That's it!

They'll send you email reminders.

### Backup Your Data

Regularly backup your database:

```bash
cd association_website
source venv/bin/activate
python manage.py dumpdata > backup_$(date +%Y%m%d).json
```

Download the backup file from "Files" tab.

### Security

- Keep your SECRET_KEY secret
- Use strong admin password
- Don't share your PythonAnywhere password
- Regularly update Django: `pip install -U Django`

---

## Support

**PythonAnywhere Help:**
- Forum: https://www.pythonanywhere.com/forums/
- Help pages: https://help.pythonanywhere.com/

**Django Help:**
- Documentation: https://docs.djangoproject.com/
- Forum: https://forum.djangoproject.com/

**Your Project:**
- Check error logs in "Web" tab
- Check Bash console for command errors
- Review DEPLOYMENT_GUIDE.md for more details

---

## Summary

✅ **Total time:** ~20 minutes
✅ **Cost:** FREE forever
✅ **Your URL:** https://yourusername.pythonanywhere.com
✅ **Admin:** https://yourusername.pythonanywhere.com/admin/
✅ **Maintenance:** Reload every 3 months

**Congratulations! Your association website is now live! 🎉**

Share the URL with your community members and start managing your association online!
