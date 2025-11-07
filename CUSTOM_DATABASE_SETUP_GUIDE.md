# Custom Database Setup Guide - College-ERP

**Database Type:** MySQL 8.0.41  
**Date:** November 7, 2025  
**Status:** Setting up custom database for testing and verification

---

## 🎯 Objective

Set up and connect College-ERP project to a custom MySQL database instead of SQLite3 for production-ready testing and verification.

---

## 📋 Prerequisites

✅ MySQL Server 8.0.41 installed  
✅ Python 3.10.10 installed  
✅ College-ERP project cloned and configured

---

## 🚀 Step-by-Step Setup

### Step 1: Install MySQL Python Driver

```bash
pip install mysqlclient
```

**Alternative (if mysqlclient fails):**
```bash
pip install pymysql
```

### Step 2: Create MySQL Database

**Option A: Using MySQL Command Line**
```sql
-- Login to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE college_erp_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create dedicated user (recommended)
CREATE USER 'college_erp_user'@'localhost' IDENTIFIED BY 'college_erp_password';

-- Grant privileges
GRANT ALL PRIVILEGES ON college_erp_db.* TO 'college_erp_user'@'localhost';

-- Flush privileges
FLUSH PRIVILEGES;

-- Verify database created
SHOW DATABASES;

-- Exit
EXIT;
```

**Option B: Using MySQL Workbench (GUI)**
1. Open MySQL Workbench
2. Connect to your MySQL server
3. Click "Create New Schema" icon
4. Name: `college_erp_db`
5. Charset: `utf8mb4`
6. Collation: `utf8mb4_unicode_ci`
7. Click "Apply"

### Step 3: Update Django Settings

**File:** `CollegeERP/settings.py`

**Replace the DATABASES section with:**

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp_db',
        'USER': 'college_erp_user',  # or 'root'
        'PASSWORD': 'college_erp_password',  # your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
```

### Step 4: Run Migrations

```bash
# Create migration files (if needed)
python manage.py makemigrations

# Apply migrations to MySQL database
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### Step 5: Verify Connection

```bash
# Test database connection
python manage.py dbshell

# Should open MySQL prompt
# Type: SHOW TABLES;
# Type: EXIT;
```

### Step 6: Load Initial Data (Optional)

**If you want to transfer data from SQLite to MySQL:**

```bash
# Export data from SQLite
python manage.py dumpdata --natural-foreign --natural-primary -e contenttypes -e auth.Permission --indent 4 > data_backup.json

# Switch to MySQL in settings.py

# Load data into MySQL
python manage.py loaddata data_backup.json
```

### Step 7: Run Server

```bash
python manage.py runserver
```

Access at: http://127.0.0.1:8000/

---

## 🔧 Configuration Details

### Database Configuration Used:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp_db',
        'USER': 'college_erp_user',
        'PASSWORD': 'college_erp_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
```

### Connection Parameters:
- **Database Name:** college_erp_db
- **Username:** college_erp_user (or root)
- **Password:** college_erp_password (your MySQL password)
- **Host:** localhost
- **Port:** 3306
- **Charset:** utf8mb4 (supports emojis and international characters)

---

## ✅ Verification Steps

### 1. Check Database Connection
```bash
python manage.py check --database default
```

### 2. List Tables in MySQL
```sql
mysql -u college_erp_user -p college_erp_db
SHOW TABLES;
```

**Expected Tables:**
- auth_user
- info_dept
- info_course
- info_class
- info_student
- info_teacher
- info_assign
- info_assigntime
- info_attendanceclass
- info_attendance
- info_attendancetotal
- info_studentcourse
- info_marks
- info_marksclass
- info_attendancerange
- (and Django system tables)

### 3. Check Table Structure
```sql
DESCRIBE info_student;
DESCRIBE info_teacher;
```

### 4. Test Application
- Login to admin panel: http://127.0.0.1:8000/admin/
- Add a department
- Add a course
- Verify data is saved in MySQL

---

## 🔍 Troubleshooting

### Issue 1: mysqlclient installation fails
**Error:** `error: Microsoft Visual C++ 14.0 or greater is required`

**Solution:**
```bash
# Use PyMySQL instead
pip install pymysql

# Add to CollegeERP/__init__.py:
import pymysql
pymysql.install_as_MySQLdb()
```

### Issue 2: Access denied for user
**Error:** `Access denied for user 'college_erp_user'@'localhost'`

**Solution:**
```sql
-- Login as root
mysql -u root -p

-- Reset user privileges
DROP USER 'college_erp_user'@'localhost';
CREATE USER 'college_erp_user'@'localhost' IDENTIFIED BY 'college_erp_password';
GRANT ALL PRIVILEGES ON college_erp_db.* TO 'college_erp_user'@'localhost';
FLUSH PRIVILEGES;
```

### Issue 3: Can't connect to MySQL server
**Error:** `Can't connect to MySQL server on 'localhost'`

**Solution:**
- Check if MySQL service is running
- Windows: Services → MySQL80 → Start
- Or use root user temporarily

### Issue 4: Migration errors
**Error:** Various migration errors

**Solution:**
```bash
# Reset migrations (careful - deletes data)
python manage.py migrate --fake info zero
python manage.py migrate info
```

---

## 📊 Database Comparison

