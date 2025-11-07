#!/usr/bin/env python
"""
Add more comprehensive sample data to College-ERP
Includes attendance and marks data
"""

import os
import sys
import django
from datetime import date, timedelta
import random

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CollegeERP.settings')
django.setup()

from info.models import (
    User, Dept, Course, Class, Student, Teacher, 
    Assign, AssignTime, AttendanceRange, AttendanceClass,
    Attendance, StudentCourse, Marks, MarksClass
)

def add_attendance_data():
    """Add sample attendance data"""
    print("Adding Attendance Data...")
    
    # Get all attendance classes from last 30 days
    today = date.today()
    start_date = today - timedelta(days=30)
    
    attendance_classes = AttendanceClass.objects.filter(
        date__gte=start_date,
        date__lte=today
    )
    
    print(f"Found {attendance_classes.count()} attendance classes")
    
    count = 0
    for att_class in attendance_classes[:20]:  # Process first 20
        # Get students for this class
        class_obj = att_class.assign.class_id
        students = Student.objects.filter(class_id=class_obj)
        
        for student in students:
            # 80% attendance rate
            is_present = random.random() < 0.8
            
            Attendance.objects.get_or_create(
                course=att_class.assign.course,
                student=student,
                attendanceclass=att_class,
                date=att_class.date,
                defaults={'status': is_present}
            )
            count += 1
        
        # Mark class as conducted
        att_class.status = 1
        att_class.save()
    
    print(f"✓ Added {count} attendance records")
    return count

def add_marks_data():
    """Add sample marks data"""
    print("Adding Marks Data...")
    
    # Get all student courses
    student_courses = StudentCourse.objects.all()[:50]  # First 50
    
    count = 0
    for sc in student_courses:
        # Add marks for each test
        tests = [
            ('Internal test 1', random.randint(12, 20)),
            ('Internal test 2', random.randint(12, 20)),
            ('Internal test 3', random.randint(12, 20)),
            ('Event 1', random.randint(10, 20)),
            ('Event 2', random.randint(10, 20)),
            ('Semester End Exam', random.randint(50, 95)),
        ]
        
        for test_name, marks_value in tests:
            mark, created = Marks.objects.get_or_create(
                studentcourse=sc,
                name=test_name,
                defaults={'marks1': marks_value}
            )
            if created:
                count += 1
            elif mark.marks1 == 0:  # Update if zero
                mark.marks1 = marks_value
                mark.save()
                count += 1
    
    print(f"✓ Added/Updated {count} marks records")
    return count

def mark_tests_conducted():
    """Mark some tests as conducted"""
    print("Marking tests as conducted...")
    
    marks_classes = MarksClass.objects.all()[:30]  # First 30
    
    count = 0
    for mc in marks_classes:
        if mc.name in ['Internal test 1', 'Internal test 2', 'Event 1']:
            mc.status = True
            mc.save()
            count += 1
    
    print(f"✓ Marked {count} tests as conducted")
    return count

def main():
    print("=" * 60)
    print("Adding More Sample Data to College-ERP")
    print("=" * 60)
    print()
    
    # Check existing data
    print("Current Data:")
    print(f"  Departments: {Dept.objects.count()}")
    print(f"  Courses: {Course.objects.count()}")
    print(f"  Classes: {Class.objects.count()}")
    print(f"  Teachers: {Teacher.objects.count()}")
    print(f"  Students: {Student.objects.count()}")
    print(f"  Assignments: {Assign.objects.count()}")
    print(f"  Student Courses: {StudentCourse.objects.count()}")
    print(f"  Attendance Classes: {AttendanceClass.objects.count()}")
    print()
    
    # Add attendance data
    att_count = add_attendance_data()
    print()
    
    # Add marks data
    marks_count = add_marks_data()
    print()
    
    # Mark tests as conducted
    tests_count = mark_tests_conducted()
    print()
    
    # Final summary
    print("=" * 60)
    print("Sample Data Update Complete!")
    print("=" * 60)
    print()
    print("Added:")
    print(f"  Attendance Records: {att_count}")
    print(f"  Marks Records: {marks_count}")
    print(f"  Tests Conducted: {tests_count}")
    print()
    print("Current Totals:")
    print(f"  Total Attendance: {Attendance.objects.count()}")
    print(f"  Total Marks: {Marks.objects.count()}")
    print(f"  Conducted Classes: {AttendanceClass.objects.filter(status=1).count()}")
    print()
    print("Login and check:")
    print("  Teacher: dr_rajesh_kumar / project123")
    print("  Student: rahul_verma / project123")
    print("  URL: http://127.0.0.1:8000/")
    print()

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
