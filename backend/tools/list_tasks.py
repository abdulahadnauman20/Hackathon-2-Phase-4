"""MCP Tool: List Tasks for the Cohere AI Todo Assistant"""
from typing import Dict, Any, List
from sqlmodel import Session, select
from models import Task, User
from db import get_db


def list_tasks(user_id: int) -> Dict[str, Any]:
    """
    List all tasks for the specified user.
    
    Args:
        user_id: ID of the user whose tasks to list
        
    Returns:
        Dictionary with the list of tasks
    """
    # Get database session
    db_gen = get_db()
    db: Session = next(db_gen)
    
    try:
        # Verify user exists
        user = db.exec(select(User).where(User.id == user_id)).first()
        if not user:
            return {"error": f"User with ID {user_id} not found"}
        
        # Get all tasks for the user
        tasks = db.exec(
            select(Task).where(Task.user_id == user_id)
        ).all()
        
        # Format tasks for response
        task_list = []
        for task in tasks:
            task_list.append({
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "created_at": task.created_at.isoformat(),
                "updated_at": task.updated_at.isoformat()
            })
        
        # Return success response
        return {
            "success": True,
            "tasks": task_list,
            "count": len(task_list),
            "message": f"Found {len(task_list)} tasks for user {user_id}"
        }
    except Exception as e:
        return {"error": f"Failed to list tasks: {str(e)}"}
    finally:
        db.close()