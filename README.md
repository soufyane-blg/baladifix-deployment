BaladiFix

BaladiFix is a backend application that allows users to report municipal infrastructure problems, such as damaged roads, broken streetlights, and waste-related issues.

The application is built with Django REST Framework and provides a simple REST API for creating, listing, and retrieving reports.

Features

* Create municipal reports.
* View all submitted reports.
* Retrieve a specific report.
* Categorize infrastructure problems.
* Track report status.
* Check application health.
* Record structured application logs.
* Monitor HTTP requests.

Technologies

* Python
* Django
* Django REST Framework
* SQLite
* Docker
* Docker Compose
* GitHub Actions
* Ruff
* Prometheus
* Grafana

Getting Started

1. Clone the repository

git clone <repository-url>
cd <repository-directory>

2. Create a virtual environment

python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Apply database migrations

python manage.py migrate

5. Run the application

python manage.py runserver

The application will be available at:

http://localhost:8000

Running with Docker

Build and start the services:

docker compose up --build -d

Apply database migrations:

docker compose exec web python manage.py migrate

Check running services:

docker compose ps

Stop the services:

docker compose down

API Endpoints

Method	Endpoint	Description
GET	/api/reports/	List all reports
POST	/api/reports/	Create a report
GET	/api/reports/{id}/	Retrieve a report
GET	/health/	Check application health
GET	/metrics	Application monitoring metrics

Create a Report

Example request body:

{
  "title": "Broken streetlight",
  "description": "The streetlight is not working.",
  "category": "streetlight",
  "location": "Istanbul"
}

Testing

Run automated tests:

python manage.py test

Run code quality checks:

ruff check .

Monitoring

The application uses Prometheus and Grafana to monitor HTTP requests and response times.

When running with Docker Compose, the services are available at:

Service	URL
Django API	http://localhost:8000
Prometheus	http://localhost:9090
Grafana	http://localhost:3000

Project Purpose

BaladiFix was developed to demonstrate backend development using Django REST Framework, together with containerization, automated testing, continuous integration, logging, and application monitoring.