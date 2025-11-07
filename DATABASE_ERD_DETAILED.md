# College-ERP Database Schema & ERD

## Entity Relationship Diagram

### Visual Representation

```
                                    ┌──────────────────┐
                                    │      User        │
                                    │ (AbstractUser)   │
                                    ├──────────────────┤
                                    │ PK: id           │
                                    │    username      │
                                    │    password      │
                                    │    email         │
                                    └────────┬─────────┘
                                             │
                                             │ 1:1
                    ┌────────────────────────┼────────────────────────┐
                    │                        │                        │
         ┌──────────▼─────────┐   ┌─────────▼────────┐   ┌──────────▼─────────┐
         │      Student       │   │     Teacher      │   │       Dept         │
         ├────────────────────┤   ├──────────────────┤   ├────────────────────┤
         │ PK: USN            │   │ PK: id           │   │ PK: id             │
         │ FK: user_id (1:1)  │   │ FK: user_id(1:1) │   │    name            │
         │ FK: class_id       │   │ FK: dept_id      │   └──────────┬─────────┘
         │    name            │   │    name          │              │
         │    sex             │   │    sex           │              │ 1:N
         │    DOB             │   │    DOB           │    ┌─────────┴─────────┐
         └──────────┬─────────┘   └─────────┬────────┘    │                   │
                    │                       │         ┌───▼──────┐      ┌─────▼─────┐
                    │                       │         │  Course  │      │   Class   │
                    │                       │         ├──────────┤      ├───────────┤
                    │                       │         │ PK: id   │      │ PK: id    │
                    │                       │         │ FK:dept  │      │ FK: dept  │
                    │                       │         │   name   │      │   section │
                    │                       │         │shortname │      │   sem     │
                    │                       │         └────┬─────┘      └─────┬─────┘
                    │                       │              │                  │
                    │                       │              │ N:N:N            │
                    │                       │              │                  │
                    │                       └──────────────┼──────────────────┘
                    │                                      │
                    │                              ┌───────▼────────┐
                    │                              │     Assign     │
                    │                              ├────────────────┤
                    │                              │ PK: id         │
                    │                              │ FK: class_id   │
                    │                              │ FK: course_id  │
                    │                              │ FK: teacher_id │
                    │                              │ UNIQUE(course, │
                    │                              │  class,teacher)│
                    │                              └───────┬────────┘
                    │                                      │
                    │                      ┌───────────────┼───────────────┐
                    │                      │               │               │
                    │              ┌───────▼──────┐ ┌──────▼──────┐ ┌─────▼────────┐
                    │              │  AssignTime  │ │Attendance   │ │  MarksClass  │
                    │              │  (Timetable) │ │   Class     │ │              │
                    │              ├──────────────┤ ├─────────────┤ ├──────────────┤
                    │              │ PK: id       │ │ PK: id      │ │ PK: id       │
                    │              │ FK: assign   │ │ FK: assign  │ │ FK: assign   │
                    │              │    period    │ │    date     │ │    name      │
                    │              │    day       │ │    status   │ │    status    │
                    │              └──────────────┘ └──────┬──────┘ └──────────────┘
                    │                                      │
                    │                                      │ 1:N
                    │                              ┌───────▼────────┐
                    │                              │   Attendance   │
                    │                              ├────────────────┤
                    │                              │ PK: id         │
                    │                              │ FK: course_id  │
                    │                              │ FK: student_id │
                    │                              │ FK: att_class  │
                    │                              │    date        │
                    │                              │    status      │
                    │                              └────────────────┘
                    │
                    │                              ┌────────────────┐
                    └──────────────────────────────►StudentCourse   │
                                                   ├────────────────┤
                                                   │ PK: id         │
                                                   │ FK: student_id │
                                                   │ FK: course_id  │
                                                   │ UNIQUE(student,│
                                                   │        course) │
                                                   └───────┬────────┘
                                                           │
                                                           │ 1:N
                                                   ┌───────▼────────┐
                                                   │     Marks      │
                                                   ├────────────────┤
                                                   │ PK: id         │
                                                   │ FK: stud_course│
                                                   │    name        │
                                                   │    marks1      │
                                                   │ UNIQUE(stud_   │
                                                   │  course, name) │
                                                   └────────────────┘

                    ┌──────────────────┐           ┌────────────────┐
                    │AttendanceRange   │           │AttendanceTotal │
                    ├──────────────────┤           ├────────────────┤
                    │ PK: id           │           │ PK: id         │
                    │    start_date    │           │ FK: course_id  │
                    │    end_date      │           │ FK: student_id │
                    └──────────────────┘           │ UNIQUE(student,│
                    (System Config)                │        course) │
                                                   └────────────────┘
                                                   (Computed View)
```

## Detailed Table Schemas

### 1. User (Authentication)
```sql
Table: auth_user (Django's AbstractUser)
├── id (PK, AutoField)
├── username (CharField, Unique)
├── password (CharField)
├── email (EmailField)
├── first_name (CharField)
├── last_name (CharField)
├── is_staff (Boolean)
├── is_active (Boolean)
├── is_superuser (Boolean)
├── date_joined (DateTime)
└── last_login (DateTime)

Properties:
- is_student: Returns True if user has Student profile
- is_teacher: Returns True if user has Teacher profile
```

