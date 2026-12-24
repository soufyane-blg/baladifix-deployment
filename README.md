# BaladiFix – Deployment & Maintenance

A Django REST API for reporting local infrastructure issues (damaged roads, broken streetlights, waste, and sidewalks), demonstrating containerization, CI, automated testing, structured logging, and monitoring.

- **Student:** Soufyane Belgueliel (`20222022700`)
- **Course:** ESOF401 – Software Deployment and Maintenance (`2026–2027`)
- **Repository:** https://github.com/soufyane-blg/baladifix-deployment

## Technologies
Python · Django REST Framework · Docker & Docker Compose · GitHub Actions · Ruff · Prometheus · Grafana

## Features
- Create, list, and retrieve municipal infrastructure reports
- Categories: `streetlight`, `road`, `waste`, `sidewalk`, `other`
- Statuses: `pending`, `in_progress`, `resolved`
- Structured JSON logging (`http_method`, `path`, `status_code`, `duration_ms`)
- Automated testing, CI, health check, and monitoring

## Project Structure
```text
baladifix-deployment/
├── .github/workflows/
├── config/
├── reports/ (middleware.py, models.py, views.py, tests.py)
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── requirements.txt
├── manage.py
└── README.md
```

## Quick Start

### Option 1: Docker Compose (Recommended)
```bash
git clone [https://github.com/soufyane-blg/baladifix-deployment.git](https://github.com/soufyane-blg/baladifix-deployment.git)
cd baladifix-deployment
docker compose up --build -d
docker compose exec web python manage.py migrate
```
To stop: `docker compose down`

### Option 2: Local Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Services
| Service | URL |
| :--- | :--- |
| Django API | http://localhost:8000 |
| Health Check | http://localhost:8000/health/ |
| Metrics | http://localhost:8000/metrics |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/reports/` | List all reports |
| `POST` | `/api/reports/` | Create a report |
| `GET` | `/api/reports/{id}/` | Retrieve a specific report |
| `GET` | `/health/` | Application health check |
| `GET` | `/metrics` | Prometheus metrics |

```bash
curl -X POST http://localhost:8000/api/reports/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Broken streetlight","description":"Streetlight is not working","category":"streetlight","location":"Istanbul"}'
```

Health check response:
```json
{"status": "healthy", "application": "BaladiFix API"}
```

## Testing, Quality & CI
```bash
python manage.py test   # 5 automated API tests
ruff check .            # Code quality check
```
On push or pull request, **GitHub Actions** runs: Checkout → Setup Python 3.12 → Install dependencies → Ruff → Django tests → Build Docker image.

## Monitoring & Logging
- **Prometheus** scrapes `http://web:8000/metrics` every `5s` (via `django-prometheus`).
- **Grafana** visualizes request count, rate, and response time on **`BaladiFix Monitoring Dashboard 20222022700`**.
- **Logging:** Custom middleware emits structured JSON logs per request to `stdout`.

## Limitations
No centralized logging, distributed tracing, container registry publishing, or automatic remote deployment.
