# API Task

A small FastAPI service for creating, listing, updating, and deleting tasks. Tasks live in memory, so they reset when the process restarts.

## What it does

Each task has an ID, title, completion flag, and created/updated timestamps.

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/tasks/` | Create a task. The JSON body is the title string. |
| `GET` | `/tasks` | List all tasks. |
| `GET` | `/tasks/{task_id}` | Fetch one task. Returns 404 if it does not exist. |
| `PATCH` | `/tasks/{task_id}` | Update `title` and/or `is_done`. |
| `DELETE` | `/tasks/{task_id}` | Delete a task. Returns 204, or 404 if it does not exist. |

## Setup

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Durvankur4/api_task.git
cd api_task
uv sync
```

## Run

```bash
uv run uvicorn api_task.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive API docs.

Example create request:

```bash
curl -X POST http://127.0.0.1:8000/tasks/ \
  -H "Content-Type: application/json" \
  -d '"Write the README"'
```

## Author

[Durvankur Chavan](https://github.com/Durvankur4)
