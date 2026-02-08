"""Utility functions for database operations shared across tools"""
from typing import Generator
from sqlmodel import Session
from db import get_db
from models import User


def get_valid_user_session(user_id: int) -> Generator[Session, None, None]:
    """
    Get a database session and verify that the user exists.
    
    Args:
        user_id: ID of the user to validate
        
    Yields:
        Database session if user exists
    """
    db_gen = get_db()
    db: Session = next(db_gen)
    
    try:
        # Verify user exists
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            db.close()
            raise ValueError(f"User with ID {user_id} not found")
        
        yield db
    finally:
        db.close()


def validate_user_ownership(db: Session, user_id: int, model_class, record_id: int) -> bool:
    """
    Validate that a record belongs to the specified user.
    
    Args:
        db: Database session
        user_id: ID of the user
        model_class: SQLModel class (e.g., Task, Conversation)
        record_id: ID of the record to check
        
    Returns:
        True if the record belongs to the user, False otherwise
    """
    # Assuming the model has a user_id field
    record = db.query(model_class).filter(
        model_class.id == record_id,
        model_class.user_id == user_id
    ).first()
    
    return record is not None