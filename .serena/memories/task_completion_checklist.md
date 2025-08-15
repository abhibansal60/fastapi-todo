# Task Completion Checklist

## When completing any task, run these commands:

### 1. Code Quality Checks
```bash
# Format code with Black
black .

# Lint and fix with Ruff  
ruff check --fix .

# Format with Ruff
ruff format .

# Sort imports
isort .
```

### 2. Testing
```bash
# Run full test suite
pytest

# Run tests with coverage if available
pytest --cov=app
```

### 3. Verify Application Runs
```bash
# Test import works
python -c "from app.main import app; print('✅ Import successful')"

# Start development server (verify no startup errors)
python scripts/dev.py
```

### 4. API Health Check
```bash
# Verify API is responsive (when server is running)
curl http://localhost:8000/health
```

### 5. Docker Build (if applicable)
```bash
# Verify Docker build works
docker-compose build

# Test Docker run
docker-compose up --build
```

### 6. Git Workflow
```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat: descriptive message about changes"
```

## Critical Checks Before Code Submission
- [ ] All tests pass
- [ ] No linting errors
- [ ] Code is properly formatted
- [ ] Application starts without errors
- [ ] API endpoints respond correctly
- [ ] Type hints are complete
- [ ] Import statements follow project conventions