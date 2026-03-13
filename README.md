# 🚀 InternTrack: Premium Internship Application Tracker

**InternTrack** is a state-of-the-art, full-stack web application designed to streamline the internship and job application process for both applicants and administrators. Featuring a stunning **Glassmorphism UI**, dark mode aesthetics, and dynamic data visualization, it offers a premium experience for managing career opportunities.

---

## ✨ Key Features

### 👤 For Applicants
- **Modern User Dashboard**: At-a-glance view of application statistics, upcoming interviews, and recent activity using interactive Chart.js doughnut charts.
- **Smart Job Search**: Browse and filter active job postings by type, company, or location.
- **Secure Application Flow**: Seamless application process with mandatory resume uploads and real-time validation.
- **Profile Management**: Dedicated settings page to manage personal information and contact details.
- **Feedback System**: Integrated review system with custom star ratings to share experiences.
- **Live Status Tracking**: Real-time updates on application progress (Applied → Interview Scheduled → Offer/Rejected).

### 🛠️ For Administrators
- **Robust Admin Dashboard**: Comprehensive oversight of total users, job postings, and global application metrics.
- **Job Posting Management**: Full CRUD capabilities for managing internship and job openings.
- **Applicant Oversight**: Detailed views of every applicant for a specific job, with easy access to resumes.
- **Intelligent Interview Scheduling**: Schedule interviews with built-in email notifications. The system intelligently sends emails only when dates are newly set or modified.
- **User & Feedback Management**: Manage platform users and monitor incoming feedback for quality control.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.12+ / Django 6.0
- **Database**: MySQL (Optimized with MySQL Workbench)
- **Frontend**: HTML5, Vanilla CSS3 (Glassmorphism design system)
- **Data Visualization**: Chart.js
- **UI Components**: Font Awesome 6.4 (Icons), Flatpickr (Premium Date/Time Pickers), Google Fonts (Inter)
- **Email**: Django SMTP / Console Backend

---

## 🚀 Setup Instructions

### 1. Prerequisites
- Python installed on your system.
- MySQL Server running.

### 2. Environment Setup
```bash
# Clone the repository
git clone <repository-url>
cd internship-application-tracker

# Create and activate virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Configuration
1. Create a MySQL database named `internship_tracker_db`.
2. Update the `DATABASES` section in `internship_tracker/settings.py` with your credentials:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'internship_tracker_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306', # or your MySQL port
    }
}
```

### 4. Initialization
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create an admin account
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

---

## 📸 Project Architecture
The project follows the standard Django MVT (Model-View-Template) architecture, refined with a unified design system in `static/css/style.css` to ensure visual consistency across all modules.

Developed with ❤️ by the InternTrack Team.
