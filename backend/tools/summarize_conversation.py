"""MCP Tool: Summarize Conversation for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from sqlmodel import Session, select
from models.conversation import Conversation, Message
from db import get_db


def summarize_conversation(user_id: int, conversation_id: int) -> Dict[str, Any]:
    """
    Summarize a conversation for the specified user.
    
    Args:
        user_id: ID of the user who owns the conversation
        conversation_id: ID of the conversation to summarize
        
    Returns:
        Dictionary with the conversation summary
    """
    # Get database session
    db_gen = get_db()
    db: Session = next(db_gen)
    
    try:
        # Find the conversation belonging to the user
        conversation = db.exec(
            select(Conversation)
            .where(Conversation.id == conversation_id)
            .where(Conversation.user_id == user_id)
        ).first()
        
        if not conversation:
            return {"error": f"Conversation with ID {conversation_id} not found for user {user_id}"}
        
        # Get all messages in the conversation
        messages = db.exec(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.timestamp)
        ).all()
        
        # Format conversation for summary
        message_list = []
        for message in messages:
            message_list.append({
                "role": message.role,
                "content": message.content,
                "timestamp": message.timestamp.isoformat()
            })
        
        # Create a simple summary (in a real implementation, this could use AI to generate a summary)
        summary_text = f"This conversation contains {len(message_list)} messages between the user and assistant."
        
        # Return success response
        return {
            "success": True,
            "summary": summary_text,
            "conversation_id": conversation.id,
            "title": conversation.title,
            "message_count": len(message_list),
            "messages": message_list,
            "message": f"Summarized conversation '{conversation.title}' for user {user_id}"
        }
    except Exception as e:
        return {"error": f"Failed to summarize conversation: {str(e)}"}
    finally:
        db.close()