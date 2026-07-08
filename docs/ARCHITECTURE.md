# Architecture

ClassApp is a compact Flask backend organized around an application factory and feature-specific blueprints.

## Runtime Flow

```mermaid
flowchart LR
    Client["Client / Frontend"] --> API["Flask API /classapi"]
    API --> Blueprints["Feature Blueprints"]
    Blueprints --> Models["SQLAlchemy Models"]
    Models --> Database["MySQL, MariaDB, or SQLite"]
    API --> Mail["SMTP Mail Provider"]
    API --> Storage["Upload Folder"]
```

## Main Components

- `backend/app/__init__.py` creates the Flask application, loads configuration, initializes extensions, and registers blueprints.
- `backend/app/config.py` centralizes environment-driven runtime settings.
- `backend/app/models.py` contains SQLAlchemy models for users, notices, activities, attendance, courses, enrollments, and monitor rotation.
- `backend/app/routes/` contains feature modules mapped under `/classapi`.
- `backend/app.py` is the local development entry point.
- `backend/wsgi.py` is the production WSGI entry point for Gunicorn or compatible servers.

## Data Model Summary

| Model | Purpose |
| --- | --- |
| `User` | Student, committee, and admin accounts |
| `Notice` | Announcements and attendance notices |
| `NoticeCategory` | Notice classification |
| `Activity` | Class activity metadata |
| `AttendanceApplication` | Leave applications and approval state |
| `MonitorList` | Weekly monitor rotation |
| `Course` | Course catalog |
| `Enrollment` | Student-course relationships |
| `EmailCode` | Short-lived password reset codes |

## Security Notes

- Runtime secrets are loaded from environment variables.
- Passwords are stored as Werkzeug password hashes.
- Legacy plaintext passwords are upgraded after a successful login.
- Uploaded files are excluded from version control and restricted to an allow-list of extensions.
- Public vulnerability reports should follow `SECURITY.md`.
