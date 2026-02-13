# Non-Profit Association Management Website

## Project Overview

A comprehensive Django-based website for managing a non-profit association serving an ethnic minority community. The platform facilitates community engagement, event management, membership administration, and welfare programs.

## Core Features

### 1. Member Management
- **Registration & Authentication**: Secure user registration with email verification
- **Member Profiles**: Detailed profiles with personal info, skills, interests
- **Member Directory**: Searchable directory for networking
- **Membership Types**: Individual, Family, Student, Senior, Lifetime
- **Status Tracking**: Active, Inactive, Pending, Expired statuses

### 2. Event Management
- **Event Calendar**: Display upcoming cultural and religious events
- **Event Categories**: Religious, Cultural, Social, Educational, Fundraising
- **RSVP System**: Members can register for events
- **Capacity Management**: Set maximum attendees and track registrations
- **Event Details**: Location, date/time, descriptions, images

### 3. Payment Processing
- **Membership Fees**: Process membership payments
- **Donation System**: Accept donations for various funds
- **Payment History**: Track all transactions
- **Multiple Payment Methods**: Stripe, PayPal, Cash, Check, Bank Transfer
- **Membership Plans**: Flexible pricing for different membership types

### 4. Welfare Programs
- **Program Management**: Financial, Medical, Educational, Emergency support
- **Application System**: Members can apply for assistance
- **Request Tracking**: Monitor application status
- **Admin Review**: Workflow for reviewing and approving requests
- **Document Upload**: Support for uploading relevant documents

### 5. News & Announcements
- **News Articles**: Post community news and updates
- **Categories**: Announcements, Events, Community, Achievements
- **Featured Posts**: Highlight important news
- **Rich Content**: Support for images and formatted text

## Technical Architecture

### Backend
- **Framework**: Django 5.0
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Authentication**: Django's built-in auth with custom User model
- **Admin Panel**: Django admin for content management

### Frontend
- **UI Framework**: Bootstrap 5
- **Icons**: Bootstrap Icons
- **Responsive Design**: Mobile-friendly layouts
- **Templates**: Django template engine

### Key Technologies
- **Forms**: Django Crispy Forms with Bootstrap 5
- **Images**: Pillow for image processing
- **Phone Numbers**: django-phonenumber-field
- **Payments**: Stripe integration ready
- **Environment**: python-decouple for configuration

## Project Structure

```
association-website/
├── config/                 # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── members/               # Member management app
│   ├── models.py          # Member model (custom User)
│   ├── views.py           # Registration, login, profile
│   ├── forms.py           # Registration and profile forms
│   └── admin.py           # Admin configuration
├── events/                # Event management app
│   ├── models.py          # Event and Registration models
│   ├── views.py           # Event listing, detail, RSVP
│   └── admin.py           # Event admin
├── payments/              # Payment processing app
│   ├── models.py          # Payment, MembershipPlan, Donation
│   ├── views.py           # Payment processing
│   └── admin.py           # Payment admin
├── welfare/               # Welfare programs app
│   ├── models.py          # WelfareProgram, WelfareRequest
│   ├── views.py           # Program listing, applications
│   └── admin.py           # Welfare admin
├── news/                  # News and announcements app
│   ├── models.py          # NewsArticle model
│   ├── views.py           # News listing and detail
│   └── admin.py           # News admin
├── templates/             # HTML templates
│   ├── base.html          # Base template with navigation
│   ├── home.html          # Homepage
│   ├── members/           # Member templates
│   ├── events/            # Event templates
│   ├── payments/          # Payment templates
│   ├── welfare/           # Welfare templates
│   └── news/              # News templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # User-uploaded files
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── manage.py              # Django management script
└── README.md              # Project documentation
```

## Database Models

### Member (Custom User)
- Extends Django's AbstractUser
- Personal information (name, email, phone, address)
- Membership details (type, status, dates)
- Emergency contact
- Community profile (bio, skills, interests)
- Preferences (newsletter, notifications)

### Event
- Event details (title, description, type)
- Date/time information
- Location and address
- Capacity management
- Registration settings
- Publishing status

### EventRegistration
- Links members to events
- Registration status
- Guest count
- Notes

### Payment
- Payment details (amount, type, method)
- Status tracking
- Transaction IDs
- Links to membership plans

### MembershipPlan
- Plan details (name, description)
- Pricing and duration
- Membership type mapping

### Donation
- Donor information
- Donation amount and type
- Anonymous option
- Recurring donations

### WelfareProgram
- Program details
- Program type
- Eligibility criteria

### WelfareRequest
- Application details
- Status tracking
- Document uploads
- Admin notes

### NewsArticle
- Article content
- Categories
- Featured status
- Author information

## User Roles

### Public Users
- View events and news
- Make donations
- View welfare programs

### Members (Authenticated)
- All public user capabilities
- Register for events
- Access member directory
- Apply for welfare programs
- Manage profile
- View payment history

### Staff/Admin
- All member capabilities
- Manage events
- Review welfare applications
- Process payments
- Post news articles
- Manage members

## Security Features

- CSRF protection
- Password validation
- Secure authentication
- File upload validation
- SQL injection protection (Django ORM)
- XSS protection

## Future Enhancements

### Potential Features
1. **Forum/Discussion Board**: Community discussions
2. **Photo Gallery**: Event photos and albums
3. **Document Library**: Shared resources
4. **Volunteer Management**: Track volunteer hours
5. **Newsletter System**: Email campaigns
6. **SMS Notifications**: Event reminders
7. **Multi-language Support**: Serve diverse community
8. **Mobile App**: Native mobile experience
9. **Calendar Integration**: Export to Google/Apple Calendar
10. **Social Media Integration**: Share events and news

### Technical Improvements
1. **API Development**: REST API for mobile apps
2. **Real-time Features**: WebSocket for notifications
3. **Advanced Search**: Elasticsearch integration
4. **Analytics Dashboard**: Usage statistics
5. **Automated Testing**: Unit and integration tests
6. **CI/CD Pipeline**: Automated deployment
7. **Caching**: Redis for performance
8. **CDN Integration**: Faster static file delivery

## Getting Started

1. **Quick Setup**: Run `quickstart.bat` (Windows)
2. **Manual Setup**: Follow `SETUP_GUIDE.md`
3. **Documentation**: Read `README.md`

## Support & Maintenance

### Regular Tasks
- Monitor welfare applications
- Review and approve events
- Process payments
- Post news updates
- Respond to member inquiries

### Periodic Tasks
- Backup database
- Update membership statuses
- Send renewal reminders
- Generate reports
- Update content

## License

This project is designed for non-profit use. Customize as needed for your community.

## Contact

For questions or support, contact your system administrator.
