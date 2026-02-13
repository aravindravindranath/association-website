# Production Deployment Checklist

## Before Deployment

### 1. Security Settings

- [ ] Generate new SECRET_KEY (use https://djecrety.ir/)
- [ ] Set DEBUG=False in production .env
- [ ] Update ALLOWED_HOSTS with your domain
- [ ] Review all environment variables
- [ ] Remove any hardcoded credentials

### 2. Database

- [ ] Run migrations: `python manage.py migrate`
- [ ] Create superuser: `python manage.py createsuperuser`
- [ ] Load initial data: `python manage.py load_initial_data`
- [ ] Backup database before deployment

### 3. Static Files

- [ ] Create static directory: `mkdir -p static staticfiles`
- [ ] Collect static files: `python manage.py collectstatic --noinput`
- [ ] Test static files serve correctly

### 4. Media Files

- [ ] Create media directory: `mkdir -p media`
- [ ] Set proper permissions for uploads
- [ ] Configure media file storage (local or cloud)

### 5. Dependencies

- [ ] Update requirements.txt with all packages
- [ ] Test installation: `pip install -r requirements-production.txt`
- [ ] Check for security vulnerabilities: `pip check`

### 6. Testing

- [ ] Run all tests: `python manage.py test`
- [ ] Check for errors: `python manage.py check --deploy`
- [ ] Test all features locally with DEBUG=False
- [ ] Test registration flow
- [ ] Test login/logout
- [ ] Test admin panel
- [ ] Test member approval workflow
- [ ] Test event creation and RSVP
- [ ] Test payment forms (if using Stripe)

### 7. Email Configuration

- [ ] Set up email backend (Gmail, SendGrid, etc.)
- [ ] Test email sending
- [ ] Configure EMAIL_HOST_USER and EMAIL_HOST_PASSWORD
- [ ] Test password reset emails
- [ ] Test approval/rejection notification emails

### 8. Code Quality

- [ ] Remove debug print statements
- [ ] Remove unused imports
- [ ] Check for TODO comments
- [ ] Review error handling
- [ ] Add logging configuration

## Deployment Steps

### For PythonAnywhere

- [ ] Sign up at pythonanywhere.com
- [ ] Upload code or clone from Git
- [ ] Create virtual environment
- [ ] Install requirements
- [ ] Configure WSGI file
- [ ] Set up static/media file mappings
- [ ] Configure environment variables
- [ ] Run migrations
- [ ] Create superuser
- [ ] Reload web app
- [ ] Test site

### For Render.com

- [ ] Push code to GitHub
- [ ] Sign up at render.com
- [ ] Connect GitHub repository
- [ ] Configure environment variables
- [ ] Add PostgreSQL database
- [ ] Deploy
- [ ] Run migrations (automatic with render.yaml)
- [ ] Create superuser via shell
- [ ] Test site

### For Railway.app

- [ ] Push code to GitHub
- [ ] Sign up at railway.app
- [ ] Create new project from GitHub
- [ ] Add PostgreSQL database
- [ ] Configure environment variables
- [ ] Deploy
- [ ] Run migrations
- [ ] Create superuser
- [ ] Test site

## After Deployment

### 1. Verification

- [ ] Visit homepage
- [ ] Test registration
- [ ] Test login/logout
- [ ] Test admin panel access
- [ ] Test member directory
- [ ] Test event pages
- [ ] Test all navigation links
- [ ] Test forms submission
- [ ] Test file uploads (profile pictures)
- [ ] Test responsive design (mobile/tablet)

### 2. Admin Setup

- [ ] Login to admin panel
- [ ] Create initial membership plans
- [ ] Create initial welfare programs
- [ ] Add first news/announcement
- [ ] Configure site settings
- [ ] Test member approval workflow

### 3. Monitoring

- [ ] Set up error logging
- [ ] Monitor application logs
- [ ] Check for 404 errors
- [ ] Monitor database size
- [ ] Monitor storage usage
- [ ] Set up uptime monitoring (optional)

### 4. Documentation

- [ ] Document deployment process
- [ ] Create admin user guide
- [ ] Create member user guide
- [ ] Document backup procedures
- [ ] Document update procedures

### 5. Backup Strategy

- [ ] Set up database backups
- [ ] Set up media files backup
- [ ] Test restore procedure
- [ ] Document backup schedule

## Security Checklist

- [ ] HTTPS enabled (automatic on most platforms)
- [ ] DEBUG=False in production
- [ ] SECRET_KEY is unique and secret
- [ ] Database credentials are secure
- [ ] File upload validation enabled
- [ ] CSRF protection enabled
- [ ] XSS protection enabled
- [ ] SQL injection protection (Django ORM)
- [ ] Rate limiting configured (optional)
- [ ] Security headers configured

## Performance Optimization

- [ ] Enable static file compression (WhiteNoise)
- [ ] Configure database connection pooling
- [ ] Enable browser caching
- [ ] Optimize images
- [ ] Minimize CSS/JS (optional)
- [ ] Configure CDN (optional)

## Maintenance

### Regular Tasks

- [ ] Weekly: Check error logs
- [ ] Weekly: Review new member registrations
- [ ] Monthly: Update dependencies
- [ ] Monthly: Database backup
- [ ] Quarterly: Security audit
- [ ] Quarterly: Performance review

### Updates

- [ ] Test updates in development first
- [ ] Backup before updating
- [ ] Update dependencies: `pip install -U -r requirements.txt`
- [ ] Run migrations: `python manage.py migrate`
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Restart application
- [ ] Test all features

## Troubleshooting

### Common Issues

**Static files not loading:**
- Run `python manage.py collectstatic`
- Check STATIC_ROOT and STATIC_URL settings
- Verify static file mappings in hosting config

**Database errors:**
- Check DATABASE_URL environment variable
- Verify database credentials
- Run migrations: `python manage.py migrate`

**500 Internal Server Error:**
- Check application logs
- Verify DEBUG=False
- Check ALLOWED_HOSTS setting
- Verify all environment variables are set

**Email not sending:**
- Check EMAIL_HOST settings
- Verify email credentials
- Check firewall/port settings
- Test with console backend first

**File uploads failing:**
- Check MEDIA_ROOT permissions
- Verify MEDIA_URL setting
- Check storage limits
- Verify file size limits

## Support Resources

### Django Documentation
- https://docs.djangoproject.com/en/5.0/howto/deployment/

### Hosting Documentation
- PythonAnywhere: https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/
- Render: https://render.com/docs/deploy-django
- Railway: https://docs.railway.app/guides/django

### Community
- Django Forum: https://forum.djangoproject.com/
- Stack Overflow: https://stackoverflow.com/questions/tagged/django

## Emergency Contacts

- Hosting Support: [Your hosting provider support]
- Database Admin: [Your database admin contact]
- Technical Lead: [Your technical lead contact]

---

## Quick Reference

### Environment Variables

```bash
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password
STRIPE_PUBLIC_KEY=pk_live_xxx
STRIPE_SECRET_KEY=sk_live_xxx
```

### Common Commands

```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load initial data
python manage.py load_initial_data

# Check deployment readiness
python manage.py check --deploy

# Run tests
python manage.py test

# Create database backup
python manage.py dumpdata > backup.json

# Restore database
python manage.py loaddata backup.json
```

---

**Last Updated:** [Date]
**Deployed By:** [Your Name]
**Deployment Date:** [Date]
**Hosting Provider:** [Provider Name]
**Domain:** [Your Domain]
