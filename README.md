# TaskForge — Backend

> A minimal FastAPI backend for managing simple tasks. Includes basic CRUD for tasks, SQLAlchemy-based persistence, and Docker Compose setup.

## Features

- REST API for tasks (create, read, update, delete)
- SQLAlchemy database integration
- Ready for local development with Uvicorn or Docker Compose

## Tech stack

- Python 3.10+
- FastAPI
- SQLAlchemy
- Uvicorn
- Docker & Docker Compose (optional)

## Requirements

- Python 3.10 or newer
- Recommended: virtual environment
- See `requirements.txt` for Python dependencies

## Quickstart (local)

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.
# On PowerShell (Windows):
.venv\Scripts\Activate.ps1
# On cmd.exe (Windows):
.venv\Scripts\activate.bat
# On macOS/Linux:
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app (development):

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open http://127.0.0.1:8000/docs for the interactive API docs.

## Quickstart (Docker)

Build and run with Docker Compose:

```bash
docker compose up --build
```

## API Endpoints

- `GET /` — welcome message
- `GET /tasks` — list all tasks
- `GET /tasks/{task_id}` — get a single task by ID
- `POST /tasks` — create a new task
- `PATCH /tasks/{task_id}` — update a task (partial)
- `DELETE /tasks/{task_id}` — delete a task

## Project structure

- `app/` — main application package
  - `main.py` — FastAPI app entrypoint
  - `core/` — configuration, database, dependencies
  - `models/` — SQLAlchemy models
  - `routers/` — API routers (`hello.py`, `task_router.py`)
  - `schemas/` — Pydantic schemas
  - `services/` — business logic for tasks
- `requirements.txt` — Python dependencies
- `Dockerfile`, `docker-compose.yml` — container setup

## Notes

- Check `app/core/config.py` for configuration options and database settings.
- Database migrations are stored in `alembic/`.

If you'd like, I can also add example requests, environment variable documentation, or an `examples/` folder with curl commands.
