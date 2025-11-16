# 🎓 School/College Management System

A comprehensive Django-based School Management System with beautiful linear gradient UI. Manage students, teachers, courses, exams, attendance, and marks with parent login capabilities.

## ✨ Features

### 👨‍💼 Admin Dashboard
- Manage students, teachers, courses, exams
- View system statistics and recent activities
- Quick actions for adding new records
- Complete CRUD operations for all entities

### 👨‍🏫 Teacher Dashboard
- View assigned courses and students
- Mark attendance for students
- Enter and manage exam marks
- Track upcoming exams
- View class statistics

### 👨‍🎓 Student Dashboard
- View enrolled courses
- Check marks and grades
- View attendance records
- Access performance report
- Track upcoming exams

### 👨‍👩‍👧 Parent Portal
- Login with student's parent credentials
- View child's performance report
- Monitor marks and attendance
- Course-wise analysis
- Detailed exam marks

### 📊 Key Features
- **Attendance Management**: Bulk attendance marking with date selection
- **Marks Entry**: Bulk marks entry for exams with automatic grade calculation
- **Performance Tracking**: Automatic calculation of average marks, grades, and attendance percentage
- **Search & Filter**: Search students by roll number or name
- **Beautiful UI**: Linear gradient design with Bootstrap 5
- **User Roles**: Admin, Teacher, Student, Parent with different access levels
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## 🛠️ Tech Stack

- **Backend**: Django 5.2.8
- **Database**: SQLite (included, can be switched to PostgreSQL)
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Python Version**: 3.13+
- **Authentication**: Django built-in auth system

## 📦 Installation

### Prerequisites
- Python 3.9+
- Virtual Environment (recommended)

### Step 1: Clone/Setup Project
```bash
cd "path/to/Django_backend_evaluation3.1"
```

### Step 2: Activate Virtual Environment
```bash
# Windows
.\.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py migrate
```

### Step 5: Create Sample Data
```bash
python manage.py create_sample_data
```

### Step 6: Start Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## 🔐 Default Credentials

After running `create_sample_data`, use these credentials:

### Admin User
- **Username**: `admin`
- **Password**: `admin123`
- **Role**: Full system access

### Teacher User
- **Username**: `EMP001`
- **Password**: `defaultpass123`
- **Role**: Mark attendance, enter marks, view courses

### Student Users
- **Username**: `STU001` / `STU002` / `STU003` / `STU004` / `STU005`
- **Password**: `defaultpass123`
- **Role**: View marks, attendance, performance

### Parent Users
- Can log in using parent email (created with sample data)

## 📁 Project Structure

```
Django_backend_evaluation3.1/
├── school_management/          # Project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL routing
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
│
├── management/                 # Main app for school management
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── forms.py               # Django forms
│   ├── admin.py               # Admin configuration
│   ├── urls.py                # App URL routing
│   ├── migrations/            # Database migrations
│   └── management/commands/
│       └── create_sample_data.py  # Sample data creation
│
├── accounts/                   # Authentication app
│   ├── urls.py                # Auth URLs
│   └── views.py               # Auth views
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template with gradient design
│   ├── accounts/
│   │   └── login.html         # Login page
│   └── management/
│       ├── admin_dashboard.html
│       ├── teacher_dashboard.html
│       ├── student_dashboard.html
│       ├── parent_dashboard.html
│       ├── student_list.html
│       ├── student_detail.html
│       ├── student_form.html
│       ├── teacher_list.html
│       ├── course_list.html
│       ├── exam_list.html
│       ├── attendance_list.html
│       ├── marks_list.html
│       └── parent_performance.html
│
├── static/                    # Static files (CSS, JS, images)
├── media/                     # User uploaded files
├── manage.py                  # Django management script
├── db.sqlite3                 # Database file
└── requirements.txt           # Python dependencies
```

## 📚 Database Models

### Student Model
- Roll Number (Unique)
- User (OneToOne)
- Gender, Date of Birth
- Contact information
- Parent information
- Profile image
- Courses (ManyToMany)

### Teacher Model
- Employee ID (Unique)
- User (OneToOne)
- Specialization
- Contact information
- Profile image
- Courses taught

### Course Model
- Course Code (Unique)
- Name, Description
- Teacher (ForeignKey)
- Credits
- Maximum students
- Enrolled students (ManyToMany)

### Exam Model
- Course (ForeignKey)
- Exam Type (Unit Test, Mid Term, Final, etc.)
- Date & Time
- Max Marks
- Room Number
- Duration

