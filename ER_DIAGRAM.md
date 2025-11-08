# College-ERP System - Entity Relationship Diagram

**Project:** College Enterprise Resource Planning System  
**Database:** SQLite3 / MySQL  
**Total Entities:** 15  
**Date:** November 7, 2025

---

## Complete Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    COLLEGE-ERP DATABASE                                      │
│                                  Entity Relationship Diagram                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────┘


                                        ┌──────────────────────┐
                                        │        User          │
                                        │   (AbstractUser)     │
                                        ├──────────────────────┤
                                        │ PK: id (Integer)     │
                                        │     username (Char)  │
                                        │     password (Char)  │
                                        │     email (Email)    │
                                        │     first_name       │
                                        │     last_name        │
                                        │     is_staff (Bool)  │
                                        │     is_active (Bool) │
                                        │     date_joined      │
                                        └──────────┬───────────┘
                                                   │
                                                   │ 1:1
                          ┌────────────────────────┼────────────────────────┐
                          │                        │                        │
                          │                        │                        │
               ┌──────────▼──────────┐  ┌─────────▼─────────┐  ┌──────────▼──────────┐
               │      Student        │  │      Teacher      │  │        Dept         │
               ├─────────────────────┤  ├───────────────────┤  ├─────────────────────┤
               │ PK: USN (Char)      │  │ PK: id (Char)     │  │ PK: id (Char)       │
               │ FK: user_id (1:1)   │  │ FK: user_id (1:1) │  │     name (Char)     │
               │ FK: class_id        │  │ FK: dept_id       │  └──────────┬──────────┘
               │     name (Char)     │  │     name (Char)   │             │
               │     sex (Choice)    │  │     sex (Choice)  │             │ 1:N
               │     DOB (Date)      │  │     DOB (Date)    │             │
               └──────────┬──────────┘  └─────────┬─────────┘    ┌────────┴────────┐
                          │                       │               │                 │
                          │                       │          ┌────▼─────┐     ┌────▼─────┐
                          │                       │          │  Course  │     │  Class   │
                          │                       │          ├──────────┤     ├──────────┤
                          │                       │          │ PK: id   │     │ PK: id   │
                          │                       │          │ FK: dept │     │ FK: dept │
                          │                       │          │   name   │     │  section │
                          │                       │          │shortname │     │   sem    │
                          │                       │          └────┬─────┘     └────┬─────┘
                          │                       │               │                │
                          │                       │               │ N:N:N          │
                          │                       │               │                │
                          │                       └───────────────┼────────────────┘
                          │                                       │
                          │                               ┌───────▼────────┐
                          │                               │     Assign     │
                          │                               ├────────────────┤
                          │                               │ PK: id (Auto)  │
                          │                               │ FK: class_id   │
                          │                               │ FK: course_id  │
                          │                               │ FK: teacher_id │
                          │                               │ UNIQUE(course, │
                          │                               │  class,teacher)│
                          │                               └───────┬────────┘
                          │                                       │
                          │               ┌───────────────────────┼───────────────────────┐
                          │               │                       │                       │
                          │               │                       │                       │
                          │       ┌───────▼──────────┐  ┌─────────▼────────┐  ┌─────────▼────────┐
                          │       │   AssignTime     │  │ AttendanceClass  │  │   MarksClass     │
                          │       │   (Timetable)    │  │                  │  │                  │
                          │       ├──────────────────┤  ├──────────────────┤  ├──────────────────┤
                          │       │ PK: id (Auto)    │  │ PK: id (Auto)    │  │ PK: id (Auto)    │
                          │       │ FK: assign_id    │  │ FK: assign_id    │  │ FK: assign_id    │
                          │       │     period       │  │     date (Date)  │  │     name (Choice)│
                          │       │     day (Choice) │  │     status (Int) │  │     status (Bool)│
                          │       └──────────────────┘  └──────────┬───────┘  └──────────────────┘
                          │                                        │
                          │                                        │ 1:N
                          │                                        │
                          │                               ┌────────▼────────┐
                          │                               │   Attendance    │
                          │                               ├─────────────────┤
                          │                               │ PK: id (Auto)   │
                          │                               │ FK: course_id   │
                          │                               │ FK: student_id  │
                          │                               │ FK: att_class_id│
                          │                               │     date (Date) │
                          │                               │     status(Bool)│
                          │                               └─────────────────┘
                          │
                          │
                          │                               ┌─────────────────┐
                          └───────────────────────────────►  StudentCourse  │
                                                          ├─────────────────┤
                                                          │ PK: id (Auto)   │
                                                          │ FK: student_id  │
                                                          │ FK: course_id   │
                                                          │ UNIQUE(student, │
                                                          │        course)  │
                                                          └────────┬────────┘
                                                                   │
                                                                   │ 1:N
                                                                   │
                                                          ┌────────▼────────┐
                                                          │      Marks      │
                                                          ├─────────────────┤
                                                          │ PK: id (Auto)   │
                                                          │ FK: stud_course │
                                                          │     name(Choice)│
                                                          │     marks1 (Int)│
                                                          │ UNIQUE(stud_    │
                                                          │  course, name)  │
                                                          └─────────────────┘


                          ┌──────────────────┐              ┌──────────────────┐
                          │AttendanceRange   │              │ AttendanceTotal  │
                          ├──────────────────┤              ├──────────────────┤
                          │ PK: id (Auto)    │              │ PK: id (Auto)    │
                          │   start_date     │              │ FK: course_id    │
                          │   end_date       │              │ FK: student_id   │
                          └──────────────────┘              │ UNIQUE(student,  │
                          (System Config)                   │        course)   │
                                                           └──────────────────┘
                                                           (Computed View)
