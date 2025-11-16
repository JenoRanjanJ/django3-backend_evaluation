from django import forms
from django.contrib.auth.models import User
from .models import Student, Teacher, Course, Exam, Attendance, Marks
from datetime import date

class StudentForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=False)
    
    class Meta:
        model = Student
        fields = ['roll_number', 'gender', 'date_of_birth', 'phone', 'address', 
                  'parent_name', 'parent_email', 'parent_phone', 'profile_image']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        self.fields['date_of_birth'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})


class TeacherForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=False)
    
    class Meta:
        model = Teacher
        fields = ['employee_id', 'specialization', 'phone', 'bio', 'profile_image']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code', 'name', 'description', 'teacher', 'credits', 'max_students']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})


class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam
        fields = ['course', 'exam_type', 'exam_date', 'exam_time', 'max_marks', 'room_number', 'duration_minutes']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        self.fields['exam_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        self.fields['exam_time'].widget = forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'})


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'course', 'attendance_date', 'is_present', 'remarks']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        self.fields['attendance_date'].widget = forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})


class MarksForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['student', 'exam', 'marks_obtained', 'remarks']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
    
    def clean_marks_obtained(self):
        marks = self.cleaned_data.get('marks_obtained')
        exam = self.cleaned_data.get('exam')
        if marks and exam and marks > exam.max_marks:
            raise forms.ValidationError(f"Marks cannot exceed {exam.max_marks}")
        return marks


class AttendanceBulkForm(forms.Form):
    """Form for bulk attendance entry"""
    course = forms.ModelChoiceField(queryset=Course.objects.all(), widget=forms.Select(attrs={'class': 'form-control'}))
    attendance_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})


class MarksBulkForm(forms.Form):
    """Form for bulk marks entry"""
    exam = forms.ModelChoiceField(queryset=Exam.objects.all(), widget=forms.Select(attrs={'class': 'form-control'}))
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
