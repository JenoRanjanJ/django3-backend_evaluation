from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Students
    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/create/', views.StudentCreateView.as_view(), name='student-create'),
    path('students/<int:pk>/update/', views.StudentUpdateView.as_view(), name='student-update'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student-delete'),
    
    # Teachers
    path('teachers/', views.TeacherListView.as_view(), name='teacher-list'),
    path('teachers/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher-detail'),
    path('teachers/create/', views.TeacherCreateView.as_view(), name='teacher-create'),
    
    # Courses
    path('courses/', views.CourseListView.as_view(), name='course-list'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
    path('courses/create/', views.CourseCreateView.as_view(), name='course-create'),
    
    # Exams
    path('exams/', views.ExamListView.as_view(), name='exam-list'),
    path('exams/create/', views.ExamCreateView.as_view(), name='exam-create'),
    
    # Attendance
    path('attendance/', views.AttendanceListView.as_view(), name='attendance-list'),
    path('attendance/bulk/', views.AttendanceBulkCreateView.as_view(), name='attendance-bulk'),
    
    # Marks
    path('marks/', views.MarksListView.as_view(), name='marks-list'),
    path('marks/bulk/', views.MarksBulkCreateView.as_view(), name='marks-bulk'),
    
    # Parent Performance
    path('parent/performance/', views.parent_view_performance, name='parent-performance'),
]
