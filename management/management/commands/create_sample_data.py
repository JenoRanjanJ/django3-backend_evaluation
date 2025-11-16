from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from management.models import Student, Teacher, Course, Exam, Attendance, Marks, Performance
from datetime import date, timedelta
import random

class Command(BaseCommand):
    help = 'Create sample data for testing the school management system'

    def handle(self, *args, **options):
        # Create groups
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        student_group, _ = Group.objects.get_or_create(name='Student')
        teacher_group, _ = Group.objects.get_or_create(name='Teacher')
        parent_group, _ = Group.objects.get_or_create(name='Parent')

        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@school.com', 'admin123')
            admin.first_name = 'Admin'
            admin.last_name = 'System'
            admin.save()
            admin.groups.add(admin_group)
            self.stdout.write(self.style.SUCCESS('✓ Admin user created'))

        # Create sample teachers
        teachers_data = [
            {'name': ('John', 'Smith'), 'emp_id': 'EMP001', 'specialization': 'Mathematics', 'phone': '9876543210'},
            {'name': ('Sarah', 'Johnson'), 'emp_id': 'EMP002', 'specialization': 'Physics', 'phone': '9876543211'},
            {'name': ('Michael', 'Brown'), 'emp_id': 'EMP003', 'specialization': 'Chemistry', 'phone': '9876543212'},
            {'name': ('Emily', 'Davis'), 'emp_id': 'EMP004', 'specialization': 'English', 'phone': '9876543213'},
        ]

        for teacher_data in teachers_data:
            if not User.objects.filter(username=teacher_data['emp_id']).exists():
                user = User.objects.create_user(
                    username=teacher_data['emp_id'],
                    email=f"{teacher_data['emp_id'].lower()}@school.com",
                    first_name=teacher_data['name'][0],
                    last_name=teacher_data['name'][1],
                    password='defaultpass123'
                )
                user.groups.add(teacher_group)
                Teacher.objects.create(
                    user=user,
                    employee_id=teacher_data['emp_id'],
                    specialization=teacher_data['specialization'],
                    phone=teacher_data['phone']
                )
                self.stdout.write(f'✓ Teacher {teacher_data["name"][0]} {teacher_data["name"][1]} created')

        # Create sample students
        students_data = [
            {'name': ('Aarav', 'Patel'), 'roll': 'STU001', 'parent_name': 'Raj Patel', 'parent_email': 'raj@email.com', 'parent_phone': '9999999990'},
            {'name': ('Priya', 'Sharma'), 'roll': 'STU002', 'parent_name': 'Vikram Sharma', 'parent_email': 'vikram@email.com', 'parent_phone': '9999999991'},
            {'name': ('Arjun', 'Verma'), 'roll': 'STU003', 'parent_name': 'Anuj Verma', 'parent_email': 'anuj@email.com', 'parent_phone': '9999999992'},
            {'name': ('Diya', 'Gupta'), 'roll': 'STU004', 'parent_name': 'Rohit Gupta', 'parent_email': 'rohit@email.com', 'parent_phone': '9999999993'},
            {'name': ('Rohan', 'Singh'), 'roll': 'STU005', 'parent_name': 'Anil Singh', 'parent_email': 'anil@email.com', 'parent_phone': '9999999994'},
        ]

        for student_data in students_data:
            if not User.objects.filter(username=student_data['roll']).exists():
                user = User.objects.create_user(
                    username=student_data['roll'],
                    email=f"{student_data['roll'].lower()}@school.com",
                    first_name=student_data['name'][0],
                    last_name=student_data['name'][1],
                    password='defaultpass123'
                )
                user.groups.add(student_group)
                student = Student.objects.create(
                    user=user,
                    roll_number=student_data['roll'],
                    gender='M' if random.choice([True, False]) else 'F',
                    date_of_birth=date(2006, random.randint(1, 12), random.randint(1, 28)),
                    phone='98765' + str(random.randint(10000, 99999)),
                    address=f"{random.randint(100, 999)} School Street, City",
                    parent_name=student_data['parent_name'],
                    parent_email=student_data['parent_email'],
                    parent_phone=student_data['parent_phone']
                )
                Performance.objects.create(student=student)
                self.stdout.write(f'✓ Student {student_data["name"][0]} {student_data["name"][1]} created')

        # Create sample courses
        courses_data = [
            {'code': 'CS101', 'name': 'Introduction to Python', 'teacher_emp': 'EMP001', 'credits': 3},
            {'code': 'CS102', 'name': 'Data Structures', 'teacher_emp': 'EMP002', 'credits': 4},
            {'code': 'CS103', 'name': 'Web Development', 'teacher_emp': 'EMP003', 'credits': 3},
            {'code': 'CS104', 'name': 'Database Management', 'teacher_emp': 'EMP004', 'credits': 3},
        ]

        for course_data in courses_data:
            if not Course.objects.filter(code=course_data['code']).exists():
                teacher = Teacher.objects.get(employee_id=course_data['teacher_emp'])
                course = Course.objects.create(
                    code=course_data['code'],
                    name=course_data['name'],
                    description=f"This is a comprehensive course on {course_data['name']}",
                    teacher=teacher,
                    credits=course_data['credits'],
                    max_students=50
                )
                # Assign all students to all courses
                for student in Student.objects.all():
                    course.students.add(student)
                self.stdout.write(f'✓ Course {course_data["code"]} created')

        # Create sample exams
        exam_types = [('UNIT1', 'Unit Test 1'), ('UNIT2', 'Unit Test 2'), ('MID', 'Mid Term'), ('FINAL', 'Final Exam')]
        base_date = date.today()

        for course in Course.objects.all():
            for i, (exam_code, exam_name) in enumerate(exam_types):
                if not Exam.objects.filter(course=course, exam_type=exam_code).exists():
                    Exam.objects.create(
                        course=course,
                        exam_type=exam_code,
                        exam_date=base_date + timedelta(days=30 + i*15),
                        exam_time='10:00:00',
                        max_marks=100,
                        room_number=f'Room {random.randint(101, 109)}',
                        duration_minutes=90
                    )

        self.stdout.write(f'✓ {Exam.objects.count()} exams created')

        # Create sample marks
        for exam in Exam.objects.all():
            for student in Student.objects.all():
                if not Marks.objects.filter(student=student, exam=exam).exists():
                    marks_obtained = random.uniform(40, 100)
                    Marks.objects.create(
                        student=student,
                        exam=exam,
                        marks_obtained=marks_obtained,
                        remarks="Good" if marks_obtained >= 70 else "Needs improvement"
                    )

        self.stdout.write(f'✓ {Marks.objects.count()} marks entered')

        # Create sample attendance
        for student in Student.objects.all():
            for course in student.courses.all():
                for day_offset in range(30):
                    attendance_date = base_date - timedelta(days=day_offset)
                    if not Attendance.objects.filter(student=student, course=course, attendance_date=attendance_date).exists():
                        Attendance.objects.create(
                            student=student,
                            course=course,
                            attendance_date=attendance_date,
                            is_present=random.choice([True, True, True, False])  # 75% attendance
                        )

        self.stdout.write(f'✓ {Attendance.objects.count()} attendance records created')

        # Calculate performance metrics
        for student in Student.objects.all():
            student.performance.calculate_metrics()

        self.stdout.write(self.style.SUCCESS('\n✅ Sample data created successfully!'))
        self.stdout.write(self.style.WARNING('\nLogin Credentials:'))
        self.stdout.write('━' * 50)
        self.stdout.write('Admin     | Username: admin      | Password: admin123')
        self.stdout.write('Teacher   | Username: EMP001     | Password: defaultpass123')
        self.stdout.write('Student   | Username: STU001     | Password: defaultpass123')
        self.stdout.write('Student   | Username: STU002     | Password: defaultpass123')
        self.stdout.write('━' * 50)
