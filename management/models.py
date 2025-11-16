from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=50, unique=True)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='teachers/', null=True, blank=True)
    
    class Meta:
        ordering = ['user__first_name']
    
    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name}"


class Student(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=50, unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    parent_name = models.CharField(max_length=100)
    parent_email = models.EmailField()
    parent_phone = models.CharField(max_length=15)
    profile_image = models.ImageField(upload_to='students/', null=True, blank=True)
    enrollment_date = models.DateField(auto_now_add=True)
    
    class Meta:
        ordering = ['roll_number']
    
    def __str__(self):
        return f"{self.roll_number} - {self.user.first_name} {self.user.last_name}"


class Course(models.Model):
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    credits = models.IntegerField(default=3)
    max_students = models.IntegerField(default=50)
    students = models.ManyToManyField(Student, related_name='courses')
    created_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['code']
    
    def __str__(self):
        return f"{self.code} - {self.name}"


class Exam(models.Model):
    EXAM_TYPE_CHOICES = [
        ('UNIT1', 'Unit Test 1'),
        ('UNIT2', 'Unit Test 2'),
        ('MID', 'Mid Term'),
        ('FINAL', 'Final Exam'),
        ('PROJECT', 'Project'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams')
    exam_type = models.CharField(max_length=10, choices=EXAM_TYPE_CHOICES)
    exam_date = models.DateField()
    exam_time = models.TimeField()
    max_marks = models.IntegerField(default=100)
    room_number = models.CharField(max_length=10, blank=True)
    duration_minutes = models.IntegerField(default=60)
    
    class Meta:
        ordering = ['exam_date']
        unique_together = ['course', 'exam_type']
    
    def __str__(self):
        return f"{self.course.code} - {self.get_exam_type_display()}"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    attendance_date = models.DateField()
    is_present = models.BooleanField(default=True)
    remarks = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-attendance_date']
        unique_together = ['student', 'course', 'attendance_date']
    
    def __str__(self):
        status = "Present" if self.is_present else "Absent"
        return f"{self.student.roll_number} - {self.course.code} ({self.attendance_date}) - {status}"


class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='marks')
    marks_obtained = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    remarks = models.TextField(blank=True)
    entered_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-entered_date']
        unique_together = ['student', 'exam']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.exam.course.code} ({self.exam.get_exam_type_display()}) - {self.marks_obtained}"
    
    def get_percentage(self):
        return (self.marks_obtained / self.exam.max_marks) * 100
    
    def get_grade(self):
        percentage = self.get_percentage()
        if percentage >= 90:
            return 'A+'
        elif percentage >= 80:
            return 'A'
        elif percentage >= 70:
            return 'B'
        elif percentage >= 60:
            return 'C'
        elif percentage >= 50:
            return 'D'
        else:
            return 'F'


class Performance(models.Model):
    """Summary of student performance across courses"""
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='performance')
    total_courses = models.IntegerField(default=0)
    average_marks = models.FloatField(default=0)
    overall_grade = models.CharField(max_length=2, blank=True)
    attendance_percentage = models.FloatField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Performance - {self.student.roll_number}"
    
    def calculate_metrics(self):
        """Calculate performance metrics"""
        all_marks = self.student.marks.all()
        if all_marks.exists():
            self.average_marks = sum([m.marks_obtained for m in all_marks]) / len(all_marks)
            
            if self.average_marks >= 90:
                self.overall_grade = 'A+'
            elif self.average_marks >= 80:
                self.overall_grade = 'A'
            elif self.average_marks >= 70:
                self.overall_grade = 'B'
            elif self.average_marks >= 60:
                self.overall_grade = 'C'
            elif self.average_marks >= 50:
                self.overall_grade = 'D'
            else:
                self.overall_grade = 'F'
        
        # Calculate attendance percentage
        all_attendance = self.student.attendance_records.all()
        if all_attendance.exists():
            present_days = all_attendance.filter(is_present=True).count()
            self.attendance_percentage = (present_days / len(all_attendance)) * 100
        
        self.save()
