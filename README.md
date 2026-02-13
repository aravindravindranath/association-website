# Non-Profit Association Management Website

A comprehensive Django-based web application for managing a non-profit association, built to serve ethnic minority communities with features for member management, event coordination, welfare programs, and more.

## 🌟 Features

### Member Management
- User registration with admin approval workflow
- Member profiles with profile pictures
- Member directory
- Membership types and status tracking
- Email notifications for approvals/rejections

### Event Management
- Event calendar
- Event creation and management
- RSVP system
- Event categories and filtering

### Payment Processing
- Membership fee tracking
- Donation management
- Stripe integration ready
- Payment history

### Welfare Programs
- Welfare program management
- Application system
- Eligibility tracking
- Program categories

### News & Announcements
- News article publishing
- Announcements system
- Category-based organization

### Admin Features
- Comprehensive admin panel
- Member approval dashboard
- Bulk member activation
- Content management
- User management

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or 3.12 (Python 3.14 not recommended due to Django compatibility)
- pip (Python package manager)
- Virtual environment support

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/association_website.git
cd association_website
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**

Create a `.env` file in the project root:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

Generate a secure SECRET_KEY at: https://djecrety.ir/

5. **Run migrations**
```bash
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Load initial data (optional)**
```bash
python manage.py load_initial_data
```

8. **Run the development server**
```bash
python manage.py runserver
```

9. **Access the application**
- Homepage: http://localhost:8000
- Admin panel: http://localhost:8000/admin
- Member registration: http://localhost:8000/members/register

## 📁 Project Structure

```
association_website/
├── config/              # Project settings and configuration
├── members/             # Member management app
├── events/              # Event management app
├── payments/            # Payment processing app
├── welfare/             # Welfare programs app
├── news/                # News and announcements app
├── templates/           # HTML templates
├── static/              # Static files (CSS, JS, images)
├── media/               # User-uploaded files
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── .env.example         # Environment variables template
```

## 🛠️ Technology Stack

- **Framework:** Django 5.0
- **Database:** SQLite (development), PostgreSQL (production ready)
- **Frontend:** Bootstrap 5, HTML5, CSS3
- **Forms:** Django Crispy Forms with Bootstrap 5
- **Authentication:** Django built-in authentication
- **Payment:** Stripe integration ready
- **Email:** Django email backend (configurable)

## 📦 Dependencies

- Django >= 5.0, < 5.1
- django-crispy-forms >= 2.3
- crispy-bootstrap5 >= 2024.10
- Pillow >= 10.0.0
- python-decouple >= 3.8
- stripe >= 8.0.0
- django-phonenumber-field >= 7.3.0
- phonenumbers >= 8.13.0

For production deployment:
- gunicorn >= 21.0.0
- whitenoise >= 6.6.0
- psycopg2-binary >= 2.9.9 (for PostgreSQL)
- dj-database-url >= 2.1.0

## 🌐 Deployment

This project is ready to deploy on various platforms:

### PythonAnywhere (Recommended for beginners)
- Free tier available
- See `PYTHONANYWHERE_QUICKSTART.md` for step-by-step guide

### Render.com
- Free tier with PostgreSQL
- See `DEPLOYMENT_GUIDE.md` for instructions

### Railway.app
- $5 free credit/month
- See `DEPLOYMENT_GUIDE.md` for instructions

For detailed deployment instructions, see:
- `DEPLOYMENT_GUIDE.md` - Complete deployment guide
- `PYTHONANYWHERE_QUICKSTART.md` - Quick start for PythonAnywhere
- `HOSTING_COMPARISON.md` - Platform comparison
- `PRODUCTION_CHECKLIST.md` - Pre/post deployment checklist

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```bash
# Security
SECRET_KEY=your-secret-key-here
DEBUG=False  # Set to False in production
ALLOWED_HOSTS=yourdomain.com,localhost

# Database (optional - defaults to SQLite)
DATABASE_URL=sqlite:///db.sqlite3

# Email Configuration
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Stripe (optional)
STRIPE_PUBLIC_KEY=pk_test_your_key
STRIPE_SECRET_KEY=sk_test_your_key
STRIPE_WEBHOOK_SECRET=whsec_your_secret
```

### Static Files

For production, collect static files:
```bash
python manage.py collectstatic
```

## 👥 User Roles

### Regular Members
- Register and create profile
- View member directory
- RSVP to events
- Apply for welfare programs
- View news and announcements

### Staff/Admin
- Approve/reject member registrations
- Create and manage events
- Manage welfare programs
- Publish news articles
- Access admin panel
- Manage all content

## 📝 Management Commands

### Load Initial Data
```bash
python manage.py load_initial_data
```
Loads sample membership plans and welfare programs.

### Activate Members
```bash
python manage.py activate_members
```
Activates all pending members.

### Test Registration
```bash
python manage.py test_registration
```
Tests the registration system.

## 🧪 Testing

Run tests:
```bash
python manage.py test
```

Check for deployment issues:
```bash
python manage.py check --deploy
```

## 🔒 Security

- CSRF protection enabled
- XSS protection enabled
- SQL injection protection (Django ORM)
- Secure password hashing
- Session security
- File upload validation

For production:
- Set `DEBUG=False`
- Use strong `SECRET_KEY`
- Configure HTTPS
- Set proper `ALLOWED_HOSTS`
- Use environment variables for sensitive data

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For issues, questions, or contributions, please:
- Open an issue on GitHub
- Check the documentation files in the repository
- Review the deployment guides

## 🙏 Acknowledgments

- Built with Django
- Styled with Bootstrap 5
- Icons from Bootstrap Icons
- Form styling with Crispy Forms

## 📚 Documentation

Additional documentation available:
- `GETTING_STARTED.md` - Getting started guide
- `FEATURES_GUIDE.md` - Detailed features documentation
- `PROJECT_OVERVIEW.md` - Project overview
- `DEPLOYMENT_GUIDE.md` - Deployment instructions
- `PRODUCTION_CHECKLIST.md` - Production deployment checklist

## 🗺️ Roadmap

Future enhancements:
- [ ] Mobile app
- [ ] Advanced reporting
- [ ] Email newsletter system
- [ ] Document management
- [ ] Forum/discussion board
- [ ] Volunteer management
- [ ] Donation campaigns
- [ ] Multi-language support

## 📊 Project Status

✅ Core features implemented
✅ Admin panel configured
✅ Member management complete
✅ Event system functional
✅ Payment integration ready
✅ Deployment ready

---

**Built with ❤️ for community service**
