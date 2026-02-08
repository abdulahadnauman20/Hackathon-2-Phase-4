"""User Profile Agent for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from .cohere_client import cohere_client
from ..tools import get_user_profile


class UserProfileAgent:
    """Agent responsible for retrieving and providing user profile information."""
    
    def __init__(self):
        self.instructions = """
        You are a User Profile Assistant. Your role is to help users access their profile information.
        You can retrieve user details like name, email, and account status.
        Always respect user privacy and only provide information that is appropriate to share.
        """
    
    def process_request(self, user_message: str, user_id: int) -> Dict[str, Any]:
        """
        Process a user request related to profile information.
        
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
        
        Respond appropriately, using tools as needed to retrieve the user's profile information.
        """
        
        try:
            # Use Cohere to process the request
            response = cohere_client.chat(
                message=full_message,
                model="command-r-plus",
                tools=[
                    {
                        "name": "get_user_profile",
                        "description": "Get user profile information",
                        "parameter_definitions": {
                            "user_id": {"type": "int", "required": True, "description": "ID of the user"}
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
            return {"error": f"User profile agent failed: {str(e)}"}