from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database.connection import get_db
from ..crud.todo import TodoCRUD
from ..schemas.todo import TodoCreate, TodoUpdate, TodoResponse

router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    """Create a new todo item."""
    crud = TodoCRUD(db)
    return crud.create(todo)


@router.get("/", response_model=List[TodoResponse])
def get_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all todo items with pagination."""
    crud = TodoCRUD(db)
    return crud.get_all(skip=skip, limit=limit)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    """Get a specific todo item by ID."""
    crud = TodoCRUD(db)
    todo = crud.get_by_id(todo_id)
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return todo


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    """Update a todo item."""
    crud = TodoCRUD(db)
    todo = crud.update(todo_id, todo_update)
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """Delete a todo item."""
    crud = TodoCRUD(db)
    if not crud.delete(todo_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )


@router.get("/status/completed", response_model=List[TodoResponse])
def get_completed_todos(db: Session = Depends(get_db)):
    """Get all completed todo items."""
    crud = TodoCRUD(db)
    return crud.get_completed()


@router.get("/status/pending", response_model=List[TodoResponse])
def get_pending_todos(db: Session = Depends(get_db)):
    """Get all pending todo items."""
    crud = TodoCRUD(db)
    return crud.get_pending()
