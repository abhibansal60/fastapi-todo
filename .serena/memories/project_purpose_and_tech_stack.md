# Project Purpose and Tech Stack

## Purpose
FastAPI Todo is a well-structured todo list API built with FastAPI following Python best practices. It provides CRUD operations for todo items with additional features like status filtering and pagination.

## Key Features
- Create, read, update, and delete todos
- Mark todos as completed/pending  
- Filter todos by status (completed/pending)
- Pagination support
- SQLite database with SQLAlchemy ORM
- Comprehensive test suite
- Docker support

## Tech Stack
- **Backend Framework**: FastAPI 0.104.1
- **Server**: Uvicorn with standard features
- **Database**: SQLite with SQLAlchemy ORM 2.0.23
- **Data Validation**: Pydantic 2.5.0 with Settings 2.1.0
- **Testing**: pytest 7.4.3 with asyncio support and httpx
- **Code Quality**: Ruff linting, Black formatting
- **Python Version**: >=3.8
- **Deployment**: Docker with docker-compose

## API Structure
- Base URL: http://localhost:8000
- API routes under `/api/v1/`
- Interactive docs at `/docs`
- Alternative docs at `/redoc`