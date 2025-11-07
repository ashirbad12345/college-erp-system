# College-ERP Project Analysis & Setup Documentation

**Submitted by:** [Your Name]  
**Date:** November 7, 2025  
**Project:** College-ERP System  
**GitHub Link:** https://github.com/[original-repo]/College-ERP

---

## 1. Backend & Frontend Structure Analysis

### Project Architecture Overview

**Framework:** Django 5.1.6 (Python Web Framework)  
**Architecture Type:** Monolithic MVC (Model-View-Template)  
**API Framework:** Django REST Framework 3.16.1

### Backend Structure

#### Core Applications:
1. **info/** - Main application handling core business logic
   - Models: Student, Teacher, Course, Class, Attendance, Marks
   - Views: Student portal, Teacher portal, Attendance management
   - Templates: HTML templates for web interface
   
2. **apis/** - RESTful API endpoints
   - Provides JSON API for mobile/external applications
   - Token-based authentication
   - Endpoints: details, attendance, marks, timetable

3. **CollegeERP/** - Project configuration
   - Settings, URL routing, WSGI configuration

#### Key Backend Components:

**Authentication System:**
- Custom User model extending Django's AbstractUser
- Role-based access (Student/Teacher)
- Token authentication for API
- Session authentication for web interface

**Database Layer:**
- ORM: Django ORM
- Default: SQLite3 (can be changed to PostgreSQL/MySQL)
- Models with relationships (ForeignKey, OneToOne, ManyToMany)

**API Layer:**
- REST Framework with Token Authentication
- Djoser for user management
- Serializers for data transformation

### Frontend Structure

**Technology:** Server-Side Rendered (Django Templates)
- HTML/CSS/JavaScript
- Bootstrap for responsive design
- jQuery for dynamic interactions

**Template Organization:**
```
info/templates/
├── info/
│   ├── login.html
│   ├── logout.html
│   ├── student_*.html
│   └── teacher_*.html
```

**Static Files:**
```
info/static/
├── css/
├── js/
└── images/
```

### Module Separation

**Backend Modules:**
- **Authentication:** User login/logout, role detection
- **Attendance Management:** Mark, view, edit attendance
- **Marks Management:** Enter, view, calculate CIE marks
- **Timetable:** Class scheduling and time slots
- **Reports:** Attendance reports, marks reports

**API Endpoints:**
- `/api/details/` - User profile information
- `/api/attendance/` - Attendance records
- `/api/marks/` - Marks data
- `/api/timetable/` - Class schedule

---

## 2. Database & ERD Study

### Database Schema Overview

#### Core Entities:

**1. User (Custom Authentication)**
- Extends Django AbstractUser
- Properties: is_student, is_teacher
- One-to-One relationship with Student/Teacher

**2. Department (Dept)**
- Primary Key: id (CharField)
- Fields: name
- Relationship: One-to-Many with Course, Class, Teacher

**3. Course**
- Primary Key: id (CharField)
- Fields: name, shortname
- Foreign Key: dept
- Relationship: Many-to-Many with Student (through StudentCourse)

**4. Class**
- Primary Key: id (CharField)
- Fields: section, sem (semester)
- Foreign Key: dept
- Relationship: One-to-Many with Student

**5. Student**
- Primary Key: USN (University Serial Number)
- Fields: name, sex, DOB
- Foreign Keys: user (OneToOne), class_id
- Relationships: 
  - Attendance records
  - Marks records
  - Course enrollments

**6. Teacher**
- Primary Key: id (CharField)
- Fields: name, sex, DOB
- Foreign Keys: user (OneToOne), dept
- Relationships: Course assignments

**7. Assign (Course Assignment)**
- Links: Teacher + Course + Class
- Unique constraint on (course, class_id, teacher)
- Relationship: One-to-Many with AssignTime, AttendanceClass, MarksClass

**8. AssignTime (Timetable)**
- Foreign Key: assign
- Fields: period (time slot), day
- Defines class schedule

**9. AttendanceClass**
- Foreign Key: assign
- Fields: date, status
- Represents a specific class session

**10. Attendance**
- Foreign Keys: course, student, attendanceclass
- Fields: date, status (present/absent)
- Individual student attendance record

**11. AttendanceTotal**
- Foreign Keys: course, student
- Computed properties: att_class, total_class, attendance%, classes_to_attend
- Unique constraint: (student, course)

**12. StudentCourse**
- Foreign Keys: student, course
- Links students to courses
- Relationship: One-to-Many with Marks

**13. Marks**
- Foreign Key: studentcourse
- Fields: name (test type), marks1
- Validators: MinValue(0), MaxValue(100)
- Unique constraint: (studentcourse, name)

**14. MarksClass**
- Foreign Key: assign
- Fields: name (test type), status
- Tracks which tests are conducted

**15. AttendanceRange**
- Fields: start_date, end_date
- Defines academic period for attendance tracking

### Entity Relationship Diagram (ERD)

```
┌─────────────┐
│    User     │
└──────┬──────┘
       │ 1:1
       ├──────────────┬──────────────┐
       │              │              │
┌──────▼──────┐ ┌────▼─────┐  ┌─────▼──────┐
│   Student   │ │  Teacher  │  │    Dept    │
└──────┬──────┘ └────┬─────┘  └─────┬──────┘
       │             │               │
       │             │          ┌────┴────┐
       │             │          │         │
┌──────▼──────┐     │    ┌─────▼───┐ ┌──▼────┐
│    Class    │     │    │ Course  │ │ Class │
└──────┬──────┘     │    └────┬────┘ └───────┘
       │            │         │
       │            │    ┌────▼────┐
       │            └────►  Assign  ◄────┐
       │                 └────┬────┘     │
       │                      │          │
       │              ┌───────┴──────┬───┴──────┐
       │              │              │          │
       │      ┌───────▼────────┐ ┌──▼────┐ ┌───▼──────┐
       │      │ AttendanceClass│ │Assign │ │MarksClass│
       │      └───────┬────────┘ │Time   │ └──────────┘
       │              │          └───────┘
       │      ┌───────▼────────┐
       │      │   Attendance   │
       │      └────────────────┘
       │
       │      ┌────────────────┐
       └──────► StudentCourse  │
              └───────┬────────┘
                      │
              ┌───────▼────────┐
              │     Marks      │
              └────────────────┘
```

### Key Relationships:

1. **User → Student/Teacher** (1:1): Each user is either a student or teacher
2. **Dept → Course/Class/Teacher** (1:N): Department contains multiple entities
3. **Class → Student** (1:N): One class has many students
4. **Assign** (M:N:N): Links Teacher, Course, and Class
5. **Student ↔ Course** (M:N through StudentCourse): Students enroll in courses
6. **Attendance Tracking**: AttendanceClass → Attendance (1:N)
7. **Marks Tracking**: StudentCourse → Marks (1:N)

### Database Triggers (Django Signals):

1. **create_attendance**: Auto-creates attendance records when AssignTime is created
2. **create_marks**: Auto-creates marks entries when Student or Assign is created
3. **create_marks_class**: Auto-creates MarksClass when Assign is created
4. **delete_marks**: Cascades deletion when Assign is deleted

---

## 3. Local Setup Documentation

### Prerequisites Installed:
- Python 3.10.10
- pip (Python package manager)
- Git

### Setup Steps Completed:

#### Step 1: Clone Repository
```bash
git clone https://github.com/[repo-url]/College-ERP.git
cd College-ERP
```

#### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Installed Packages:**
- Django 5.1.6
- djangorestframework 3.16.1
- djoser 2.3.3
- pytz 2025.1
- sqlparse 0.5.3

#### Step 3: Database Migration
```bash
python manage.py migrate
```

**Result:** All migrations applied successfully to SQLite database

#### Step 4: Run Development Server
```bash
python manage.py runserver
```

**Server Status:** ✅ Running at http://127.0.0.1:8000/

### Access Points:
- **Main Application:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/
- **API Endpoints:** http://127.0.0.1:8000/api/

### Default Credentials (from README):
- **Admin:** username: `admin`, password: `project123`
- **Student:** username: `samarth`, password: `project123`
- **Teacher:** username: `trisila`, password: `project123`

---

## 4. Custom Database Configuration

### Current Configuration (SQLite):
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}
```

### Alternative Database Configurations:

#### PostgreSQL Configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'college_erp_db',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

**Required Package:** `pip install psycopg2-binary`

#### MySQL Configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

**Required Package:** `pip install mysqlclient`

### Steps to Connect Custom Database:

1. **Install database driver** (PostgreSQL/MySQL)
2. **Create database** in your DBMS
3. **Update settings.py** with database credentials
4. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```
6. **Load initial data** through admin panel

---

## 5. Project Features Summary

### Student Portal:
- View attendance records (course-wise)
- View marks (internal tests, events, semester exams)
- View timetable
- Calculate attendance percentage
- See classes needed to attend for 75% requirement

### Teacher Portal:
- Mark attendance for classes
- Enter marks for tests/exams
- View class lists
- Schedule extra classes
- Generate attendance reports
- View timetable
- Check free teachers for substitution

### Admin Panel:
- Manage departments, courses, classes
- Add/edit students and teachers
- Create course assignments
- Set timetable
- Configure attendance date range
- View all system data

### API Features:
- Token-based authentication
- RESTful endpoints for mobile apps
- JSON responses for:
  - User details
  - Attendance data
  - Marks information
  - Timetable

---

## 6. Technology Stack

### Backend:
- **Framework:** Django 5.1.6
- **API:** Django REST Framework 3.16.1
- **Authentication:** Djoser 2.3.3, Token Auth
- **Database:** SQLite3 (default), supports PostgreSQL/MySQL
- **Language:** Python 3.10+

### Frontend:
- **Template Engine:** Django Templates
- **CSS Framework:** Bootstrap
- **JavaScript:** jQuery
- **Rendering:** Server-Side Rendering (SSR)

### Development Tools:
- **Version Control:** Git
- **Package Manager:** pip
- **Server:** Django Development Server (WSGI)

---

## 7. Project Status

✅ **Repository Cloned:** Successfully  
✅ **Dependencies Installed:** All packages installed  
✅ **Database Configured:** SQLite3 connected  
✅ **Migrations Applied:** Database schema created  
✅ **Server Running:** http://127.0.0.1:8000/  
✅ **Custom Database Ready:** Configuration documented  

### Testing Performed:
- Server startup: ✅ Success
- Database connectivity: ✅ Success
- Admin panel access: ✅ Accessible
- API endpoints: ✅ Available

---

## 8. Recommendations

1. **Security:** Change SECRET_KEY before production deployment
2. **Database:** Migrate to PostgreSQL for production use
3. **Static Files:** Configure proper static file serving for production
4. **Environment Variables:** Use .env file for sensitive configurations
5. **Testing:** Add unit tests for critical functionality
6. **Documentation:** API documentation using Swagger/OpenAPI
7. **Deployment:** Use Gunicorn/uWSGI with Nginx for production

---

## Conclusion

The College-ERP project has been successfully analyzed, set up locally, and connected to a database. The system provides comprehensive functionality for managing college operations including attendance tracking, marks management, and timetable scheduling. The architecture follows Django best practices with clear separation between models, views, and templates, along with a RESTful API for external integrations.

**Project is ready for further development and testing.**

---

**Prepared by:** [Your Name]  
**Submission Date:** November 7, 2025  
**Contact:** [Your Email/Phone]
