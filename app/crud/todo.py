from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from typing import List, Optional
from fastapi import HTTPException, status
from ..models.todo import Todo
from ..schemas.todo import TodoCreate, TodoUpdate


class TodoCRUD:
    def __init__(self, db: Session):
        self.db = db

    def create(self, todo: TodoCreate) -> Todo:
        db_todo = Todo(**todo.model_dump())
        self.db.add(db_todo)
        try:
            self.db.commit()
            self.db.refresh(db_todo)
        except SQLAlchemyError:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create todo"
            )
        return db_todo

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        return self.db.query(Todo).filter(Todo.id == todo_id).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Todo]:
        return self.db.query(Todo).offset(skip).limit(limit).all()

    def update(self, todo_id: int, todo_update: TodoUpdate) -> Optional[Todo]:
        db_todo = self.get_by_id(todo_id)
        if not db_todo:
            return None
        
        update_data = todo_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_todo, field, value)
        
        try:
            self.db.commit()
            self.db.refresh(db_todo)
        except SQLAlchemyError:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update todo"
            )
        return db_todo

    def delete(self, todo_id: int) -> bool:
        db_todo = self.get_by_id(todo_id)
        if not db_todo:
            return False
        
        self.db.delete(db_todo)
        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to delete todo"
            )
        return True

    def get_completed(self) -> List[Todo]:
        return self.db.query(Todo).filter(Todo.completed.is_(True)).all()

    def get_pending(self) -> List[Todo]:
        return self.db.query(Todo).filter(Todo.completed.is_(False)).all()
