"""MCP Tool: Complete Task for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from sqlmodel import Session, select
from models import Task, User
from db import get_db


def complete_task(user_id: int, task_id: int) -> Dict[str, Any]:
    """
    Mark a task as completed for the specified user.
    
    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to mark as completed
        
    Returns:
        Dictionary with the completion status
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
        
        # Update task completion status
        task.completed = True
        db.add(task)
        db.commit()
        db.refresh(task)
        
        # Return success response
        return {
            "success": True,
            "task_id": task.id,
            "message": f"Task '{task.title}' marked as completed"
        }
    except Exception as e:
        return {"error": f"Failed to complete task: {str(e)}"}
    finally:
        db.close()