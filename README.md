# Internship Application Tracker

A Django web application for tracking internship and job applications.

## Features

- User authentication
- Add, edit, delete applications
- Track application status (Applied, Interview, Offer, Rejected)
- Dashboard with statistics
- Resume upload
- Email reminders (basic setup)

## Setup Instructions

1. Install Python 3.8+
2. Clone the repository
3. Create virtual environment: `python -m venv venv`
4. Activate: `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Set up MySQL database named 'internship_tracker'
7. Update settings.py with your database credentials
8. Run migrations: `python manage.py makemigrations && python manage.py migrate`
9. Create superuser: `python manage.py createsuperuser`
10. Run server: `python manage.py runserver`

## Database Schema

- User (Django built-in)
- Application: user, company, position, status, applied_date, interview_date, notes, resume

## API Documentation

Basic REST API can be added with Django REST Framework (not implemented yet).