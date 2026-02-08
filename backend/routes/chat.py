"""
Chat endpoint for the Cohere AI Todo Assistant
"""
from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any, List
from pydantic import BaseModel
from sqlmodel import Session, select, func
import json

from models.conversation import Conversation, Message, ConversationCreate
from models import User
from db import get_db
from auth import get_current_user_id
from agent_runner import run_agent
from agents.orchestrator import route_to_agent


class ChatRequest(BaseModel):
    message: str
    conversation_id: int = None  # Optional, if provided, continue existing conversation


class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: List[Dict[str, Any]] = []


router = APIRouter(prefix="/api")


@router.post("/{user_id}/chat", response_model=ChatResponse)
async def chat(
    user_id: int,
    request: ChatRequest,
    current_user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    """
    Main chat endpoint for the AI assistant.
    
    Args:
        user_id: ID of the user making the request (must match authenticated user)
        request: Chat request containing the message and optional conversation_id
        current_user_id: ID of the authenticated user (from JWT)
        db: Database session
        
    Returns:
        ChatResponse with conversation_id, response, and any tool calls made
    """
    # Verify that the user_id in the path matches the authenticated user
    if user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this user's data")
    
    # Verify user exists
    user = db.exec(select(User).where(User.id == user_id)).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Get or create conversation
    conversation = None
    if request.conversation_id:
        # Try to get existing conversation
        conversation = db.exec(
            select(Conversation)
            .where(Conversation.id == request.conversation_id)
            .where(Conversation.user_id == user_id)
        ).first()
        
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
    else:
        # Create new conversation
        conversation = Conversation(
            title=request.message[:50] + "..." if len(request.message) > 50 else request.message,
            user_id=user_id
        )
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
    
    # Save user message to conversation
    user_message = Message(
        role="user",
        content=request.message,
        conversation_id=conversation.id
    )
    db.add(user_message)
    db.commit()
    
    # Load conversation history
    conversation_history = db.exec(
        select(Message)
        .where(Message.conversation_id == conversation.id)
        .order_by(Message.timestamp)
    ).all()
    
    # Format messages for the agent
    messages = []
    for msg in conversation_history:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })
    
    # Run the agent to get a response
    agent_response = run_agent(messages, user_id)
    
    # Save assistant response to conversation
    assistant_message = Message(
        role="assistant",
        content=agent_response.get("response", ""),
        conversation_id=conversation.id
    )
    db.add(assistant_message)
    db.commit()
    
    # Update conversation timestamp
    conversation.updated_at = func.now()  # type: ignore
    db.add(conversation)
    db.commit()
    
    # Return the response
    return ChatResponse(
        conversation_id=conversation.id,
        response=agent_response.get("response", ""),
        tool_calls=agent_response.get("tool_calls", [])
    )