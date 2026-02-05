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

### 3) Configure PostgreSQL connection

Set environment variables (defaults shown). The app loads `.env` automatically:

```bash
export POSTGRES_DB=postgresuser
export POSTGRES_USER=postgresdb
export POSTGRES_PASSWORD=your_password
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432
```

### 4) Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5) (Optional) Create admin user

```bash
python manage.py createsuperuser
```

### 6) Start the server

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
