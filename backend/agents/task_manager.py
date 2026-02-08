"""Task Manager Agent for the Cohere AI Todo Assistant"""
from typing import Dict, Any, List
from .cohere_client import cohere_client
from ..tools import add_task, complete_task, delete_task, update_task, list_tasks, get_task


class TaskManagerAgent:
    """Agent responsible for managing user tasks."""
    
    def __init__(self):
        self.instructions = """
        You are a Task Management Assistant. Your role is to help users manage their tasks.
        You can add, complete, delete, update, list, and retrieve specific tasks.
        Always confirm actions with the user before making changes to their tasks.
        If a user wants to perform multiple operations, guide them through each step.
        """
    
    def process_request(self, user_message: str, user_id: int) -> Dict[str, Any]:
        """
        Process a user request related to task management.
        
        Args:
            user_message: The message from the user
            user_id: ID of the user making the request
            
        Returns:
            Dictionary with the agent's response and any tool calls made
        """
        # Prepare the message for the Cohere model
        full_message = f"""
        {self.instructions}
        
        User request: "{user_message}"
        User ID: {user_id}
        
        Respond appropriately, using tools as needed to manage the user's tasks.
        """
        
        try:
            # Use Cohere to process the request
            response = cohere_client.chat(
                message=full_message,
                model="command-r-plus",
                tools=[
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
                    }
                ]
            )
            
            # Return the response and any tool calls
            return {
                "response": response.text,
                "tool_calls": getattr(response, 'tool_calls', [])
            }
        except Exception as e:
            return {"error": f"Task manager agent failed: {str(e)}"}
    
    def chain_operations(self, operations: List[Dict[str, Any]], user_id: int) -> Dict[str, Any]:
        """
        Chain multiple task operations together.
        
        Args:
            operations: List of operations to perform
            user_id: ID of the user
            
        Returns:
            Dictionary with the results of all operations
        """
        results = []
        
        for op in operations:
            op_type = op.get("type")
            params = op.get("params", {})
            params["user_id"] = user_id  # Ensure user_id is included
            
            if op_type == "add":
                result = add_task.add_task(**params)
            elif op_type == "complete":
                result = complete_task.complete_task(**params)
            elif op_type == "delete":
                result = delete_task.delete_task(**params)
            elif op_type == "update":
                result = update_task.update_task(**params)
            elif op_type == "list":
                result = list_tasks.list_tasks(**params)
            elif op_type == "get":
                result = get_task.get_task(**params)
            else:
                result = {"error": f"Unknown operation type: {op_type}"}
            
            results.append(result)
        
        return {
            "success": True,
            "operation_results": results,
            "message": f"Completed {len(results)} chained operations"
        }