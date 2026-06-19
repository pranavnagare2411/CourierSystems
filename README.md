# Courier System

A Django courier tracking system with customer and admin dashboards.

## Features

- Customer registration and login
- Admin login and parcel status management
- Parcel booking with unique tracking IDs
- Parcel tracking history
- Role-based dashboards for customers and admins

## Local Setup

1. Create a Python virtual environment and activate it:

   ```bash
   python -m venv venv
   source venv/Scripts/activate   # Windows PowerShell
   # or
   source venv/bin/activate       # macOS/Linux
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy environment configuration:

   ```bash
   copy .env.example .env
   ```

4. Update `.env` if needed. For local testing, `USE_SQLITE=True` is recommended.

5. Apply migrations:

   ```bash
   python manage.py migrate
   ```

6. Create a superuser (optional):

   ```bash
   python manage.py createsuperuser
   ```

7. Run the development server:

   ```bash
   python manage.py runserver
   ```

8. Open the site locally:

   ```text
   http://127.0.0.1:8000/
   ```

## Notes

- Do not commit `.env` to GitHub.
- The project defaults to SQLite locally, but can be configured to use MySQL via `.env`.
