
# BaladiFix Deployment

A small Django REST API for managing municipal reports.

## Features
- Create municipal reports
- List all reports
- Retrieve report details
- Health check endpoint
- Structured JSON logging
- HTTP request monitoring

## Technologies
- Python
- Django
- Django REST Framework
- SQLite

## Installation

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health/ | Health check |
| GET | /api/reports/ | List reports |
| POST | /api/reports/ | Create report |
| GET | /api/reports/1/ | Report details |

## Logging

Structured JSON logs record HTTP requests,
status codes, request duration and report creation.
