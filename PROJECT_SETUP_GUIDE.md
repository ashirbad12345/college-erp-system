# College-ERP: Quick Setup Guide

## Prerequisites
- Python 3.10+
- pip
- Git

## Installation Steps

### 1. Clone Repository
```bash
git clone [repository-url]
cd College-ERP
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup
```bash
# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
```

### 4. Run Server
```bash
python manage.py runserver
```

Access at: http://127.0.0.1:8000/

## Initial Data Setup (via Admin Panel)

Visit http://127.0.0.1:8000/admin/ and add data in this order:

1. **Departments** - e.g., Computer Science, Electronics
2. **Courses** - Link to departments
3. **Classes** - e.g., CSE Sem 5 Section A
4. **Attendance Range** - Set semester start/end dates
5. **Users** - Create user accounts
6. **Teachers** - Link to user accounts
7. **Students** - Link to user accounts and classes
8. **Assign** - Assign teachers to courses and classes
9. **AssignTime** - Set timetable slots

## Custom Database Configuration

### PostgreSQL
```python
# In CollegeERP/settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'college_erp',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Install driver: `pip install psycopg2-binary`

### MySQL
```python
# In CollegeERP/settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Install driver: `pip install mysqlclient`

## Default Login Credentials

- **Admin:** admin / project123
- **Student:** samarth / project123
- **Teacher:** trisila / project123

## API Endpoints

Base URL: http://127.0.0.1:8000/api/

- `/api/details/` - User profile
- `/api/attendance/` - Attendance records
- `/api/marks/` - Marks data
- `/api/timetable/` - Class schedule

**Authentication:** Token-based (include token in header)

## Project Structure

```
College-ERP/
├── CollegeERP/          # Project settings
├── info/                # Main app (students, teachers)
│   ├── models.py        # Database models
│   ├── views.py         # Business logic
│   ├── templates/       # HTML templates
│   └── static/          # CSS, JS, images
├── apis/                # REST API
│   ├── views.py         # API views
│   ├── serializers.py   # Data serializers
│   └── urls.py          # API routes
├── manage.py            # Django CLI
├── requirements.txt     # Dependencies
└── db.sqlite3          # Database file
```

## Common Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Run on different port
python manage.py runserver 8080

# Collect static files (production)
python manage.py collectstatic

# Database shell
python manage.py dbshell

# Django shell
python manage.py shell
```

## Troubleshooting

**Issue:** Module not found  
**Solution:** `pip install -r requirements.txt`

**Issue:** Database locked  
**Solution:** Close other connections to db.sqlite3

**Issue:** Migration conflicts  
**Solution:** `python manage.py migrate --run-syncdb`

**Issue:** Static files not loading  
**Solution:** `python manage.py collectstatic`

## Features

### Student Features
- View attendance (overall & course-wise)
- View marks (tests, events, semester exams)
- View timetable
- Calculate attendance percentage
- See required classes for 75% attendance

### Teacher Features
- Mark attendance
- Enter marks
- View student lists
- Schedule extra classes
- Generate reports
- View timetable
- Check teacher availability

### Admin Features
- Manage all entities
- Configure system settings
- Set attendance periods
- Generate system-wide reports

## Notes

- Default database: SQLite3
- For production: Use PostgreSQL/MySQL
- Change SECRET_KEY in settings.py
- Set DEBUG=False in production
- Configure ALLOWED_HOSTS properly
