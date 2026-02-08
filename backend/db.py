from sqlmodel import create_engine, Session, SQLModel
from contextlib import contextmanager
import os
from dotenv import load_dotenv

# Import models to register them with SQLModel
from models import Task, User
from models.conversation import Conversation, Message

# Load environment variables
load_dotenv()

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

# Create all tables
def create_tables():
    SQLModel.metadata.create_all(engine)

# Session dependency
def get_db():
    with Session(engine) as session:
        yield session