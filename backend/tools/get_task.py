"""MCP Tool: Get Task for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from sqlmodel import Session, select
from models import Task, User
from db import get_db


def get_task(user_id: int, task_id: int) -> Dict[str, Any]:
    """
    Get details of a specific task for the specified user.
    
    Args:
        user_id: ID of the user who owns the task
        task_id: ID of the task to retrieve
        
    Returns:
        Dictionary with the task details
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
        
        # Format task for response
        task_details = {
            "id": task.id,
            "user_id": task.user_id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }
        
        # Return success response
        return {
            "success": True,
            "task": task_details,
            "message": f"Retrieved task '{task.title}' for user {user_id}"
        }
    except Exception as e:
        return {"error": f"Failed to get task: {str(e)}"}
    finally:
        db.close()