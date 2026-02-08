"""Memory Summarizer Agent for the Cohere AI Todo Assistant"""
from typing import Dict, Any
from .cohere_client import cohere_client
from ..tools import summarize_conversation


class MemorySummarizerAgent:
    """Agent responsible for summarizing conversations and memories."""
    
    def __init__(self):
        self.instructions = """
        You are a Memory Summarization Assistant. Your role is to help users summarize 
        their conversations or other memory-related information.
        You can create concise, informative summaries of conversations.
        Always focus on the most important points and actions mentioned.
        """
    
    def process_request(self, user_message: str, user_id: int) -> Dict[str, Any]:
        """
        Process a user request related to memory summarization.
        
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
        
        Respond appropriately, using tools as needed to summarize conversations or memories.
        """
        
        try:
            # Use Cohere to process the request
            response = cohere_client.chat(
                message=full_message,
                model="command-r-plus",
                tools=[
                    {
                        "name": "summarize_conversation",
                        "description": "Summarize a conversation",
                        "parameter_definitions": {
                            "user_id": {"type": "int", "required": True, "description": "ID of the user"},
                            "conversation_id": {"type": "int", "required": True, "description": "ID of the conversation to summarize"}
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
            return {"error": f"Memory summarizer agent failed: {str(e)}"}