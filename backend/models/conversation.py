"""Database models for the Cohere AI Todo Assistant"""
from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from pydantic import BaseModel


# User model (assuming it already exists with some basic fields)
class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    name: str


class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str
    is_active: bool = True
    
    # Relationship to conversations
    conversations: List["Conversation"] = Relationship(back_populates="user")


# Conversation model
class ConversationBase(SQLModel):
    title: str
    user_id: int = Field(foreign_key="user.id")


class Conversation(ConversationBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship fields
    user: User = Relationship(back_populates="conversations")
    messages: List["Message"] = Relationship(back_populates="conversation")


# Message model
class MessageBase(SQLModel):
    role: str  # 'user' or 'assistant'
    content: str
    conversation_id: int = Field(foreign_key="conversation.id")


class Message(MessageBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship field
    conversation: Conversation = Relationship(back_populates="messages")


# Request/Response models
class ConversationCreate(ConversationBase):
    pass


class MessageCreate(MessageBase):
    pass


class ConversationRead(ConversationBase):
    id: int
    created_at: datetime
    updated_at: datetime
    messages: List[MessageBase] = []


class MessageRead(MessageBase):
    id: int
    timestamp: datetime