# Backend Development Guidelines for AI Todo Chatbot

## Overview
This document provides guidelines for implementing the backend components of the AI Todo Chatbot integration. It covers the Cohere integration, agent runner, tool calling, and other backend-specific considerations for Phase III.

## Architecture Overview
The backend consists of:
- FastAPI application with additional chat endpoints
- Cohere API integration for AI processing
- Multi-agent system implementation
- MCP-style tools for task operations
- Updated database models for conversation history

## Cohere Integration

### Setup
- Install the Cohere Python SDK: `pip install cohere`
- Store the Cohere API key in the environment variable `COHERE_API_KEY`
- Initialize the Cohere client in a centralized module

### Client Initialization
```python
import cohere
import os

co = cohere.Client(os.getenv("COHERE_API_KEY"))
```

### Tool Calling with Cohere
- Use the `cohere.chat()` method with the `tools` parameter to enable function calling
- Define tools as dictionaries following Cohere's tool schema
- Handle tool calls in the response and execute corresponding backend functions
- Return tool results to Cohere to generate final response

### Example Tool Definition
```python
tools = [
    {
        "name": "add_task",
        "description": "Add a new task for the user",
        "parameter_definitions": {
            "title": {
                "type": "str",
                "description": "The title of the task",
                "required": True
            },
            "description": {
                "type": "str",
                "description": "The description of the task",
                "required": False
            }
        }
    }
]
```

## Multi-Agent Implementation

### Agent Runner
- Implement an agent runner that manages the orchestration of different agents
- The runner should accept user input and route to appropriate agents
- Handle agent handoffs and maintain conversation context
- Implement retry logic for failed agent operations

### Agent Structure
Each agent should be implemented as a separate class or module with:
- A clear responsibility and defined interface
- Methods for processing requests and generating responses
- Proper error handling and logging
- Integration with the tool calling system

### Orchestrator Implementation
- Implement the Orchestrator as the main entry point for the agent system
- Analyze user input to determine intent
- Route requests to appropriate specialized agents
- Aggregate responses and format for user delivery
- Manage conversation state and context

## MCP-Style Tools Implementation

### Tool Registration
- Register all 8 MCP tools (add_task, list_tasks, complete_task, delete_task, update_task, find_task_by_title, get_user_info, summarize_conversation)
- Each tool should be implemented as a separate function with proper validation
- Tools should follow the specifications in @specs/tools/mcp-tools.md

### Tool Execution
- Implement a tool executor that can safely call registered tools
- Validate parameters before executing tools
- Handle errors gracefully and return appropriate responses
- Ensure all tools enforce user ownership and authentication

### Example Tool Implementation
```python
def add_task(user_id: str, title: str, description: str = None):
    """
    Add a new task for the specified user
    """
    # Validate inputs
    if not title or len(title) > 200:
        raise ValueError("Title is required and must be 200 characters or less")
    
    # Create task in database
    task = Task(
        user_id=user_id,
        title=title,
        description=description or "",
        completed=False
    )
    
    db_session.add(task)
    db_session.commit()
    
    return {
        "task_id": task.id,
        "status": "created",
        "title": task.title
    }
```

## Database Updates

### New Models
- Implement Conversation model with fields: id, user_id, created_at, updated_at
- Implement Message model with fields: id, conversation_id, role, content, created_at
- Add proper relationships and indexes as specified in @specs/database/chat-schema.md

### Session Management
- Update database session handling to support new models
- Ensure proper transaction management for conversation operations
- Implement connection pooling for optimal performance

## Authentication & Security

### JWT Verification
- Continue using the existing Better Auth JWT verification
- Ensure all new endpoints validate user authentication
- Verify that user_id in JWT matches user_id in request parameters
- Return 401/403 for unauthorized access attempts

### Ownership Enforcement
- All operations must verify that users can only access their own data
- Implement middleware or decorators to enforce ownership checks
- Validate user_id matches between JWT and request parameters

## API Endpoints

### Chat Endpoint Implementation
- Implement POST /api/{user_id}/chat endpoint as specified in @specs/api/chat-endpoint.md
- Validate authentication and user_id matching
- Handle conversation history retrieval and storage
- Integrate with the agent system and tool calling
- Format responses according to the specification

### Error Handling
- Implement proper error responses for all possible failure scenarios
- Log errors appropriately for debugging
- Return user-friendly error messages without exposing internal details

## Testing Strategy

### Unit Tests
- Write unit tests for each MCP tool function
- Test agent logic independently
- Test Cohere integration with mocked responses
- Test authentication and authorization logic

### Integration Tests
- Test the complete chat flow from request to response
- Test conversation history persistence
- Test multi-agent coordination
- Test error handling end-to-end

### Security Tests
- Test authentication bypass attempts
- Test data access controls
- Test injection vulnerabilities
- Test rate limiting implementation

## Performance Considerations

### Caching
- Implement caching for frequently accessed data
- Cache Cohere API responses where appropriate
- Use Redis or similar for distributed caching if needed

### Rate Limiting
- Implement rate limiting on the chat endpoint
- Use a sliding window algorithm for fair rate limiting
- Store rate limit counters in Redis or similar

### Monitoring
- Add logging for all major operations
- Monitor API response times
- Track error rates and types
- Monitor Cohere API usage

## Deployment Considerations

### Environment Variables
- Ensure COHERE_API_KEY is properly set in production
- Verify all other environment variables are configured
- Use different API keys for different environments

### Scaling
- Design the system to scale horizontally
- Use load balancer for multiple backend instances
- Ensure sessionless design for proper scaling

## Error Handling Best Practices

### Logging
- Log all errors with appropriate severity levels
- Include request IDs for tracing
- Never log sensitive information like API keys or user data
- Use structured logging for easier analysis

### Recovery
- Implement retry logic for transient failures
- Provide graceful degradation when possible
- Have fallback mechanisms for critical failures
- Monitor and alert on error rates

## Code Organization

### Directory Structure
```
backend/
├── cohere_client.py      # Cohere API client wrapper
├── agents/               # Multi-agent system implementation
│   ├── __init__.py
│   ├── orchestrator.py
│   ├── task_manager.py
│   ├── user_profile.py
│   └── memory_summarizer.py
├── tools/                # MCP-style tools implementation
│   ├── __init__.py
│   ├── task_operations.py
│   ├── user_operations.py
│   └── utils.py
├── models.py             # Updated database models
├── routes/
│   ├── __init__.py
│   ├── chat.py           # Chat endpoint implementation
│   └── ...               # Other routes
├── main.py               # Application entry point
└── db.py                 # Database session management
```

### Naming Conventions
- Use descriptive names for functions and variables
- Follow Python naming conventions (snake_case for functions/variables)
- Use consistent terminology across the codebase
- Prefix internal functions with underscore

## Documentation
- Document all public interfaces with docstrings
- Update README with new setup instructions
- Document the new API endpoints
- Provide examples of usage