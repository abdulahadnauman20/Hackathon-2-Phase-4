# MCP Tools Specification

## Overview
This specification defines the 8 MCP-style tools that will be available to the AI agents for performing operations on the Todo application. These tools will be called by the Cohere AI system when processing user requests.

## Tool Definitions

### 1. add_task
Adds a new task to the user's task list.

**Parameters:**
- `title` (string, required): The title of the task (1-200 characters)
- `description` (string, optional): Detailed description of the task (max 1000 characters)

**Returns:**
- `task_id` (integer): The ID of the newly created task
- `status` (string): "created"
- `title` (string): The title of the created task

**Example Request:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, fruits"
}
```

**Example Response:**
```json
{
  "task_id": 123,
  "status": "created",
  "title": "Buy groceries"
}
```

**Error Cases:**
- If title is missing or empty: Return error message requesting a title
- If title exceeds 200 characters: Return error message about length limit
- If database error occurs: Return error message about failure

### 2. list_tasks
Retrieves the user's tasks with optional status filtering.

**Parameters:**
- `status` (string, optional): Filter tasks by status ("all", "pending", "completed"); defaults to "all"

**Returns:**
- Array of task objects with id, title, completed status, and description
- If no tasks exist: Return empty array

**Example Request:**
```json
{
  "status": "pending"
}
```

**Example Response:**
```json
[
  {
    "id": 123,
    "title": "Buy groceries",
    "completed": false,
    "description": "Milk, bread, eggs, fruits"
  },
  {
    "id": 124,
    "title": "Walk the dog",
    "completed": false,
    "description": ""
  }
]
```

### 3. complete_task
Marks a task as completed or toggles its completion status.

**Parameters:**
- `task_id` (integer, required): The ID of the task to mark as complete
- `title` (string, optional): Title of the task if ID is not provided

**Returns:**
- `task_id` (integer): The ID of the task that was updated
- `status` (string): "completed" or "pending" depending on new status
- `title` (string): The title of the task

**Example Request:**
```json
{
  "task_id": 123
}
```

**Example Response:**
```json
{
  "task_id": 123,
  "status": "completed",
  "title": "Buy groceries"
}
```

**Error Cases:**
- If task not found: Return error message indicating task not found
- If task already completed: Return appropriate message

### 4. delete_task
Removes a task from the user's list.

**Parameters:**
- `task_id` (integer, required): The ID of the task to delete
- `title` (string, optional): Title of the task if ID is not provided

**Returns:**
- `task_id` (integer): The ID of the deleted task
- `status` (string): "deleted"
- `title` (string): The title of the deleted task

**Example Request:**
```json
{
  "task_id": 123
}
```

**Example Response:**
```json
{
  "task_id": 123,
  "status": "deleted",
  "title": "Buy groceries"
}
```

**Error Cases:**
- If task not found: Return error message indicating task not found

### 5. update_task
Changes the title or description of an existing task.

**Parameters:**
- `task_id` (integer, required): The ID of the task to update
- `title` (string, optional): New title for the task (if provided)
- `description` (string, optional): New description for the task (if provided)

**Returns:**
- `task_id` (integer): The ID of the updated task
- `status` (string): "updated"
- `title` (string): The new title of the task

**Example Request:**
```json
{
  "task_id": 123,
  "title": "Buy weekly groceries"
}
```

**Example Response:**
```json
{
  "task_id": 123,
  "status": "updated",
  "title": "Buy weekly groceries"
}
```

**Error Cases:**
- If neither title nor description provided: Return error message about needing at least one field
- If task not found: Return error message indicating task not found

### 6. find_task_by_title
Searches for tasks by title when ID is unknown (internal helper).

**Parameters:**
- `title` (string, required): The title to search for (partial match)

**Returns:**
- Array of task objects with id, title, and completed status
- If no tasks match: Return empty array

**Example Request:**
```json
{
  "title": "groceries"
}
```

**Example Response:**
```json
[
  {
    "id": 123,
    "title": "Buy groceries",
    "completed": false
  }
]
```

### 7. get_user_info
Retrieves the user's profile information.

**Parameters:**
- None required

**Returns:**
- `name` (string): The user's name
- `email` (string): The user's email address
- `subscription_level` (string, optional): The user's subscription level if available

**Example Response:**
```json
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "subscription_level": "premium"
}
```

**Error Cases:**
- If user not found: Return error message indicating user not found

### 8. summarize_conversation
Summarizes long chat history for context management (internal helper).

**Parameters:**
- None required

**Returns:**
- `summary` (string): A concise summary of the conversation (200-400 words)
- `key_topics` (array): List of main topics discussed
- `open_questions` (array): List of unresolved questions or tasks

**Example Response:**
```json
{
  "summary": "User asked to add a task to buy groceries and later marked it as complete...",
  "key_topics": ["task management", "grocery shopping"],
  "open_questions": []
}
```

## Common Error Handling
- All tools must validate that the requesting user has permission to perform the operation
- All tools must return appropriate error messages when operations fail
- All tools must ensure data integrity and prevent unauthorized access to other users' data

## Security Requirements
- Each tool must verify that the authenticated user owns the resources being accessed
- Tools must prevent access to other users' tasks or information
- Tools must validate all input parameters to prevent injection attacks

## Performance Requirements
- Each tool should respond within 1 second under normal conditions
- Tools should handle database connection failures gracefully
- Tools should implement appropriate caching where beneficial