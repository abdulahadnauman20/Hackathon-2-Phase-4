"""MCP Tool: Update Task for the Cohere AI Todo Assistant"""
from typing import Dict, Any, Optional
from sqlmodel import Session, select
from models import Task, User
from db import get_db


def update_task(
    user_id: int, 
    task_id: int, 
    title: Optional[str] = None, 
    description: Optional[str] = None, 
    completed: Optional[bool] = None
) -> Dict[str, Any]:
    """
    Update an existing task for the specified user.
    
    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to update
        title: New title for the task (optional)
        description: New description for the task (optional)
        completed: New completion status for the task (optional)
        
    Returns:
        Dictionary with the updated task information
    """
    # Get database session
    db_gen = get_db()
    db: Session = next(db_gen)
    
    try:
        # Verify user exists
        user = db.exec(select(User).where(User.id == user_id)).first()
        if not user:
            return {"error": f"User with ID {user_id} not found"}
        
        # Find the task belonging to the user
        task = db.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
        ).first()
        
        if not task:
            return {"error": f"Task with ID {task_id} not found for user {user_id}"}
        
        # Update task fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if completed is not None:
            task.completed = completed
        
        # Add to database and commit
        db.add(task)
        db.commit()
        db.refresh(task)
        
        # Return success response
        return {
            "success": True,
            "task_id": task.id,
            "message": f"Task '{task.title}' updated successfully"
        }
    except Exception as e:
        return {"error": f"Failed to update task: {str(e)}"}
    finally:
        db.close()