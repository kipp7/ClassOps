# Deployment Guide

This guide describes a typical production deployment for the Flask backend.

## 1. Prepare the Server

Install Python 3.10+, MySQL or MariaDB, and a process manager such as systemd, Supervisor, or a container platform.

## 2. Install Dependencies

```bash
cd Classapp/backend
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Configure Environment

Create `backend/.env` from `backend/.env.example` and set production values:

```env
SECRET_KEY=<generate-a-long-random-secret>
DATABASE_URL=<sqlalchemy-database-url>
UPLOAD_FOLDER=/var/lib/classapp/uploads
MAIL_USERNAME=your-mail-account
MAIL_PASSWORD=<mail-provider-app-password>
MAIL_DEFAULT_SENDER=your-mail-account
FRONTEND_RESET_PASSWORD_URL=https://your-domain/reset-password
CORS_ORIGINS=https://your-domain
```

## 4. Initialize Database Tables

```bash
flask --app wsgi:app init-db
```

## 5. Run with Gunicorn

```bash
gunicorn -w 2 -b 0.0.0.0:5200 wsgi:app
```

Put Nginx, Caddy, or another reverse proxy in front of Gunicorn for TLS termination, compression, and request size limits.

## 6. Container Deployment

Build and run the production image locally:

```bash
docker compose up --build
```

For managed container platforms, build from the repository root and expose port `5200`.

## 7. Health Checks

Use the liveness endpoint for load balancers and uptime checks:

```bash
curl http://localhost:5200/health
```

Expected response:

```json
{"service":"classapp","status":"ok"}
```

## 8. Production Checklist

- Rotate any development credentials before deployment.
- Set `FLASK_DEBUG=false`.
- Keep `AUTO_CREATE_TABLES=false` in production after migrations or initial setup are complete.
- Restrict `CORS_ORIGINS` to trusted frontend domains.
- Store uploads outside the repository directory.
- Back up the database and uploaded files.
- Monitor application logs without committing them to Git.
