from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
from db import engine, create_tables
from sqlmodel import SQLModel
from routes.tasks import router as tasks_router
from routes.chat import router as chat_router
import logging

# Load environment variables
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    create_tables()
    yield
    # Shutdown (if needed)

# Initialize FastAPI app
app = FastAPI(lifespan=lifespan)

# Configure CORS
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers (tasks_router already has prefix="/api")
app.include_router(tasks_router)
app.include_router(chat_router)

@app.get("/")
def read_root():
    return {"message": "Todo Backend API is running!"}

# Global exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logging.error(f"Unexpected error: {exc}")
    
    # Check if this is a Cohere-related error
    if "cohere" in str(type(exc).__module__).lower() or "api" in str(exc).lower():
        logging.error(f"Cohere API error: {exc}")
        return JSONResponse(
            status_code=503,
            content={"detail": "External service temporarily unavailable"}
        )
    
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )