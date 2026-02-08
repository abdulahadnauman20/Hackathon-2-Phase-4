"""MCP Tool: Add Task for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from sqlmodel import Session, select
from models import Task, User
from db import get_db


def add_task(user_id: int, title: str, description: str = None) -> Dict[str, Any]:
    """
    Add a new task for the specified user.
    
    Args:
        user_id: ID of the user to add the task for
        title: Title of the task
        description: Optional description of the task
        
    Returns:
        Dictionary with the created task information
    """
    # Get database session
    db_gen = get_db()
    db: Session = next(db_gen)
    
    try:
        # Verify user exists
        user = db.exec(select(User).where(User.id == user_id)).first()
        if not user:
            return {"error": f"User with ID {user_id} not found"}
        
        # Create new task
        task_data = {
            "user_id": user_id,
            "title": title,
            "description": description
        }
        task = Task(**task_data)
        
        # Add to database
        db.add(task)
        db.commit()
        db.refresh(task)
        
        # Return success response
        return {
            "success": True,
            "task_id": task.id,
            "message": f"Task '{title}' added successfully"
        }
    except Exception as e:
        return {"error": f"Failed to add task: {str(e)}"}
    finally:
        db.close()