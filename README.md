# FastAPI Todo List

A simple and well-structured todo list API built with FastAPI following Python best practices.

## Features

- Create, read, update, and delete todos
- Mark todos as completed/pending
- Filter todos by status (completed/pending)
- Pagination support
- SQLite database with SQLAlchemy ORM
- Pydantic schemas for data validation
- Comprehensive test suite
- Docker support

## Project Structure

```
fastapi-todo/
├── app/
│   ├── api/           # API routes
│   ├── crud/          # Database operations
│   ├── database/      # Database configuration
│   ├── models/        # SQLAlchemy models
│   └── schemas/       # Pydantic schemas
├── tests/             # Test files
├── main.py           # FastAPI application entry point
├── requirements.txt  # Python dependencies
├── pyproject.toml   # Project configuration
└── README.md        # This file
```

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Development Server
```bash
# Option 1: Direct uvicorn command
uvicorn app.main:app --reload

# Option 2: Using the entry point
python main.py

# Option 3: Using the development script
python scripts/dev.py
```

### Docker
```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, visit:
- Interactive API docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

## API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check
- `POST /api/v1/todos/` - Create a new todo
- `GET /api/v1/todos/` - Get all todos (with pagination)
- `GET /api/v1/todos/{id}` - Get a specific todo
- `PUT /api/v1/todos/{id}` - Update a todo
- `DELETE /api/v1/todos/{id}` - Delete a todo
- `GET /api/v1/todos/status/completed` - Get completed todos
- `GET /api/v1/todos/status/pending` - Get pending todos

## Running Tests

```bash
pytest
```

## Best Practices Implemented

1. **Clean Architecture**: Separation of concerns with different layers (API, CRUD, Models, Schemas)
2. **Package Structure**: All runtime code under `app/` package with proper relative imports
3. **Type Hints**: Full type annotations throughout the codebase
4. **Pydantic Validation**: Input/output data validation with field limits and string stripping
5. **Dependency Injection**: FastAPI's dependency system for database sessions
6. **Error Handling**: Proper HTTP status codes, database rollbacks on errors
7. **Testing**: Comprehensive test suite with database isolation
8. **Configuration**: Environment-based settings with Pydantic Settings
9. **Code Quality**: PEP 8 compliance, proper boolean comparisons
10. **Documentation**: Auto-generated API documentation with field descriptions
11. **Docker Support**: Containerized deployment
12. **Development Tools**: Ruff linting, Black formatting, type checking ready

## Example Usage

### Create a todo:
```bash
curl -X POST "http://localhost:8000/api/v1/todos/" \
     -H "Content-Type: application/json" \
     -d '{"title": "Learn FastAPI", "description": "Study FastAPI documentation"}'
```

### Get all todos:
```bash
curl "http://localhost:8000/api/v1/todos/"
```

### Update a todo:
```bash
curl -X PUT "http://localhost:8000/api/v1/todos/1" \
     -H "Content-Type: application/json" \
     -d '{"completed": true}'
```