```

---

## Detailed Entity Descriptions

### 1. User (Authentication)
**Purpose:** Core authentication and user management  
**Type:** Django AbstractUser extension  
**Relationships:**
- 1:1 with Student
- 1:1 with Teacher

**Key Fields:**
- `id` (PK) - Auto-increment integer
- `username` - Unique username
- `password` - Hashed password
- `email` - Email address
- `is_staff` - Admin flag
- `is_active` - Active status

**Properties:**
- `is_student` - Returns True if user has Student profile
- `is_teacher` - Returns True if user has Teacher profile

---

### 2. Dept (Department)
**Purpose:** College departments  
**Type:** Core entity  
**Relationships:**
- 1:N with Course
- 1:N with Class
- 1:N with Teacher

**Key Fields:**
- `id` (PK) - CharField (e.g., 'CSE', 'ECE')
- `name` - Department name

**Example Data:**
- CSE - Computer Science Engineering
- ECE - Electronics and Communication
- MECH - Mechanical Engineering

---

### 3. Course
**Purpose:** Academic courses  
**Type:** Core entity  
**Relationships:**
- N:1 with Dept
- N:N:N with Teacher and Class (through Assign)
- N:N with Student (through StudentCourse)

**Key Fields:**
- `id` (PK) - CharField (e.g., 'CS101')
- `dept_id` (FK) - Department
- `name` - Course name
- `shortname` - Short code

**Example Data:**
- CS101 - Data Structures (DS)
- CS102 - Database Management (DBMS)

---

### 4. Class
**Purpose:** Student classes/sections  
**Type:** Core entity  
**Relationships:**
- N:1 with Dept
- 1:N with Student
- N:N:N with Teacher and Course (through Assign)

**Key Fields:**
- `id` (PK) - CharField (e.g., 'CSE-5-A')
- `dept_id` (FK) - Department
- `section` - Section name
- `sem` - Semester number

**Example Data:**
- CSE-5-A - Computer Science, Semester 5, Section A

---

### 5. Student
**Purpose:** Student profiles  
**Type:** Core entity  
**Relationships:**
- 1:1 with User
- N:1 with Class
- N:N with Course (through StudentCourse)
- 1:N with Attendance

**Key Fields:**
- `USN` (PK) - University Serial Number
- `user_id` (FK) - User account (1:1)
- `class_id` (FK) - Class
- `name` - Full name
- `sex` - Gender (Male/Female)
- `DOB` - Date of birth

**Example Data:**
- 1MS20CS001 - Rahul Verma

---

### 6. Teacher
**Purpose:** Teacher profiles  
**Type:** Core entity  
**Relationships:**
- 1:1 with User
- N:1 with Dept
- 1:N with Assign

**Key Fields:**
- `id` (PK) - CharField (e.g., 'T001')
- `user_id` (FK) - User account (1:1)
- `dept_id` (FK) - Department
- `name` - Full name
- `sex` - Gender (Male/Female)
- `DOB` - Date of birth

**Example Data:**
- T001 - Dr. Rajesh Kumar

---

### 7. Assign (Course Assignment)
**Purpose:** Links Teacher, Course, and Class  
**Type:** Junction entity  
**Relationships:**
- N:1 with Class
- N:1 with Course
- N:1 with Teacher
- 1:N with AssignTime
- 1:N with AttendanceClass
- 1:N with MarksClass

**Key Fields:**
- `id` (PK) - Auto-increment
- `class_id` (FK) - Class
- `course_id` (FK) - Course
- `teacher_id` (FK) - Teacher

**Constraints:**
- UNIQUE(course_id, class_id, teacher_id)

**Meaning:** "Teacher X teaches Course Y to Class Z"

---

### 8. AssignTime (Timetable)
**Purpose:** Class schedule/timetable  
**Type:** Schedule entity  
**Relationships:**
- N:1 with Assign

**Key Fields:**
- `id` (PK) - Auto-increment
- `assign_id` (FK) - Assignment
- `period` - Time slot (e.g., '9:30 - 10:30')
- `day` - Day of week (Monday-Saturday)

**Time Slots:**
- 7:30 - 8:30
- 8:30 - 9:30
- 9:30 - 10:30
- 11:00 - 11:50
- 11:50 - 12:40
- 12:40 - 1:30
- 2:30 - 3:30
- 3:30 - 4:30
- 4:30 - 5:30

**Trigger:** On create → generates AttendanceClass records

---

### 9. AttendanceClass
**Purpose:** Scheduled class sessions  
**Type:** Session entity  
**Relationships:**
- N:1 with Assign
- 1:N with Attendance

**Key Fields:**
- `id` (PK) - Auto-increment
- `assign_id` (FK) - Assignment
- `date` - Class date
- `status` - Conducted status (0=not held, 1=held)

**Purpose:** Represents a specific class session on a date

---

### 10. Attendance
**Purpose:** Individual student attendance  
**Type:** Transaction entity  
**Relationships:**
- N:1 with Course
- N:1 with Student
- N:1 with AttendanceClass

**Key Fields:**
- `id` (PK) - Auto-increment
- `course_id` (FK) - Course
- `student_id` (FK) - Student
- `attendanceclass_id` (FK) - Class session
- `date` - Attendance date
- `status` - Present/Absent (True/False)

---

### 11. AttendanceTotal
**Purpose:** Attendance summary (computed)  
**Type:** Summary entity  
**Relationships:**
- N:1 with Course
- N:1 with Student

**Key Fields:**
- `id` (PK) - Auto-increment
- `course_id` (FK) - Course
- `student_id` (FK) - Student

**Constraints:**
- UNIQUE(student_id, course_id)

**Computed Properties:**
- `att_class` - Classes attended
- `total_class` - Total classes
- `attendance` - Percentage
- `classes_to_attend` - Classes needed for 75%

---

### 12. AttendanceRange
**Purpose:** Academic period configuration  
**Type:** Configuration entity  
**Relationships:** None (standalone)

**Key Fields:**
- `id` (PK) - Auto-increment
- `start_date` - Semester start
- `end_date` - Semester end

**Purpose:** Defines date range for attendance tracking

---

### 13. StudentCourse
**Purpose:** Student enrollment in courses  
**Type:** Junction entity  
**Relationships:**
- N:1 with Student
- N:1 with Course
- 1:N with Marks

**Key Fields:**
- `id` (PK) - Auto-increment
- `student_id` (FK) - Student
- `course_id` (FK) - Course

**Constraints:**
- UNIQUE(student_id, course_id)

**Methods:**
- `get_cie()` - Calculate CIE marks
- `get_attendance()` - Get attendance %

---

### 14. Marks
**Purpose:** Test marks storage  
**Type:** Transaction entity  
**Relationships:**
- N:1 with StudentCourse

**Key Fields:**
- `id` (PK) - Auto-increment
- `studentcourse_id` (FK) - Student-Course
- `name` - Test type
- `marks1` - Marks obtained (0-100)

**Constraints:**
- UNIQUE(studentcourse_id, name)

**Test Types:**
- Internal test 1 (20 marks)
- Internal test 2 (20 marks)
- Internal test 3 (20 marks)
- Event 1 (20 marks)
- Event 2 (20 marks)
- Semester End Exam (100 marks)

---

### 15. MarksClass
**Purpose:** Test scheduling  
**Type:** Schedule entity  
**Relationships:**
- N:1 with Assign

**Key Fields:**
- `id` (PK) - Auto-increment
- `assign_id` (FK) - Assignment
- `name` - Test type
- `status` - Conducted status (True/False)

**Constraints:**
- UNIQUE(assign_id, name)

---

## Relationship Summary

### One-to-One (1:1)
| Entity 1 | Relationship | Entity 2 |
|----------|--------------|----------|
| User | ↔ | Student |
| User | ↔ | Teacher |

### One-to-Many (1:N)
| Parent | Relationship | Child |
|--------|--------------|-------|
| Dept | → | Course |
| Dept | → | Class |
| Dept | → | Teacher |
| Class | → | Student |
| Assign | → | AssignTime |
| Assign | → | AttendanceClass |
| Assign | → | MarksClass |
| AttendanceClass | → | Attendance |
| StudentCourse | → | Marks |
| Course | → | Attendance |
| Student | → | Attendance |

### Many-to-Many (M:N)
| Entity 1 | Through | Entity 2 |
|----------|---------|----------|
| Student | StudentCourse | Course |
| Teacher + Course | Assign | Class |

---

## Database Constraints

### Primary Keys
All tables have primary keys:
- Auto-increment: Most tables
- CharField: Dept, Course, Class, Student, Teacher

### Foreign Keys
- All foreign keys have ON DELETE CASCADE
- Maintains referential integrity
- Automatic cleanup on deletion

### Unique Constraints
1. `Assign`: (course_id, class_id, teacher_id)
2. `StudentCourse`: (student_id, course_id)
3. `AttendanceTotal`: (student_id, course_id)
4. `Marks`: (studentcourse_id, name)
5. `MarksClass`: (assign_id, name)

### Check Constraints
- `Marks.marks1`: 0-100 range
- `Student.sex`: Male/Female
- `Teacher.sex`: Male/Female
- `AssignTime.day`: Monday-Saturday
- `AssignTime.period`: Predefined time slots

---

## Database Triggers (Django Signals)

### 1. create_attendance
**Trigger:** post_save on AssignTime  
**Action:** Creates AttendanceClass records  
**Logic:**
```python
When AssignTime is created:
  For each date in AttendanceRange:
    If date.weekday matches AssignTime.day:
      Create AttendanceClass(date, assign)