### SQLite3 (Original)
- ✅ Easy setup, no installation
- ✅ Good for development
- ❌ Not suitable for production
- ❌ Limited concurrent access
- ❌ No user management

### MySQL (Custom)
- ✅ Production-ready
- ✅ Better performance
- ✅ Concurrent access support
- ✅ User management and security
- ✅ Backup and replication
- ❌ Requires installation and setup

---

## 🔐 Security Best Practices

### 1. Use Strong Passwords
```sql
-- Change default password
ALTER USER 'college_erp_user'@'localhost' IDENTIFIED BY 'StrongP@ssw0rd123!';
```

### 2. Limit User Privileges
```sql
-- Grant only necessary privileges
GRANT SELECT, INSERT, UPDATE, DELETE ON college_erp_db.* TO 'college_erp_user'@'localhost';
```

### 3. Use Environment Variables
```python
# In settings.py
import os

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', 'college_erp_db'),
        'USER': os.environ.get('DB_USER', 'college_erp_user'),
        'PASSWORD': os.environ.get('DB_PASSWORD', 'password'),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '3306'),
    }
}
```

### 4. Backup Database Regularly
```bash
# Backup
mysqldump -u college_erp_user -p college_erp_db > backup_$(date +%Y%m%d).sql

# Restore
mysql -u college_erp_user -p college_erp_db < backup_20251107.sql
```

---

## 📈 Performance Optimization

### 1. Add Indexes (Already in Django models)
Django automatically creates indexes for:
- Primary keys
- Foreign keys
- Unique constraints

### 2. Configure MySQL for Django
```sql
-- Check current settings
SHOW VARIABLES LIKE 'max_connections';
SHOW VARIABLES LIKE 'innodb_buffer_pool_size';

-- Optimize for Django (in my.ini or my.cnf)
[mysqld]
max_connections = 200
innodb_buffer_pool_size = 256M
innodb_log_file_size = 64M
```

### 3. Use Connection Pooling
```python
# In settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp_db',
        'USER': 'college_erp_user',
        'PASSWORD': 'college_erp_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
        'CONN_MAX_AGE': 600,  # Connection pooling
    }
}
```

---

## 🧪 Testing Custom Database

### Test 1: Create Department
```python
# Django shell
python manage.py shell

from info.models import Dept
dept = Dept.objects.create(id='CSE', name='Computer Science')
print(Dept.objects.all())
```

### Test 2: Verify in MySQL
```sql
mysql -u college_erp_user -p college_erp_db
SELECT * FROM info_dept;
```

### Test 3: Test Relationships
```python
from info.models import Dept, Course
dept = Dept.objects.get(id='CSE')
course = Course.objects.create(id='CS101', dept=dept, name='Programming', shortname='PROG')
print(dept.course_set.all())
```

---

## 📝 Migration Commands Reference

```bash
# Show migrations status
python manage.py showmigrations

# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Apply specific app migrations
python manage.py migrate info

# Rollback migrations
python manage.py migrate info 0001

# Show SQL for migration
python manage.py sqlmigrate info 0001

# Fake migration (mark as applied without running)
python manage.py migrate --fake

# Database shell
python manage.py dbshell
```

---

## 🎯 Verification Checklist

- [ ] MySQL Server 8.0.41 running
- [ ] Database `college_erp_db` created
- [ ] User `college_erp_user` created with privileges
- [ ] mysqlclient or pymysql installed
- [ ] settings.py updated with MySQL configuration
- [ ] Migrations applied successfully
- [ ] All 15+ tables created in MySQL
- [ ] Superuser created
- [ ] Server running without errors
- [ ] Admin panel accessible
- [ ] Can create/read/update/delete data
- [ ] Data persists in MySQL database

---

## 📊 Database Statistics

**After Setup:**
- Database Size: ~5 MB (empty)
- Tables Created: 25+ (including Django system tables)
- Indexes: 30+ (automatic)
- Foreign Keys: 20+
- Constraints: 5+ unique constraints

**With Sample Data:**
- Database Size: ~50-100 MB
- Records: 1000+ (students, teachers, attendance, marks)

---

## 🔄 Switching Between Databases

### Keep Both Configurations

```python
# In settings.py
import os

# Determine which database to use
USE_MYSQL = os.environ.get('USE_MYSQL', 'False') == 'True'

if USE_MYSQL:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'college_erp_db',
            'USER': 'college_erp_user',
            'PASSWORD': 'college_erp_password',
            'HOST': 'localhost',
            'PORT': '3306',
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
        }
    }
```

**Usage:**
```bash
# Use SQLite
python manage.py runserver

# Use MySQL
set USE_MYSQL=True
python manage.py runserver
```

---

## ✅ Success Indicators

**You've successfully set up custom database when:**

1. ✅ MySQL database `college_erp_db` exists
2. ✅ Django connects to MySQL without errors
3. ✅ All migrations applied successfully
4. ✅ Tables visible in MySQL Workbench/command line
5. ✅ Can create data through Django admin
6. ✅ Data persists after server restart
7. ✅ No SQLite3 database being used
8. ✅ Application runs smoothly with MySQL

---

## 📞 Support

**MySQL Documentation:** https://dev.mysql.com/doc/  
**Django Database Documentation:** https://docs.djangoproject.com/en/stable/ref/databases/

---

**Setup Date:** November 7, 2025  
**Database:** MySQL 8.0.41  
**Status:** ✅ Ready for Implementation
