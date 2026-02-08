"""Agent runner to mimic OpenAI-style agent run using Cohere API"""
import json
from typing import List, Dict, Any
from cohere.types import ToolCall
from .cohere_client import cohere_client
from .tools import (
    add_task,
    complete_task,
    delete_task,
    update_task,
    list_tasks,
    get_task,
    get_user_profile,
    summarize_conversation
)


# Define all available tools
AVAILABLE_TOOLS = [
    {
        "name": "add_task",
        "description": "Add a new task for the user",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
            "title": {"type": "string", "required": True, "description": "Title of the task"},
            "description": {"type": "string", "required": False, "description": "Description of the task"}
        }
    },
    {
        "name": "complete_task",
        "description": "Mark a task as completed",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
            "task_id": {"type": "int", "required": True, "description": "ID of the task to complete"}
        }
    },
    {
        "name": "delete_task",
        "description": "Delete a task",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
            "task_id": {"type": "int", "required": True, "description": "ID of the task to delete"}
        }
    },
    {
        "name": "update_task",
        "description": "Update an existing task",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
            "task_id": {"type": "int", "required": True, "description": "ID of the task to update"},
            "title": {"type": "string", "required": False, "description": "New title of the task"},
            "description": {"type": "string", "required": False, "description": "New description of the task"},
            "completed": {"type": "boolean", "required": False, "description": "Whether the task is completed"}
        }
    },
    {
        "name": "list_tasks",
        "description": "List all tasks for a user",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"}
        }
    },
    {
        "name": "get_task",
        "description": "Get details of a specific task",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
            "task_id": {"type": "int", "required": True, "description": "ID of the task to retrieve"}
        }
    },
    {
        "name": "get_user_profile",
        "description": "Get user profile information",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"}
        }
    },
    {
        "name": "summarize_conversation",
        "description": "Summarize a conversation",
        "parameter_definitions": {
            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
            "conversation_id": {"type": "int", "required": True, "description": "ID of the conversation to summarize"}
        }
    }
]


def run_agent(
    messages: List[Dict[str, str]], 
    user_id: int,
    max_steps: int = 5
) -> Dict[str, Any]:
    """
    Run the agent with the given messages and user context.
    
    Args:
        messages: List of message dictionaries with 'role' and 'content'
        user_id: ID of the user interacting with the agent
        max_steps: Maximum number of steps to execute (to prevent infinite loops)
        
    Returns:
        Dictionary with the final response and any tool calls made
    """
    # Add user_id to all tool calls
    for tool in AVAILABLE_TOOLS:
        # Ensure user_id is available in the tool context
        pass
    
    # Prepare the chat history
    chat_history = []
    for msg in messages:
        chat_history.append({
            "role": "USER" if msg["role"] == "user" else "CHATBOT",
            "message": msg["content"]
        })
    
    # Execute the agent loop
    step_count = 0
    response = None
    tool_calls_made = []
    
    while step_count < max_steps:
        # Call Cohere's chat endpoint with tools
        result = cohere_client.chat(
            message=messages[-1]["content"],  # Last user message
            chat_history=chat_history[:-1],  # All previous messages except the last one
            tools=AVAILABLE_TOOLS,
            model="command-r-plus"  # Using a capable model
        )
        
        # Check if the model wants to call any tools
        if hasattr(result, 'tool_calls') and result.tool_calls:
            # Process each tool call
            for tool_call in result.tool_calls:
                tool_name = tool_call.name
                tool_parameters = tool_call.parameters
                
                # Add user_id to parameters if not present
                if 'user_id' not in tool_parameters:
                    tool_parameters['user_id'] = user_id
                
                # Execute the tool
                tool_result = execute_tool(tool_name, tool_parameters)
                
                # Add the tool result to the chat history
                chat_history.append({
                    "role": "TOOL",
                    "name": tool_name,
                    "outputs": [tool_result]
                })
                
                # Add to the list of tool calls made
                tool_calls_made.append({
                    "name": tool_name,
                    "parameters": tool_parameters,
                    "result": tool_result
                })
            
            # Update messages for the next iteration
            messages.append({"role": "assistant", "content": f"Called tools: {[tc['name'] for tc in tool_calls_made]}"})
        else:
            # No more tools to call, return the final response
            response = {
                "response": result.text,
                "tool_calls": tool_calls_made
            }
            break
        
        step_count += 1
    
    # If we reached max steps without finishing, return what we have
    if step_count >= max_steps and response is None:
        response = {
            "response": "I've reached the maximum number of steps. Could you please rephrase or ask a more specific question?",
            "tool_calls": tool_calls_made
        }
    
    return response


def execute_tool(tool_name: str, parameters: Dict[str, Any]) -> Any:
    """Execute a specific tool with the given parameters."""
    # Map tool names to actual functions
    tool_functions = {
        "add_task": add_task.add_task,
        "complete_task": complete_task.complete_task,
        "delete_task": delete_task.delete_task,
        "update_task": update_task.update_task,
        "list_tasks": list_tasks.list_tasks,
        "get_task": get_task.get_task,
        "get_user_profile": get_user_profile.get_user_profile,
        "summarize_conversation": summarize_conversation.summarize_conversation
    }
    
    if tool_name not in tool_functions:
        return {"error": f"Unknown tool: {tool_name}"}
    
    try:
        # Execute the tool function
        func = tool_functions[tool_name]
        return func(**parameters)
    except Exception as e:
        return {"error": f"Error executing tool {tool_name}: {str(e)}"}