# 📚 LearnVault — Online Course Enrollment System

A full-featured **Online Course Enrollment System** built with **Django 5.2**. This platform enables instructors to create and manage courses with modular content, while students can browse, enroll, and track their learning progress — all within a premium, dark-themed UI.

---

## ✨ Features

### 🔐 Authentication & Accounts
- Custom user model with **email-based authentication** (no username)
- **Role-based access control (RBAC)** — Admin, Instructor, Student
- User registration with role selection
- Login / Logout with session management
- Password change & password reset via email
- User profile with avatar, bio, headline, and qualification
- Profile editing with image upload support

### 📖 Course Management (Instructor)
- Create and edit courses with title, description, price, and thumbnail
- Organize courses into **Modules** and **Lessons**
- Mark courses as published or draft
- Category-based course organization with auto-generated slugs
- Video URL support for lessons
- Free preview flag for select lessons

### 🎓 Student Experience
- Browse published courses with a responsive card grid
- Course detail page with full curriculum view
- One-click enrollment (free courses auto-complete)
- Payment tracking (Pending / Successful / Failed)
- **My Courses** dashboard to view all enrollments
- **Learning View** with progress tracking per lesson
- Toggle lesson completion with visual checkmarks

### 🛡️ Security & Access Control
- `InstructorRequiredMixin` — restricts course management to instructors/admins
- `CourseOwnerMixin` — ensures only the course owner can edit
- `StudentRequiredMixin` — restricts enrollment views to students
- `EnrolledStudentMixin` — verifies active enrollment + payment before access
- CSRF protection on all forms
- Django's built-in password validators

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.11+** | Core language |
| **Django 5.2** | Web framework |
| **SQLite3** | Default database |
| **Pillow** | Image processing (avatars, thumbnails) |
| **HTML5 / CSS3** | Frontend templates |
| **Inter (Google Font)** | Typography |

---

## 📁 Project Structure

```
Online_Course_Enrollment_System_Django/
├── core/                    # Django project settings
│   ├── settings.py          # Configuration (DB, auth, email, static)
│   ├── urls.py              # Root URL routing
│   ├── wsgi.py              # WSGI entry point
│   └── asgi.py              # ASGI entry point
├── accounts/                # User authentication & profiles
│   ├── models.py            # User (custom), UserProfile
│   ├── managers.py          # CustomUserManager
│   ├── forms.py             # Register, Login, Password forms
│   ├── views.py             # Register, Profile, Password views
│   ├── signals.py           # Auto-create UserProfile on registration
│   ├── admin.py             # Admin configuration
│   └── urls.py              # Auth URL patterns
├── courses/                 # Course, Module, Lesson management
│   ├── models.py            # Category, Course, Module, Lesson
│   ├── forms.py             # Course, Module, Lesson forms
│   ├── views.py             # CRUD views for courses & content
│   ├── mixins.py            # InstructorRequiredMixin, CourseOwnerMixin
│   ├── admin.py             # Admin configuration
│   └── urls.py              # Course URL patterns
├── enrollments/             # Enrollment, Payment, Progress
│   ├── models.py            # Enrollment, Payment, LessonProgress
│   ├── views.py             # Enroll, Learn, Toggle progress views
│   ├── mixins.py            # StudentRequiredMixin, EnrolledStudentMixin
│   ├── admin.py             # Admin configuration
│   └── urls.py              # Enrollment URL patterns
├── templates/               # HTML templates (dark theme)
│   ├── base.html            # Master layout
│   ├── accounts/            # Auth & profile templates
│   ├── courses/             # Course management templates
│   └── enrollments/         # Enrollment & learning templates
├── static/
│   └── css/style.css        # Premium dark theme design system
├── manage.py                # Django CLI
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Online_Course_Enrollment_System_Django.git
cd Online_Course_Enrollment_System_Django
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Admin)

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** to access the application.

---

## 🌐 URL Endpoints

### Authentication (`/`)

| URL | Method | Description |
|-----|--------|-------------|
| `/register/` | GET, POST | User registration |
| `/login/` | GET, POST | User login |
| `/logout/` | POST | User logout |
| `/profile/` | GET | View user profile |
| `/profile/update/` | GET, POST | Edit profile |
| `/password_change/` | GET, POST | Change password |
| `/password_reset/` | GET, POST | Request password reset |
| `/password_reset/done/` | GET | Reset email sent confirmation |
| `/reset/<uidb64>/<token>/` | GET, POST | Set new password |
| `/password_reset/complete/` | GET | Reset success page |

### Courses (`/courses/`)

| URL | Method | Description |
|-----|--------|-------------|
| `/courses/` | GET | Browse all courses |
| `/courses/create/` | GET, POST | Create a new course (Instructor) |
| `/courses/<slug>/` | GET | Course detail page |
| `/courses/<slug>/edit/` | GET, POST | Edit course (Owner) |
| `/courses/<slug>/module/add/` | GET, POST | Add module to course |
| `/courses/<slug>/module/<id>/lesson/add/` | GET, POST | Add lesson to module |

### Enrollments (`/enrollments/`)

| URL | Method | Description |
|-----|--------|-------------|
| `/enrollments/my-courses/` | GET | Student's enrolled courses |
| `/enrollments/enroll/<slug>/` | POST | Enroll in a course |
| `/enrollments/learn/<slug>/` | GET | Course learning view |
| `/enrollments/learn/<slug>/lesson/<id>/toggle/` | POST | Toggle lesson progress |

### Admin

| URL | Description |
|-----|-------------|
| `/admin/` | Django admin panel |

---

## 👥 User Roles

| Role | Permissions |
|------|-------------|
| **Admin** | Full system access, manage all courses and users via admin panel |
| **Instructor** | Create/edit own courses, add modules & lessons, view enrolled students |
| **Student** | Browse courses, enroll, track progress, update profile |

---

## ⚙️ Configuration

### Email (Development)
By default, the project uses Django's **console email backend**, which prints emails to the terminal. To configure real email delivery for production:

```python
# core/settings.py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

### Database
SQLite3 is used by default. For production, consider switching to PostgreSQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'learnvault_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

**Built with ❤️ using Django**