```

### 2. create_marks (Student)
**Trigger:** post_save on Student  
**Action:** Creates StudentCourse and Marks  
**Logic:**
```python
When Student is created:
  For each Assign in student's class:
    Create StudentCourse(student, course)
    Create 6 Marks records (IT1, IT2, IT3, E1, E2, SEE)
```

### 3. create_marks (Assign)
**Trigger:** post_save on Assign  
**Action:** Creates StudentCourse and Marks  
**Logic:**
```python
When Assign is created:
  For each Student in the class:
    Create StudentCourse(student, course)
    Create 6 Marks records
```

### 4. create_marks_class
**Trigger:** post_save on Assign  
**Action:** Creates MarksClass records  
**Logic:**
```python
When Assign is created:
  For each test type:
    Create MarksClass(assign, test_name)
```

### 5. delete_marks
**Trigger:** post_delete on Assign  
**Action:** Deletes StudentCourse records  
**Logic:**
```python
When Assign is deleted:
  Delete StudentCourse for affected students
  Cascade deletes Marks records
```

---

## Data Flow Examples

### Example 1: Student Enrollment Flow
```
1. Admin creates Student with Class
   ↓
2. Trigger creates StudentCourse for all Assigns in that Class
   ↓
3. Trigger creates 6 Marks records per StudentCourse
   ↓