### Attendance Model
- Student (ForeignKey)
- Course (ForeignKey)
- Attendance Date
- Present/Absent status
- Remarks

### Marks Model
- Student (ForeignKey)
- Exam (ForeignKey)
- Marks Obtained
- Automatic grade calculation (A+, A, B, C, D, F)
- Remarks

### Performance Model
- Student (OneToOne)
- Average Marks
- Overall Grade
- Attendance Percentage
- Auto-calculated metrics

## 🎨 Design Features

### Linear Gradient Color Scheme
- **Primary Gradient**: Purple to Deep Purple (#667eea → #764ba2)
- **Secondary Gradient**: Pink to Red (#f093fb → #f5576c)
- **Success Gradient**: Light Blue to Cyan (#4facfe → #00f2fe)
- **Warning Gradient**: Pink to Yellow (#fa709a → #fee140)
- **Info Gradient**: Cyan to Deep Purple (#30cfd0 → #330867)

### UI Components
- Gradient cards with hover effects
- Smooth transitions and animations
- Badge styles with gradients
- Progress bars for marks and attendance
- Responsive table layouts
- Mobile-friendly navigation

## 🔧 Management Commands

### Create Sample Data
```bash
python manage.py create_sample_data
```
Creates:
- 4 teachers
- 5 students
- 4 courses
- 16 exams (4 per course)
- 80 exam marks
- 600 attendance records

### Create Migrations
```bash
python manage.py makemigrations
```

### Apply Migrations
```bash
python manage.py migrate
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Collect Static Files
```bash
python manage.py collectstatic
```

## 🚀 Usage Examples

### Admin Tasks
1. Navigate to http://127.0.0.1:8000/
2. Login with admin credentials
3. Go to Students, Teachers, Courses, Exams sections
4. Add, edit, or delete records as needed

### Teacher Tasks
1. Login with teacher account (EMP001)
2. View dashboard with assigned courses
3. Mark attendance using "Mark Attendance" button
4. Enter marks using "Enter Marks" button

### Student Tasks
1. Login with student account (STU001)
2. View enrolled courses
3. Check marks in performance report
4. View attendance records

### Parent Tasks
1. Login with parent email
2. View complete performance report
3. Check marks, attendance, and grades
4. Monitor child's academic progress

## 🔒 Security Features

- CSRF protection on all forms
- Password hashing with Django security
- User authentication required for all protected views
- Role-based access control (Admin, Teacher, Student, Parent)
- SQL injection prevention with ORM
- XSS protection with template escaping

## 📱 Responsive Features

- Mobile-first design approach
- Bootstrap 5 responsive grid system
- Touch-friendly buttons and navigation
- Optimized for all screen sizes
- Collapsible navigation menu on mobile

## 🐛 Troubleshooting

### Database Issues
```bash
# Reset database (WARNING: Deletes all data)
rm db.sqlite3
python manage.py migrate
python manage.py create_sample_data
```

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### Port Already in Use
```bash
python manage.py runserver 8080  # Use different port
```

### Permission Errors
```bash
# Reactivate virtual environment
.\.venv\Scripts\activate
```

## 📈 Future Enhancements

- [ ] Email notifications for grades
- [ ] PDF report generation
- [ ] SMS alerts for low attendance
- [ ] Online exam system
- [ ] Mobile app
- [ ] Payment integration for fees
- [ ] Hostel management
- [ ] Library management
- [ ] Event scheduling
- [ ] Messaging system

## 🤝 Contributing

To extend this system:

1. Create new models in `management/models.py`
2. Create forms in `management/forms.py`
3. Create views in `management/views.py`
4. Add URL patterns in `management/urls.py`
5. Create templates in `templates/management/`
6. Update admin in `management/admin.py`

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation at https://docs.djangoproject.com/
3. Check Bootstrap 5 docs at https://getbootstrap.com/docs/5.0/

## 🎯 Key Takeaways

This School Management System demonstrates:
- ✅ Complete Django project structure
- ✅ Multiple user roles and permissions
- ✅ Database relationships (1-to-1, 1-to-many, many-to-many)
- ✅ Form handling and validation
- ✅ Template inheritance and reusability
- ✅ Modern UI/UX with gradients
- ✅ CRUD operations
- ✅ Django admin customization
- ✅ Management commands
- ✅ Search and filtering functionality

---

**Made with ❤️ for Education**

Happy learning! 🎓
