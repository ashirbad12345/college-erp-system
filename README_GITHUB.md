# 🎓 College-ERP System

A comprehensive Enterprise Resource Planning (ERP) system for college management built with Django.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.1.6-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Overview

College-ERP is a web-based application designed to manage college operations including student enrollment, teacher assignments, attendance tracking, marks management, and timetable scheduling.

### ✨ Key Features

- 👥 **User Management** - Admin, Teacher, and Student roles
- 📊 **Attendance Tracking** - Real-time attendance management
- 📝 **Marks Management** - Test marks and CIE calculation
- 📅 **Timetable** - Class scheduling and management
- 📈 **Reports** - Attendance and marks reports
- 🔐 **Secure Authentication** - Role-based access control
- 📱 **REST API** - Mobile app integration ready

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- pip
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/[your-username]/College-ERP.git
cd College-ERP

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Add sample data (optional)
python add_more_sample_data.py

# Run development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## 📊 Database Schema

The system uses 15 core entities with complex relationships:

- **User** - Authentication
- **Department** - College departments
- **Course** - Academic courses
- **Class** - Student classes
- **Student** - Student profiles
- **Teacher** - Teacher profiles
- **Assign** - Course assignments
- **Attendance** - Attendance records
- **Marks** - Test marks
- And more...

See [DATABASE_ERD_DETAILED.md](DATABASE_ERD_DETAILED.md) for complete ER diagram.

## 🎯 Features

### For Administrators
- Manage departments, courses, and classes
- Create teacher and student accounts
- Assign teachers to courses
- Configure system settings

### For Teachers
- Mark attendance
- Enter test marks
- View class lists
- Generate reports
- Check timetable

### For Students
- View attendance (overall and course-wise)
- Check marks and CIE
- View timetable
- Track academic progress

## 🔧 Technology Stack

**Backend:**
- Django 5.1.6
- Django REST Framework 3.16.1
- Python 3.10+

**Database:**
- SQLite3 (Development)
- MySQL 8.0+ (Production)

**Frontend:**
- Django Templates
- Bootstrap
- jQuery

## 📱 API Endpoints

```
POST   /api/auth/token/login/     - Get authentication token
GET    /api/details/              - User profile
GET    /api/attendance/           - Attendance records
GET    /api/marks/                - Marks data
GET    /api/timetable/            - Class schedule
```

## 🔑 Default Credentials

**Admin:**
- Username: `admin`
- Password: `project123`

**Teacher:**
- Username: `dr_rajesh_kumar`
- Password: `project123`

**Student:**
- Username: `rahul_verma`
- Password: `project123`

## 📖 Documentation

- [Project Report](PROJECT_REPORT.md) - Complete project documentation
- [Database Design](DATABASE_ERD_DETAILED.md) - ER diagram and schema
- [Setup Guide](PROJECT_SETUP_GUIDE.md) - Detailed installation
- [Database Contents](DATABASE_CONTENTS.md) - Sample data details
- [MySQL Setup](CUSTOM_DATABASE_SETUP_GUIDE.md) - Production database

## 🗂️ Project Structure

```
College-ERP/
├── CollegeERP/          # Project configuration
├── info/                # Main application
├── apis/                # REST API
├── manage.py            # Django CLI
├── requirements.txt     # Dependencies
├── db.sqlite3          # Database
└── Documentation/       # Project docs
```

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Check for issues
python manage.py check

# Verify database
python manage.py dbshell
```

## 🚀 Deployment

### Production Setup

1. **Update settings:**
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
```

2. **Configure database:**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

3. **Collect static files:**
```bash
python manage.py collectstatic
```

4. **Use WSGI server:**
```bash
gunicorn CollegeERP.wsgi:application
```

See [CUSTOM_DATABASE_SETUP_GUIDE.md](CUSTOM_DATABASE_SETUP_GUIDE.md) for detailed deployment instructions.

## 📊 Statistics

- **Database Tables:** 25+
- **Code Lines:** 3,500+
- **API Endpoints:** 4
- **User Roles:** 3
- **Features:** 20+

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **[Your Name]** - Initial work

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Framework
- Django REST Framework
- All contributors

## 📧 Contact

- **Email:** [your-email@example.com]
- **GitHub:** [@your-username](https://github.com/your-username)
- **Project Link:** [https://github.com/your-username/College-ERP](https://github.com/your-username/College-ERP)

## 📸 Screenshots

### Admin Dashboard
![Admin Dashboard](screenshots/admin.png)

### Teacher Portal
![Teacher Portal](screenshots/teacher.png)

### Student Portal
![Student Portal](screenshots/student.png)

---

**Made with ❤️ using Django**