4. Student can now view courses and marks
```

### Example 2: Attendance Marking Flow
```
1. Teacher selects Assign (Course + Class)
   ↓
2. System shows AttendanceClass for today
   ↓
3. Teacher marks Attendance for each Student
   ↓
4. AttendanceTotal automatically updates
   ↓
5. Student sees updated attendance percentage
```

### Example 3: Marks Entry Flow
```
1. Teacher selects Assign
   ↓
2. Teacher selects MarksClass (test type)
   ↓
3. System shows StudentCourse list
   ↓
4. Teacher enters Marks for each student
   ↓
5. CIE calculation updates automatically
   ↓
6. Student sees updated marks
```

---

## Indexes & Performance

### Automatic Indexes
Django automatically creates indexes for:
- Primary keys (all tables)
- Foreign keys (all relationships)
- Unique constraints

### Recommended Additional Indexes
```sql
CREATE INDEX idx_attendance_student_course ON Attendance(student_id, course_id);
CREATE INDEX idx_attendance_date ON Attendance(date);
CREATE INDEX idx_marks_studentcourse ON Marks(studentcourse_id);
CREATE INDEX idx_assigntime_day ON AssignTime(day);
```

### Query Optimization
- Use `select_related()` for FK lookups
- Use `prefetch_related()` for reverse FK
- Cache computed properties
- Index date fields for range queries

---

## Database Statistics

### Current Data (Sample)
- Departments: 8
- Courses: 21
- Classes: 10
- Teachers: 22
- Students: 61
- Assignments: 26
- Timetable Entries: 79
- Attendance Classes: 1,080
- Attendance Records: 103+
- Marks Records: 1,434

### Estimated Size (Production)
For a college with:
- 10 Departments
- 100 Courses
- 50 Classes
- 2,000 Students
- 200 Teachers
- 500 Assignments
- 180 days/semester

**Estimated Records:**
- Students: 2,000
- StudentCourse: 10,000
- Marks: 60,000
- AttendanceClass: 90,000
- Attendance: 1,800,000

**Total DB Size:** ~500 MB (SQLite), ~300 MB (MySQL)

---

## Normalization

### Normal Forms Achieved

**1NF (First Normal Form):** ✅
- All attributes are atomic
- No repeating groups
- Each cell contains single value

**2NF (Second Normal Form):** ✅
- Meets 1NF
- No partial dependencies
- All non-key attributes depend on entire primary key

**3NF (Third Normal Form):** ✅
- Meets 2NF
- No transitive dependencies
- All attributes depend only on primary key

**BCNF (Boyce-Codd Normal Form):** ✅
- Meets 3NF
- Every determinant is a candidate key

---

## Conclusion

This ER diagram represents a well-normalized, scalable database design for a college management system with:

- ✅ 15 core entities
- ✅ Complex relationships (1:1, 1:N, M:N)
- ✅ Proper constraints and indexes
- ✅ Automated data management
- ✅ Referential integrity
- ✅ Production-ready design

---

**Document Version:** 1.0  
**Last Updated:** November 7, 2025  
**Status:** Final
