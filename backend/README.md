# Cohere AI Todo Assistant - Backend API

This backend provides a natural language interface to manage todo tasks using AI. The system uses Cohere's language models to understand user requests and perform appropriate actions on tasks.

## API Endpoints

### Chat Endpoint
- **POST** `/api/{user_id}/chat`
- Authenticate with JWT Bearer token in Authorization header
- Send a message to the AI assistant
- Optionally include a `conversation_id` to continue an existing conversation

#### Request Body
```json
{
  "message": "What tasks do I have?",
  "conversation_id": 123
}
```

#### Response
```json
{
  "conversation_id": 123,
  "response": "You have 3 tasks...",
  "tool_calls": [...]
}
```

## Frontend Integration

### Calling the Chat Endpoint
```javascript
const response = await fetch(`/api/${userId}/chat`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${jwtToken}`
  },
  body: JSON.stringify({
    message: 'Add a task to buy groceries',
    conversation_id: existingConversationId // optional
  })
});

const data = await response.json();
console.log(data.response);
```

### Authentication
- The backend uses JWT authentication
- Include the JWT token in the Authorization header as a Bearer token
- The user_id in the URL must match the user_id in the JWT token

## Features

- Natural language task management (add, complete, delete, update, list tasks)
- Persistent conversations
- User-specific data isolation
- Multi-agent architecture for different types of requests