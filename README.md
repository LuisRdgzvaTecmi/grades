# Grade Tracker

A basic Django CRUD application to track subjects and their gradable activities (homework, quizzes, exams, etc.).

## Features
- **Subject Management**: Create, view, edit, and delete subjects.
- **Grade Tracking**: Add activities to subjects with grade, type, and date.
- **Statistics**: View average, best, and lowest grades per subject.
- **Responsive Design**: Modern dark-mode UI built with Bootstrap 5.

## Quick Start
1. **Set up environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install django python-dotenv
   ```
2. **Configure Environment**:
   Create a `.env` file with a `SECRET_KEY`.
3. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```
4. **Start Server**:
   ```bash
   python manage.py runserver
   ```
   Visit `http://127.0.0.1:8000/` in your browser.
