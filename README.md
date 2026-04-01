# 🎓 Django School Management System

<div align="center">
  <img src="https://img.shields.io/badge/ITI-Information_Technology_Institute-blue?style=for-the-badge" alt="ITI Badge">
  <img src="https://img.shields.io/badge/Track-Open_Source-2ea44f?style=for-the-badge" alt="Open Source Track">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django Badge">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge">
</div>

## 📌 About

A comprehensive, full-stack School Management System built with Django. This application was developed during my training in the **Open Source Track** at the **Information Technology Institute (ITI)**. It allows administrators to manage students, subjects, grades, and handles custom user authentication. It also provides a RESTful API for seamless integration with other frontends or mobile applications.

## 🌟 Key Features

### 🏫 School Management
* **Students:** Add, update, view, and manage student profiles, including profile images.
* **Subjects:** Manage school subjects and course descriptions.
* **Grades:** Track and record student grades for specific subjects.
* **Feedback System:** Allows users to submit messages and feedback to the administration.

### 🔐 User Authentication (Custom)
* **Registration & Login:** Secure authentication system using custom users.
* **User Profiles:** Personalized user dashboard and profile management.
* Custom user model tailored for email-based authentication.

### 🔌 REST API (Django REST Framework)
* Fully functional API endpoints for handling `Students`, `Subjects`, `Grades`, and `Users`.
* Supports GET, POST, PUT, DELETE methods via DRF Serializers and API Views.

## 🛠️ Technologies Used
* **Backend:** Python, Django, Django REST Framework (DRF)
* **Database:** SQLite (default, easily switchable to PostgreSQL)
* **Frontend:** HTML5, CSS3, Django Templates
* **Version Control:** Git & GitHub

## 🚀 Installation & Setup

Follow these steps to run the project locally on your machine.

### Prerequisites
* Python 3.8+
* Git

### Step-by-Step Guide

1. **Clone the repository**
   ```bash
   git clone https://github.com/Mostafa-Khalifaa/django-school-management.git
   cd django-school-management
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies**
   Make sure you have Django and Django REST Framework installed:
   ```bash
   pip install django djangorestframework pillow
   ```
   *(Note: pillow is required for handling image uploads)*

4. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```
   The application will be available at `http://127.0.0.1:8000/`.

## 📂 Project Structure
```text
django-school-management/
├── school_project/      # Main Django project settings & URLs
├── school/              # App for managing students, subjects, grades
├── users/               # App for custom authentication & profiles
├── media/               # User uploaded files (e.g., student photos)
├── static/              # CSS, JavaScript, and static images
├── templates/           # Global HTML templates
└── manage.py            # Django command-line utility
```

<div align="center">
<sub>Developed by <a href="https://github.com/Mostafa-Khalifaa">Mostafa Khalifa</a> | Built with ❤️ during the ITI Open Source Intake.</sub>
</div>
