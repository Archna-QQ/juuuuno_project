# JUUUNO Backend (Django)

Backend APIs and content models for the JUUUNO site. Provides dynamic content
endpoints and Swagger documentation.

## Local Deployment

### 1) Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4) (Optional) Create admin user

```bash
python manage.py createsuperuser
```

### 5) Start the server

```bash
python manage.py runserver
```

Server runs at: `http://127.0.0.1:8000/`

## API Documentation

Swagger UI:

- `http://127.0.0.1:8000/api/docs/`

OpenAPI schema:

- `http://127.0.0.1:8000/api/schema/`

### Core Endpoints

Base path: `http://127.0.0.1:8000/api/`

- `site/` — full site payload
- `settings/` — site metadata
- `nav/` — navigation
- `footer/` — footer groups + links
- `hero/`
- `stats/`
- `roadmap/`
- `leadership/`
- `nodes/`
- `research-labs/`
- `feed/`
- `ledger/metrics/`
- `ledger/filings/`
- `contact/`
- `jobs/benefits/`
- `jobs/positions/`
- `policies/`
- `terminal/`
- `content/<key>/`

## Admin

Admin panel:

- `http://127.0.0.1:8000/admin/`

Use Django admin to manage all content and extra fields.
