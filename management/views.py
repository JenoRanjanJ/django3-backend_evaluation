from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from django.db.models import Q, Avg, Count
from django.contrib import messages
from datetime import date, timedelta
from .models import Student, Teacher, Course, Exam, Attendance, Marks, Performance
from .forms import (StudentForm, TeacherForm, CourseForm, ExamForm, 
                    AttendanceForm, MarksForm, AttendanceBulkForm, MarksBulkForm)


# Authentication Views
class LoginView(View):
    def get(self, request):
        return render(request, 'accounts/login.html')
    
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, 'accounts/login.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# Dashboard Views
@login_required
def dashboard(request):
    user = request.user
    context = {}
    
    if user.groups.filter(name='Admin').exists() or user.is_staff:
        # Admin Dashboard
        context = {
            'total_students': Student.objects.count(),
            'total_teachers': Teacher.objects.count(),
            'total_courses': Course.objects.count(),
            'total_exams': Exam.objects.count(),
            'recent_exams': Exam.objects.order_by('-exam_date')[:5],
        }
        return render(request, 'management/admin_dashboard.html', context)
    
    elif user.groups.filter(name='Teacher').exists():
        # Teacher Dashboard
        try:
            teacher = Teacher.objects.get(user=user)
            courses = Course.objects.filter(teacher=teacher)
            context = {
                'teacher': teacher,
                'courses': courses,
                'total_students_taught': sum([c.students.count() for c in courses]),
                'upcoming_exams': Exam.objects.filter(course__in=courses).filter(exam_date__gte=date.today()).order_by('exam_date')[:5],
            }
        except Teacher.DoesNotExist:
            pass
        return render(request, 'management/teacher_dashboard.html', context)
    
    elif user.groups.filter(name='Student').exists():
        # Student Dashboard
        try:
            student = Student.objects.get(user=user)
            courses = student.courses.all()
            context = {
                'student': student,
                'courses': courses,
                'upcoming_exams': Exam.objects.filter(course__in=courses).filter(exam_date__gte=date.today()).order_by('exam_date')[:5],
            }
            if hasattr(student, 'performance'):
                context['performance'] = student.performance
        except Student.DoesNotExist:
            pass
        return render(request, 'management/student_dashboard.html', context)
    
    elif user.groups.filter(name='Parent').exists():
        # Parent Dashboard
        try:
            student = Student.objects.get(parent_email=user.email)
            context = {
                'student': student,
                'courses': student.courses.all(),
            }
            if hasattr(student, 'performance'):
                context['performance'] = student.performance
        except Student.DoesNotExist:
            context['error'] = 'Student profile not found'
        return render(request, 'management/parent_dashboard.html', context)
    
    return render(request, 'management/dashboard.html', context)


# Student Management Views
@method_decorator(login_required, name='dispatch')
class StudentListView(ListView):
    model = Student
    template_name = 'management/student_list.html'
    context_object_name = 'students'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = Student.objects.all()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(roll_number__icontains=search_query) |
                Q(user__first_name__icontains=search_query) |
                Q(user__last_name__icontains=search_query)
            )
        return queryset


@method_decorator(login_required, name='dispatch')
class StudentDetailView(DetailView):
    model = Student
    template_name = 'management/student_detail.html'
    context_object_name = 'student'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = self.get_object()
        context['courses'] = student.courses.all()
        context['marks'] = student.marks.all()
        context['attendance_records'] = student.attendance_records.all()
        if hasattr(student, 'performance'):
            context['performance'] = student.performance
        return context


@method_decorator(login_required, name='dispatch')
class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'management/student_form.html'
    success_url = reverse_lazy('student-list')
    
    def form_valid(self, form):
        # Create user first
        user = User.objects.create_user(
            username=form.cleaned_data['roll_number'],
            email=form.cleaned_data['email'],
            first_name=form.cleaned_data['first_name'],
            last_name=form.cleaned_data['last_name'],
            password=form.cleaned_data['password'] or 'defaultpass123'
        )
        user.groups.add(Group.objects.get_or_create(name='Student')[0])
        form.instance.user = user
        return super().form_valid(form)


@method_decorator(login_required, name='dispatch')
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'management/student_form.html'
    success_url = reverse_lazy('student-list')


@method_decorator(login_required, name='dispatch')
class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'management/student_confirm_delete.html'
    success_url = reverse_lazy('student-list')


# Teacher Management Views
@method_decorator(login_required, name='dispatch')
class TeacherListView(ListView):
    model = Teacher
    template_name = 'management/teacher_list.html'
    context_object_name = 'teachers'
    paginate_by = 20


@method_decorator(login_required, name='dispatch')
class TeacherDetailView(DetailView):
    model = Teacher
    template_name = 'management/teacher_detail.html'
    context_object_name = 'teacher'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        teacher = self.get_object()
        context['courses'] = teacher.course_set.all()
        return context


