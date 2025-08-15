# Suggested Commands

## Development Commands
```bash
# Run development server (recommended)
python scripts/dev.py

# Run development server directly  
uvicorn app.main:app --reload

# Run using main entry point
python main.py
```

## Testing Commands
```bash
# Run all tests
pytest

# Run tests with verbose output
pytest -v

# Run specific test file
pytest tests/test_filename.py
```

## Code Quality Commands
```bash
# Format code with Black
black .

# Lint code with Ruff
ruff check .

# Fix auto-fixable linting issues
ruff check --fix .

# Format code with Ruff
ruff format .

# Sort imports with isort  
isort .
```

## Docker Commands
```bash
# Build and run with docker-compose
docker-compose up --build

# Run in background
docker-compose up -d

# Stop containers
docker-compose down
```

## Windows Utility Commands
```cmd
# List files
dir
ls (if PowerShell)

# Find files
where filename
Get-ChildItem -Recurse -Name "*.py" (PowerShell)

# Search in files
findstr "pattern" *.py
Select-String "pattern" *.py (PowerShell)

# Git commands
git status
git add .
git commit -m "message"
```

## API Testing
```bash
# Health check
curl http://localhost:8000/health

# Create todo
curl -X POST "http://localhost:8000/api/v1/todos/" -H "Content-Type: application/json" -d "{\"title\": \"Test\", \"description\": \"Test description\"}"

# Get all todos
curl http://localhost:8000/api/v1/todos/
```