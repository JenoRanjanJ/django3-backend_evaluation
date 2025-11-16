from django.contrib import admin
from .models import Student, Teacher, Course, Exam, Attendance, Marks, Performance

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'user', 'gender', 'enrollment_date')
    search_fields = ('roll_number', 'user__first_name', 'user__last_name')
    list_filter = ('gender', 'enrollment_date')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'user', 'specialization')
    search_fields = ('employee_id', 'user__first_name', 'specialization')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'teacher', 'credits')
    search_fields = ('code', 'name')
    filter_horizontal = ('students',)

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('course', 'exam_type', 'exam_date', 'max_marks')
    search_fields = ('course__code', 'course__name')
    list_filter = ('exam_type', 'exam_date')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'attendance_date', 'is_present')
    search_fields = ('student__roll_number', 'course__code')
    list_filter = ('is_present', 'attendance_date')

@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam', 'marks_obtained', 'entered_date')
    search_fields = ('student__roll_number', 'exam__course__code')
    list_filter = ('entered_date',)
    readonly_fields = ('entered_date',)

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'average_marks', 'overall_grade', 'attendance_percentage')
    search_fields = ('student__roll_number', 'student__user__first_name')
    readonly_fields = ('last_updated',)
