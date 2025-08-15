# Code Style and Conventions

## Code Formatting and Linting
- **Black**: Line length 88 characters, target Python 3.8+
- **Ruff**: Comprehensive linting with pycodestyle, pyflakes, isort, bugbear, comprehensions, pyupgrade
- **isort**: Black profile for import sorting

## Code Organization
- **Clean Architecture**: Separation of concerns with different layers
- **Package Structure**: All runtime code under `app/` package with proper relative imports
- **Directory Structure**:
  - `app/api/` - API routes
  - `app/crud/` - Database operations  
  - `app/database/` - Database configuration
  - `app/models/` - SQLAlchemy models
  - `app/schemas/` - Pydantic schemas
  - `tests/` - Test files
  - `scripts/` - Development scripts

## Python Best Practices
- **Type Hints**: Full type annotations throughout the codebase
- **Docstrings**: Module-level docstrings for entry points
- **Error Handling**: Proper HTTP status codes, database rollbacks on errors
- **Dependency Injection**: FastAPI's dependency system for database sessions
- **Pydantic Validation**: Input/output data validation with field limits and string stripping

## Naming Conventions
- Functions and variables: snake_case
- Classes: PascalCase
- Constants: UPPER_SNAKE_CASE
- Module imports: from app.module import item pattern