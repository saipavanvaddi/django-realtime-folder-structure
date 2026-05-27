# Django Learning

Production-style Django project scaffold.

## Features
- `config/` project settings with `base`, `dev`, and `prod`
- `apps/` folder for reusable applications
- `templates/`, `static/`, and `media/` directories
- Docker support via `infrastructure/docker/Dockerfile` and `infrastructure/docker/docker-compose.yml`
- `.env.example` for environment configuration
- `scripts/` helpers for development and container entrypoint

## Quick start

1. Copy an env file from `envs/` (for local dev use `envs/.env.dev.example` -> `envs/.env.dev`):
   ```bash
   cp envs/.env.dev.example envs/.env.dev
   ```
2. Install dependencies:
   ```bash
   python -m pip install -r requirements/requirements.txt
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Start development server:
   ```bash
   python manage.py runserver
   ```

## Run tests

```bash
pytest -c tests/pytest.ini
```

## Docker

Build and run for local development (uses `infrastructure/docker/docker-compose.dev.yml` override):

```bash
docker compose -f infrastructure/docker/docker-compose.yml -f infrastructure/docker/docker-compose.dev.yml up --build
```

For a production-like run (gunicorn) using `envs/.env.prod`:

```bash
docker compose -f infrastructure/docker/docker-compose.yml up --build -d
```
