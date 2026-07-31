# Grypha API

Django REST Framework backend for Grypha.

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)

## Local development

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/v1/`, with interactive
documentation at `http://127.0.0.1:8000/api/docs/`.

## Quality checks

```powershell
uv run pytest
uv run ruff check .
uv run python manage.py check
```
