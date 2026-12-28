# Fatemeh Sirizi — Task Management API

A task-management REST API built with Django and Django REST Framework.

## Features
- User registration and JWT authentication
- Create, list, retrieve, update, and delete tasks
- Task statuses: `todo`, `in_progress`, `done`
- Optional due dates
- Per-user task isolation
- Filtering by status and due date
- Search by title and description
- Ordering and paginated responses
- Django admin interface

## Requirements
- Python 3.10+
- pip

## Windows setup (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell blocks activation, use Command Prompt:
```bat
.venv\Scripts\activate.bat
```

## macOS / Linux setup
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` (API root may show 404; use the endpoints below).
Admin: `http://127.0.0.1:8000/admin/`

## Authentication

Register:
```http
POST /api/auth/register/
Content-Type: application/json

{
  "username": "fatemeh",
  "email": "fatemeh@example.com",
  "password": "Choose-A-Strong-Password-123!"
}
```

Obtain tokens:
```http
POST /api/auth/token/
Content-Type: application/json

{
  "username": "fatemeh",
  "password": "Choose-A-Strong-Password-123!"
}
```

Send the access token on protected requests:
```http
Authorization: Bearer <access-token>
```

Refresh:
```http
POST /api/auth/token/refresh/
Content-Type: application/json

{"refresh": "<refresh-token>"}
```

## Task endpoints

All task endpoints require a valid access token.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/tasks/` | List your tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Retrieve one of your tasks |
| PUT/PATCH | `/api/tasks/{id}/` | Update one of your tasks |
| DELETE | `/api/tasks/{id}/` | Delete one of your tasks |

Example:
```json
{
  "title": "Prepare project documentation",
  "description": "Write API usage and setup instructions.",
  "status": "in_progress",
  "due_date": "2026-12-31"
}
```

Query parameters:
- `?status=todo`
- `?due_date=2026-12-31`
- `?search=documentation`
- `?ordering=due_date`
- `?ordering=-created_at`
- `?page=2`

Users cannot view, update, or delete another user's tasks. The server assigns task ownership from the authenticated account; clients cannot choose an owner.

## Tests
```bash
python manage.py test
```

## Environment variables
`.env.example` contains local development defaults. For production, set a unique secret key, `DEBUG=False`, and the correct `ALLOWED_HOSTS`. Use HTTPS and a production database for deployment.

## Project structure
```text
accounts/
config/
docs/
postman/
tasks/
manage.py
requirements.txt
.env.example
```
