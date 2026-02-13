# Getting Started - Quick Guide

## 🚀 Quick Start (5 minutes)

### Option 1: Automated Setup (Windows)
```bash
quickstart.bat
```

### Option 2: Manual Setup

1. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup environment**
   ```bash
   copy .env.example .env
   ```
   Edit `.env` with your settings (or use defaults for development)

4. **Initialize database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create admin user**
   ```bash
   python manage.py createsuperuser
   ```
   Enter username, email, and password when prompted

6. **Load initial data**
   ```bash
   python manage.py load_initial_data
   ```

7. **Run the server**
   ```bash
   python manage.py runserver
   ```

8. **Visit your site**
   - Website: http://localhost:8000
   - Admin: http://localhost:8000/admin

## 📋 First Steps After Setup

### 1. Login to Admin Panel
- Go to http://localhost:8000/admin
- Use your superuser credentials
- Familiarize yourself with the admin interface

### 2. Verify Membership Plans
- Navigate to "Membership Plans" in admin
- You should see 5 plans already created
- Edit prices if needed

### 3. Create Your First Event
- Go to "Events" → "Add Event"
- Fill in:
  - Title: "Community Welcome Gathering"
  - Event Type: Social
  - Date/Time: Choose upcoming date
  - Location: Your community center
  - Description: Welcome message
- Save and publish

### 4. Post a News Article
- Go to "News Articles" → "Add News Article"
- Create a welcome announcement
- Mark as "Featured" for homepage display
- Publish

### 5. Test Member Registration
- Open http://localhost:8000 in incognito/private window
- Click "Join Us" or "Register"
- Create a test member account
- Complete the profile

### 6. Test the Features
- Register for the event you created
- Browse member directory
- View membership plans
- Check welfare programs
- Make a test donation

## 🎯 Key URLs

| Feature | URL |
|---------|-----|
| Homepage | http://localhost:8000 |
| Admin Panel | http://localhost:8000/admin |
| Member Registration | http://localhost:8000/members/register/ |
| Events | http://localhost:8000/events/ |
| News | http://localhost:8000/news/ |
| Welfare Programs | http://localhost:8000/welfare/ |
| Donate | http://localhost:8000/payments/donate/ |
| Membership Plans | http://localhost:8000/payments/membership-plans/ |

## 🔧 Common Tasks

### Add a New Event
1. Admin → Events → Add Event
2. Fill in all required fields
3. Upload an image (optional)
4. Set registration deadline
5. Publish

### Post News
1. Admin → News Articles → Add News Article
2. Write title and content
3. Add featured image
4. Choose category
5. Mark as featured (optional)
6. Publish

### Manage Members
1. Admin → Members
2. View all registered members
3. Update membership status
4. Set membership expiry dates
5. View member details

### Review Welfare Applications
1. Admin → Welfare Requests
2. View pending applications
3. Review details and documents
4. Update status (approve/reject)
5. Add admin notes

### Process Payments
1. Admin → Payments
2. View all transactions
3. Update payment status
4. Track membership fees and donations

## 🎨 Customization

### Change Site Name
Edit `templates/base.html`:
```html
<a class="navbar-brand" href="{% url 'home' %}">Your Association Name</a>
```

### Update Homepage Content
Edit `templates/home.html` to customize:
- Welcome message
- Feature cards
- Call-to-action buttons

### Customize Colors
Edit `static/css/custom.css`:
```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
}
```

### Add Logo
1. Place logo in `static/images/logo.png`
2. Update `templates/base.html` navbar

## 💳 Payment Integration

### For Production (Stripe)
1. Sign up at https://stripe.com
2. Get API keys from dashboard
3. Update `.env`:
   ```
   STRIPE_PUBLIC_KEY=pk_live_...
   STRIPE_SECRET_KEY=sk_live_...
   ```
4. Implement Stripe Checkout in `payments/views.py`

### Test Mode
- Current setup uses simplified payment flow
- Payments are marked as completed automatically
- Perfect for testing and development

## 📧 Email Configuration

### Development (Console)
- Emails print to console (default)
- No configuration needed

### Production (Gmail)
Update `.env`:
```
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

Update `config/settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
```

## 🗄️ Database

### Development
- Uses SQLite (db.sqlite3)
- No setup required
- Perfect for testing

### Production
- Switch to PostgreSQL
- Update `config/settings.py` DATABASES
- More reliable and scalable

## 🚀 Deployment

### Prepare for Production
1. Set `DEBUG = False` in settings
2. Update `ALLOWED_HOSTS`
3. Use PostgreSQL database
4. Configure email backend
5. Set up Stripe for payments
6. Collect static files:
   ```bash
   python manage.py collectstatic
   ```

### Deployment Options
- **Heroku**: Easy deployment with PostgreSQL
- **DigitalOcean**: App Platform or Droplet
- **AWS**: Elastic Beanstalk or EC2
- **PythonAnywhere**: Simple hosting
- **Railway**: Modern deployment platform

## 📚 Documentation

- **SETUP_GUIDE.md**: Detailed setup instructions
- **PROJECT_OVERVIEW.md**: Complete feature documentation
- **README.md**: Project introduction
- **Django Docs**: https://docs.djangoproject.com/

## 🆘 Troubleshooting

### "No module named 'django'"
```bash
pip install -r requirements.txt
```

### "Table doesn't exist"
```bash
python manage.py migrate
```

### "Static files not loading"
```bash
python manage.py collectstatic
```

### "Permission denied"
- Make sure virtual environment is activated
- Run as administrator if needed

### Port already in use
```bash
python manage.py runserver 8001
```

## 💡 Tips

1. **Always activate virtual environment** before running commands
2. **Backup database regularly** (copy db.sqlite3)
3. **Test features** before going live
4. **Use admin panel** for content management
5. **Read Django docs** for advanced features

## 🎉 You're Ready!

Your non-profit association website is now set up and ready to use. Start by:
1. Creating events
2. Posting news
3. Inviting members to register
4. Testing all features

For questions or issues, refer to the documentation files or Django's official documentation.

**Happy community building! 🌟**
