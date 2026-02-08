"""MCP Tool: Get User Profile for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from sqlmodel import Session, select
from models import User
from db import get_db


def get_user_profile(user_id: int) -> Dict[str, Any]:
    """
    Get user profile information for the specified user.
    
    Args:
        user_id: ID of the user whose profile to retrieve
        
    Returns:
        Dictionary with the user profile information
    """
    # Get database session
    db_gen = get_db()
    db: Session = next(db_gen)
    
    try:
        # Find the user
        user = db.exec(
            select(User).where(User.id == user_id)
        ).first()
        
        if not user:
            return {"error": f"User with ID {user_id} not found"}
        
        # Format user profile for response
        profile = {
            "id": user.id,
            "email": user.email,
            "name": user.name,
            "is_active": user.is_active
        }
        
        # Return success response
        return {
            "success": True,
            "profile": profile,
            "message": f"Retrieved profile for user {user.name}"
        }
    except Exception as e:
        return {"error": f"Failed to get user profile: {str(e)}"}
    finally:
        db.close()