### 2. Dept (Department)
```sql
Table: info_dept
├── id (PK, CharField, max_length=100)
└── name (CharField, max_length=200)

Relationships:
- Has many Courses
- Has many Classes
- Has many Teachers
```

### 3. Course
```sql
Table: info_course
├── id (PK, CharField, max_length=50)
├── dept_id (FK → Dept)
├── name (CharField, max_length=50)
└── shortname (CharField, max_length=50)

Relationships:
- Belongs to one Department
- Has many Assigns
- Has many StudentCourses
```

### 4. Class
```sql
Table: info_class
├── id (PK, CharField, max_length=100)
├── dept_id (FK → Dept)
├── section (CharField, max_length=100)
└── sem (Integer)

Relationships:
- Belongs to one Department
- Has many Students
- Has many Assigns

Example: "CSE : 5 A" (Computer Science, Semester 5, Section A)
```

### 5. Student
```sql
Table: info_student
├── USN (PK, CharField, max_length=100)
├── user_id (FK → User, OneToOne, Nullable)
├── class_id_id (FK → Class)
├── name (CharField, max_length=200)
├── sex (CharField, choices=['Male', 'Female'])
└── DOB (DateField)

Relationships:
- Has one User account (1:1)
- Belongs to one Class
- Has many Attendance records
- Has many StudentCourse records
```

### 6. Teacher
```sql
Table: info_teacher
├── id (PK, CharField, max_length=100)
├── user_id (FK → User, OneToOne, Nullable)
├── dept_id (FK → Dept)
├── name (CharField, max_length=100)
├── sex (CharField, choices=['Male', 'Female'])
└── DOB (DateField)

Relationships:
- Has one User account (1:1)
- Belongs to one Department
- Has many Assigns
```

### 7. Assign (Course Assignment)
```sql
Table: info_assign
├── id (PK, AutoField)
├── class_id_id (FK → Class)
├── course_id (FK → Course)
└── teacher_id (FK → Teacher)

Constraints:
- UNIQUE(course_id, class_id_id, teacher_id)

Relationships:
- Links Teacher to Course and Class
- Has many AssignTime records
- Has many AttendanceClass records
- Has many MarksClass records

Purpose: Represents "Teacher X teaches Course Y to Class Z"
```

### 8. AssignTime (Timetable)
```sql
Table: info_assigntime
├── id (PK, AutoField)
├── assign_id (FK → Assign)
├── period (CharField, choices=time_slots)
└── day (CharField, choices=DAYS_OF_WEEK)

Time Slots:
- 7:30 - 8:30
- 8:30 - 9:30
- 9:30 - 10:30
- 11:00 - 11:50
- 11:50 - 12:40
- 12:40 - 1:30
- 2:30 - 3:30
- 3:30 - 4:30
- 4:30 - 5:30

Days: Monday to Saturday

Trigger: On create → generates AttendanceClass records
```

### 9. AttendanceClass
```sql
Table: info_attendanceclass
├── id (PK, AutoField)
├── assign_id (FK → Assign)
├── date (DateField)
└── status (Integer, default=0)

Status Values:
- 0: Not conducted
- 1: Conducted

Relationships:
- Belongs to one Assign
- Has many Attendance records

Purpose: Represents a specific class session on a date
```

### 10. Attendance
```sql
Table: info_attendance
├── id (PK, AutoField)
├── course_id (FK → Course)
├── student_id (FK → Student)
├── attendanceclass_id (FK → AttendanceClass)
├── date (DateField)
└── status (Boolean, default=True)

Status:
- True: Present
- False: Absent

Purpose: Individual student attendance for a class session
```

### 11. AttendanceTotal (Computed)
```sql
Table: info_attendancetotal
├── id (PK, AutoField)
├── course_id (FK → Course)
└── student_id (FK → Student)

Constraints:
- UNIQUE(student_id, course_id)

Computed Properties:
- att_class: Count of classes attended
- total_class: Total classes held
- attendance: Percentage (att_class/total_class * 100)
- classes_to_attend: Classes needed for 75% attendance

Purpose: Summary view of student attendance per course
```

### 12. StudentCourse
```sql
Table: info_studentcourse
├── id (PK, AutoField)
├── student_id (FK → Student)
└── course_id (FK → Course)

Constraints:
- UNIQUE(student_id, course_id)

Relationships:
- Links Student to Course
- Has many Marks records

Methods:
- get_cie(): Calculate CIE (Continuous Internal Evaluation)
- get_attendance(): Get attendance percentage

Purpose: Enrollment record
```

### 13. Marks
```sql
Table: info_marks
├── id (PK, AutoField)
├── studentcourse_id (FK → StudentCourse)
├── name (CharField, choices=test_name)
└── marks1 (Integer, validators=[0-100])

Constraints:
- UNIQUE(studentcourse_id, name)

Test Types:
- Internal test 1 (20 marks)
- Internal test 2 (20 marks)
- Internal test 3 (20 marks)
- Event 1 (20 marks)
- Event 2 (20 marks)
- Semester End Exam (100 marks)

Properties:
- total_marks: Returns 100 for SEE, 20 for others
```

