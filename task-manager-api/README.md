# Task Manager API

A RESTful task management API built with **FastAPI** and **PostgreSQL**.

## Features
- Create, read, update, delete tasks
- Filter tasks by status (`pending`, `in_progress`, `done`) or priority (`low`, `medium`, `high`)
- Patch just the status of a task independently
- Summary endpoint returning counts by status and priority
- Full Pydantic validation with auto-generated OpenAPI docs

## Tech Stack
- Python 3.11+, FastAPI, SQLAlchemy, PostgreSQL, Pydantic

## Project Structure
```
task-manager-api/
├── main.py       # Routes
├── models.py     # SQLAlchemy ORM
├── schemas.py    # Pydantic schemas
├── crud.py       # DB operations
├── database.py   # Connection config
└── requirements.txt
```

## Setup
```bash
pip install -r requirements.txt
# Set your DB credentials in database.py
uvicorn main:app --reload
```
Docs at: `http://localhost:8000/docs`

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tasks` | Create task |
| GET | `/tasks` | List all (with filters) |
| GET | `/tasks/{id}` | Get single task |
| PUT | `/tasks/{id}` | Update task |
| PATCH | `/tasks/{id}/status` | Update status only |
| DELETE | `/tasks/{id}` | Delete task |
| GET | `/tasks/summary/stats` | Status/priority summary |