@method_decorator(login_required, name='dispatch')
class TeacherCreateView(CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'management/teacher_form.html'
    success_url = reverse_lazy('teacher-list')
    
    def form_valid(self, form):
        user = User.objects.create_user(
            username=form.cleaned_data['employee_id'],
            email=form.cleaned_data['email'],
            first_name=form.cleaned_data['first_name'],
            last_name=form.cleaned_data['last_name'],
            password=form.cleaned_data['password'] or 'defaultpass123'
        )
        user.groups.add(Group.objects.get_or_create(name='Teacher')[0])
        form.instance.user = user
        return super().form_valid(form)


# Course Management Views
@method_decorator(login_required, name='dispatch')
class CourseListView(ListView):
    model = Course
    template_name = 'management/course_list.html'
    context_object_name = 'courses'
    paginate_by = 20


@method_decorator(login_required, name='dispatch')
class CourseDetailView(DetailView):
    model = Course
    template_name = 'management/course_detail.html'
    context_object_name = 'course'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        course = self.get_object()
        context['students'] = course.students.all()
        context['exams'] = course.exams.all()
        return context


@method_decorator(login_required, name='dispatch')
class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'management/course_form.html'
    success_url = reverse_lazy('course-list')


# Exam Management Views
@method_decorator(login_required, name='dispatch')
class ExamListView(ListView):
    model = Exam
    template_name = 'management/exam_list.html'
    context_object_name = 'exams'
    paginate_by = 20


@method_decorator(login_required, name='dispatch')
class ExamCreateView(CreateView):
    model = Exam
    form_class = ExamForm
    template_name = 'management/exam_form.html'
    success_url = reverse_lazy('exam-list')


# Attendance Views
@method_decorator(login_required, name='dispatch')
class AttendanceListView(ListView):
    model = Attendance
    template_name = 'management/attendance_list.html'
    context_object_name = 'attendance_records'
    paginate_by = 50


@method_decorator(login_required, name='dispatch')
class AttendanceBulkCreateView(View):
    def get(self, request):
        form = AttendanceBulkForm()
        return render(request, 'management/attendance_bulk_form.html', {'form': form})
    
    def post(self, request):
        form = AttendanceBulkForm(request.POST)
        if form.is_valid():
            course = form.cleaned_data['course']
            attendance_date = form.cleaned_data['attendance_date']
            
            students = course.students.all()
            attendance_list = []
            
            for student in students:
                is_present = request.POST.get(f'student_{student.id}') == 'on'
                attendance, created = Attendance.objects.get_or_create(
                    student=student,
                    course=course,
                    attendance_date=attendance_date,
                    defaults={'is_present': is_present}
                )
                if not created:
                    attendance.is_present = is_present
                    attendance.save()
            
            messages.success(request, 'Attendance marked successfully')
            return redirect('attendance-list')
        
        return render(request, 'management/attendance_bulk_form.html', {'form': form})


# Marks Views
@method_decorator(login_required, name='dispatch')
class MarksListView(ListView):
    model = Marks
    template_name = 'management/marks_list.html'
    context_object_name = 'marks'
    paginate_by = 50


@method_decorator(login_required, name='dispatch')
class MarksBulkCreateView(View):
    def get(self, request):
        form = MarksBulkForm()
        context = {'form': form, 'marks_form': MarksForm()}
        return render(request, 'management/marks_bulk_form.html', context)
    
    def post(self, request):
        form = MarksBulkForm(request.POST)
        if form.is_valid():
            exam = form.cleaned_data['exam']
            students = exam.course.students.all()
            
            for student in students:
                marks_str = request.POST.get(f'marks_{student.id}')
                if marks_str:
                    try:
                        marks_obtained = float(marks_str)
                        if 0 <= marks_obtained <= exam.max_marks:
                            Marks.objects.update_or_create(
                                student=student,
                                exam=exam,
                                defaults={'marks_obtained': marks_obtained}
                            )
                    except ValueError:
                        pass
            
            # Update performance
            for student in students:
                performance, _ = Performance.objects.get_or_create(student=student)
                performance.calculate_metrics()
            
            messages.success(request, 'Marks entered successfully')
            return redirect('marks-list')
        
        return render(request, 'management/marks_bulk_form.html', {'form': form})


# Parent View
@login_required
def parent_view_performance(request):
    """Parent login to view student performance"""
    try:
        student = Student.objects.get(parent_email=request.user.email)
        performance = Performance.objects.get(student=student)
        marks = student.marks.all()
        attendance = student.attendance_records.all()
        
        # Calculate course-wise performance
        course_performance = []
        for course in student.courses.all():
            course_marks = marks.filter(exam__course=course)
            course_attendance = attendance.filter(course=course)
            
            avg_marks = course_marks.aggregate(Avg('marks_obtained'))['marks_obtained__avg'] or 0
            attendance_count = course_attendance.filter(is_present=True).count()
            total_attendance = course_attendance.count()
            attendance_pct = (attendance_count / total_attendance * 100) if total_attendance > 0 else 0
            
            course_performance.append({
                'course': course,
                'avg_marks': avg_marks,
                'attendance_percentage': attendance_pct,
            })
        
        context = {
            'student': student,
            'performance': performance,
            'marks': marks,
            'attendance': attendance,
            'course_performance': course_performance,
        }
        return render(request, 'management/parent_performance.html', context)
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found')
        return redirect('dashboard')