### 14. MarksClass
```sql
Table: info_marksclass
├── id (PK, AutoField)
├── assign_id (FK → Assign)
├── name (CharField, choices=test_name)
└── status (Boolean, default=False)

Constraints:
- UNIQUE(assign_id, name)

Status:
- False: Not conducted
- True: Conducted

Purpose: Track which tests are conducted for each assignment
```

### 15. AttendanceRange (Configuration)
```sql
Table: info_attendancerange
├── id (PK, AutoField)
├── start_date (DateField)
└── end_date (DateField)

Purpose: Define academic period for attendance tracking
Used by: create_attendance trigger to generate class dates
```

## Database Triggers (Django Signals)

### 1. create_attendance
```python
Trigger: post_save on AssignTime
Action: Creates AttendanceClass records for all matching dates
Logic:
- Get start_date and end_date from AttendanceRange
- For each date in range:
  - If date.weekday matches AssignTime.day:
    - Create AttendanceClass(date, assign)
```

### 2. create_marks (Student)
```python
Trigger: post_save on Student
Action: Creates StudentCourse and Marks for all assigned courses
Logic:
- Get all Assign records for student's class
- For each assignment:
  - Create StudentCourse(student, course)
  - Create 6 Marks records (IT1, IT2, IT3, E1, E2, SEE)
```

### 3. create_marks (Assign)
```python
Trigger: post_save on Assign
Action: Creates StudentCourse and Marks for all students in class
Logic:
- Get all Students in the assigned class
- For each student:
  - Create StudentCourse(student, course)
  - Create 6 Marks records
```

### 4. create_marks_class
```python
Trigger: post_save on Assign
Action: Creates MarksClass records for all test types
Logic:
- For each test type (IT1, IT2, IT3, E1, E2, SEE):
  - Create MarksClass(assign, test_name)
```

### 5. delete_marks
```python
Trigger: post_delete on Assign
Action: Deletes StudentCourse records for affected students
Logic:
- Get all students in the class
- Delete StudentCourse(course, student__in=students)
- Cascade deletes Marks records
```

## Key Relationships Summary

### One-to-One (1:1)
- User ↔ Student
- User ↔ Teacher

### One-to-Many (1:N)
- Dept → Course
- Dept → Class
- Dept → Teacher
- Class → Student
- Assign → AssignTime
- Assign → AttendanceClass
- Assign → MarksClass
- AttendanceClass → Attendance
- StudentCourse → Marks

### Many-to-Many (M:N)
- Student ↔ Course (through StudentCourse)
- Teacher ↔ Course ↔ Class (through Assign)

### Unique Constraints
- (course, class, teacher) in Assign
- (student, course) in StudentCourse
- (student, course) in AttendanceTotal
- (studentcourse, name) in Marks
- (assign, name) in MarksClass

## Data Flow Examples

### Attendance Marking Flow:
1. Teacher selects Assign (Course + Class)
2. System shows AttendanceClass for today
3. Teacher marks Attendance for each Student
4. AttendanceTotal automatically updates

### Marks Entry Flow:
1. Teacher selects Assign
2. Teacher selects MarksClass (test type)
3. System shows StudentCourse list
4. Teacher enters Marks for each student
5. CIE calculation updates automatically

### Student Enrollment Flow:
1. Admin creates Student with Class
2. Trigger creates StudentCourse for all Assigns in that Class
3. Trigger creates 6 Marks records per StudentCourse
4. Student can now view courses and marks

## Indexes & Performance

### Recommended Indexes:
- Student.class_id (FK index)
- Teacher.dept_id (FK index)
- Assign(class_id, course_id, teacher_id) (Unique index)
- Attendance(student_id, course_id) (Composite index)
- Marks(studentcourse_id, name) (Unique index)

### Query Optimization:
- Use select_related() for FK lookups
- Use prefetch_related() for reverse FK lookups
- Cache AttendanceTotal calculations
- Index on date fields for range queries

## Data Integrity Rules

1. **Referential Integrity:** All FKs have ON DELETE CASCADE
2. **Unique Constraints:** Prevent duplicate enrollments/assignments
3. **Validators:** Marks range 0-100
4. **Choices:** Restricted values for sex, day, period, test_name
5. **Triggers:** Automatic data creation maintains consistency

## Database Size Estimates

For a college with:
- 10 Departments
- 100 Courses
- 50 Classes
- 2000 Students
- 200 Teachers
- 500 Assignments
- 180 days/semester

Estimated Records:
- Students: 2,000
- StudentCourse: 10,000 (5 courses/student)
- Marks: 60,000 (6 tests × 10,000 enrollments)
- AttendanceClass: 90,000 (500 assigns × 180 days)
- Attendance: 1,800,000 (2000 students × 5 courses × 180 days)

Total DB Size: ~500 MB (SQLite), ~300 MB (PostgreSQL)
