# Courier System Project Report

## Project Summary

This project is a Django-based courier tracking system that supports two user roles: customers and admins.

Customers can:
- Register and log in
- Book couriers with sender and receiver details
- Track parcels by tracking ID
- View owned parcel history and status

Admins can:
- Log in with an admin account
- View all parcels in the system
- Update parcel status and location
- Delete parcel records

## Architecture

- Django project: `courier_system`
- App: `tracker`
- Custom user model: `tracker.CustomUser`
- Main models:
  - `Parcel` — stores booking details, status, weight, courier type, and related user
  - `TrackingHistory` — records parcel status changes and locations

## Key Files

- `manage.py` — Django command runner
- `courier_system/settings.py` — Django settings with environment-based configuration
- `courier_system/urls.py` — root URL configuration
- `tracker/models.py` — data models for users, parcels, and tracking history
- `tracker/views.py` — view functions for registration, login, dashboards, booking, tracking, and admin actions
- `tracker/urls.py` — application routes
- `tracker/forms.py` — form definitions for user registration, courier booking, and status updates
- `README.md` — setup and usage instructions
- `.env.example` — environment file template
- `.gitignore` — ignored files for GitHub

## Local Setup

1. Create and activate a Python virtual environment.
2. Install dependencies from `requirements.txt`.
3. Copy `.env.example` to `.env` and update values if needed.
4. Run `python manage.py migrate` to create the database schema.
5. Start the app with `python manage.py runserver`.
6. Open `http://127.0.0.1:8000/` in your browser.

## GitHub Publishing

To publish this project to GitHub, run these commands after installing Git:

```bash
cd c:/Users/Pranav/OneDrive/Desktop/courier_system
git init
git add .
git commit -m "Initial project upload"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

If you prefer GitHub CLI and it is installed:

```bash
gh repo create <your-username>/<your-repo> --public --source=. --remote=origin
git push -u origin main
```

## Notes

- `.env` is included for local use but should not be committed to GitHub.
- Use `.env.example` as the public template.
- The project is configured to use SQLite locally by default via `.env`.

---

*Generated as a GitHub-ready project report.*
