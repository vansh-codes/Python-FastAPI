# Python — FastAPI learning & advanced Python tips

Overview
--------

This repository is my personal learning workspace for building backend applications with FastAPI. I already know Python basics and I'm using this repo to collect:

- advanced Python practical tips and patterns
- FastAPI learning notes, examples, and best practices
- small runnable examples, testing tips, and deployment notes

Use this repo as a concise, hands-on reference while you learn FastAPI fast.

Goals / What you'll find here
-----------------------------

- Minimal FastAPI app examples and how to run them
- Pydantic model patterns and validation tips
- Dependency injection and router organization
- Async code patterns and concurrency considerations
<!-- - Testing strategies with TestClient and pytest -->
- Deployment notes (uvicorn, Docker, simple hosting tips)
<!-- - Short, focused advanced-Python notes (typing, dataclasses, context managers, generators, useful stdlib modules) -->

Prerequisites
-------------

- Python 3.10+ recommended (async/typing improvements)
- Basic familiarity with Python syntax and virtual environments

Quick start
-----------

Create a virtual environment and install minimal dependencies:

```bash
python -m venv venv
source .venv/Scripts/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install fastapi uvicorn
```

Minimal FastAPI app (example)
------------------------------

Create a `main.py` with a tiny app (this repo already contains `main.py`):

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def read_root():
	return {"message": "Hello, FastAPI!"}
```

Run locally with uvicorn (auto-reload during development):

```bash
uvicorn main:app --reload
```

<!-- Project structure (recommended)
-------------------------------

This repo is intentionally small. As you grow, consider a structure like:

- `app/` — main application package
  - `main.py` — app entry
  - `api/` — routers (grouped by resource)
  - `models/` — Pydantic schemas and DB models
  - `services/` — business logic
  - `core/` — settings, common utils
- `tests/` — pytest tests for API and services
- `Dockerfile`, `requirements.txt` or `pyproject.toml` -->

<!-- FastAPI learning tips (practical)
--------------------------------

- Pydantic first: design request/response models with Pydantic early.
- Keep routers small: one router per resource (users, items, auth).
- Use dependency injection (`Depends`) for shared logic (DB sessions, auth checks).
- Prefer typed signatures — editors and docs (OpenAPI) benefit.
- Use response_model in endpoints to control output and validation.
- Be explicit about status codes and error models. -->

<!-- Advanced Python practical tips (short list)
------------------------------------------

- typing: prefer explicit types for public functions; use `TypeAlias` and `Protocol` where helpful.
- dataclasses: great for simple value objects (or use Pydantic models for data transfer).
- context managers: use `contextlib` for resource management (DB sessions, files).
- generators/iterators: stream large responses or process big datasets lazily.
- async: avoid blocking calls in async endpoints — use thread executors or async libraries.
- functools.lru_cache for expensive pure functions (caching config parsing, etc.). -->

<!-- FastAPI-specific patterns & examples
----------------------------------

- Router example:

```python
from fastapi import APIRouter

router = APIRouter(prefix="/items")

@router.get("/")
async def list_items():
	return []
```

- Dependency override (useful in tests):

```python
from fastapi import Depends

def get_db():
	# yield DB session
	pass

def get_current_user(db=Depends(get_db)):
	# use db/session
	pass
``` -->

<!-- Testing tips
------------

- Use `fastapi.testclient.TestClient` for endpoint tests (sync wrapper around ASGI):

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
	r = client.get("/")
	assert r.status_code == 200
	assert r.json() == {"message": "Hello, FastAPI!"}
``` -->

<!-- - For async-heavy logic, test services directly with pytest-asyncio and avoid hitting the network.
- Use dependency overrides to inject test doubles (stubs/mocks) for DB, external APIs.

Deployment notes
----------------

- For production, run with uvicorn Gunicorn combo (uvicorn workers managed by Gunicorn) or use Uvicorn's recommended production settings.
- Example minimal `uvicorn` command for production (adjust workers):

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

- Containerize with a small `Dockerfile` and set entrypoint to run uvicorn.

Resources & further reading
--------------------------

- FastAPI docs — https://fastapi.tiangolo.com/ (official and best resource)
- Pydantic docs — https://docs.pydantic.dev/
- Starlette (underlying ASGI toolkit) — https://www.starlette.io/
- AsyncIO docs and tutorials — for concurrency patterns

Notes & next steps
------------------ -->

---

## 🧑‍💻 Author

**Vansh**
Learning Python FastAPI step by step 🐍💡

> "Build small, learn fast, improve continuously."

---

### 🔗 Resources

* [FastAPI Docs](https://fastapi.tiangolo.com/)
* [Pydantic Docs](https://docs.pydantic.dev/)
* [Uvicorn](https://www.uvicorn.org/)

```