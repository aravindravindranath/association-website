# Setup Guide - Non-Profit Association Website

## Quick Start

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
Copy `.env.example` to `.env` and update the values:
```bash
copy .env.example .env
```

Edit `.env` with your settings (SECRET_KEY, email, Stripe keys, etc.)

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Create Static Directories
```bash
mkdir static
mkdir media
```

### 7. Run Development Server
```bash
python manage.py runserver
```

Visit: http://localhost:8000

## Admin Panel
Access the admin panel at: http://localhost:8000/admin

Use your superuser credentials to:
- Add membership plans
- Create events
- Manage members
- Review welfare requests
- Post news articles

## Initial Setup Tasks

### 1. Create Membership Plans
Go to Admin > Membership Plans and create plans like:
- Individual - $50/year
- Family - $100/year
- Student - $25/year
- Senior - $30/year
- Lifetime - $500 (one-time)

### 2. Add Welfare Programs
Create welfare programs for:
- Financial assistance
- Medical support
- Educational scholarships
- Emergency relief

### 3. Create Events
Add upcoming cultural and religious events

### 4. Post News
Add welcome announcements and community news

## Payment Integration

### Stripe Setup (for production)
1. Sign up at https://stripe.com
2. Get your API keys from the dashboard
3. Add keys to `.env`:
   - STRIPE_PUBLIC_KEY
   - STRIPE_SECRET_KEY
   - STRIPE_WEBHOOK_SECRET

### Test Mode
The current setup uses a simplified payment flow. For production:
- Implement Stripe Checkout or Payment Intents
- Set up webhook handlers
- Add proper error handling

## Email Configuration

For production, update email settings in `.env`:
```
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## Production Deployment

### Database
Switch from SQLite to PostgreSQL in `config/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST'),
        'PORT': config('DB_PORT'),
    }
}
```

### Static Files
```bash
python manage.py collectstatic
```

### Security Settings
In production, update `config/settings.py`:
- Set `DEBUG = False`
- Update `ALLOWED_HOSTS`
- Use strong `SECRET_KEY`
- Enable HTTPS settings

## Features Overview

### Member Management
- Registration with profile
- Member directory
- Profile editing
- Membership status tracking

### Events
- Event calendar
- RSVP system
- Attendance tracking
- Event categories

### Payments
- Membership fee processing
- Donation system
- Payment history
- Multiple payment methods

### Welfare Programs
- Program listings
- Application system
- Request tracking
- Admin review workflow

### News & Announcements
- News articles
- Featured posts
- Categories
- Rich content

## Customization

### Branding
- Update site name in `templates/base.html`
- Add logo to `static/` directory
- Customize colors in templates

### Email Templates
Create custom email templates in `templates/emails/`

### Additional Features
Consider adding:
- Forum/discussion board
- Photo gallery
- Document library
- Volunteer management
- Newsletter system

## Support

For issues or questions, refer to Django documentation:
- https://docs.djangoproject.com/
- https://stripe.com/docs (for payments)
