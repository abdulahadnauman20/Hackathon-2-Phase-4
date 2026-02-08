"""Cohere client initialization for the AI Todo Assistant"""
import os
import cohere
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Cohere client
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
if not COHERE_API_KEY:
    raise ValueError("COHERE_API_KEY environment variable is not set")

cohere_client = cohere.Client(api_key=COHERE_API_KEY)