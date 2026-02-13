# Libro API

## Title
Libro API – Library management backend

## Project Overview
Libro API is a FastAPI-based backend for managing books, users, and loans in a library system. It provides REST endpoints to create and manage books and users, borrow and return books, and query loans using SQLAlchemy ORM with Alembic migrations.

## Key Features
- Book CRUD (create, list, update, delete, read by ID)
- User creation and retrieval
- Borrow and return workflow with availability tracking
- Loan listing and filtering
- SQLAlchemy ORM models and Alembic migrations
- Automated tests for API and CRUD logic

## Tech Stack
- Python 3.11
- FastAPI
- SQLAlchemy ORM
- Alembic (migrations)
- Pydantic
- Uvicorn
- Pytest

## Project Structure
```
libro-api-2/
├─ alembic/
│  ├─ env.py
│  ├─ README
│  ├─ script.py.mako
│  └─ versions/
│     └─ 13a2148eb049_initial_tables.py
├─ app/
│  ├─ __init__.py
│  ├─ crud.py
│  ├─ database.py
│  ├─ main.py
│  ├─ models.py
│  └─ schemas.py
├─ tests/
│  ├─ conftest.py
│  ├─ test_api.py
│  └─ test_crud.py
├─ alembic.ini
├─ requirements.txt
└─ README.md
```

## Git Clone
```bash
git clone <your-repo-url>
cd libro-api-2
```

## Virtual Environment Setup
```bash
python -m venv .venv
source .venv/bin/activate
```

## Install Requirements
```bash
pip install -r requirements.txt
```

> Note: `EmailStr` in Pydantic requires `email-validator`. If missing, install it:
```bash
pip install email-validator
```

## Environment Variables
Create a .env file in the project root:
```
DATABASE_URL=postgresql+psycopg2://USER:PASSWORD@HOST:PORT/DBNAME
```

For local testing you can use SQLite:
```
DATABASE_URL=sqlite:///./libro.db
```

## Alembic Commands (Migrations)
Generate a migration:
```bash
alembic revision --autogenerate -m "your message"
```

Apply migrations:
```bash
alembic upgrade head
```

## Run the FastAPI Backend
```bash
uvicorn app.main:app --reload
```

## Core API Endpoints
Books:
- POST /books/
- GET /books/
- GET /books/{book_id}
- PUT /books/{book_id}
- DELETE /books/{book_id}
- POST /books/{book_id}/borrow

Users:
- POST /users/
- GET /users/{user_id}

Loans:
- POST /loans/{loan_id}/return
- GET /loans/{loan_id}
- GET /loans/

## Run Tests
```bash
pytest
```

## Difficulties Faced
- Test imports failing because the `app` package was not on the Python path
- Missing `email-validator` dependency required by Pydantic `EmailStr`
- In-memory SQLite not shared across threads when using `TestClient`
- Transaction scope conflicts when borrowing/returning books during tests

## What I Learned
- Building REST APIs with FastAPI
- Modeling data with SQLAlchemy and managing relationships
- Handling transactional workflows (borrow/return)
- Managing migrations with Alembic
- Writing API and CRUD tests with Pytest

## Conclusion
Libro API provides a clean foundation for a library management backend with clear domain modeling, consistent REST endpoints, and a tested workflow for borrowing and returning books.
