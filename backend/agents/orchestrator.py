"""Orchestrator agent for the Cohere AI Todo Assistant"""
from typing import Dict, Any, List
from .cohere_client import cohere_client


def route_to_agent(user_message: str, user_context: Dict[str, Any] = None) -> str:
    """
    Determine which agent should handle the user's request.
    
    Args:
        user_message: The message from the user
        user_context: Additional context about the user (optional)
        
    Returns:
        String indicating which agent should handle the request
    """
    # Prepare the prompt for the orchestrator
    prompt = f"""
    You are an orchestrator that determines which specialized agent should handle a user's request.
    The available agents are:
    - task_manager: For managing tasks (adding, completing, deleting, updating, listing, getting)
    - user_profile: For retrieving user profile information
    - memory_summarizer: For summarizing conversations or memories
    
    Based on the user's message, determine which agent is most appropriate.
    
    User message: "{user_message}"
    
    Respond with only the agent name (task_manager, user_profile, or memory_summarizer).
    """
    
    try:
        # Use Cohere to determine the appropriate agent
        response = cohere_client.chat(
            message=prompt,
            model="command-r-plus",
            max_tokens=10,
            temperature=0.1
        )
        
        # Extract the agent name from the response
        agent_choice = response.text.strip().lower()
        
        # Validate the response to ensure it's one of our agents
        valid_agents = ['task_manager', 'user_profile', 'memory_summarizer']
        if agent_choice in valid_agents:
            return agent_choice
        else:
            # Default to task_manager if the response is unexpected
            return 'task_manager'
    except Exception as e:
        # If there's an error, default to task_manager
        print(f"Error in agent routing: {e}")
        return 'task_manager'


def execute_sequential_handoff(current_agent_response: Dict[str, Any], next_agent_prompt: str) -> Dict[str, Any]:
    """
    Execute a sequential handoff from one agent to another.
    
    Args:
        current_agent_response: Response from the current agent
        next_agent_prompt: Prompt for the next agent in the sequence
        
    Returns:
        Response from the next agent
    """
    try:
        # Use Cohere to generate a response with the next agent
        response = cohere_client.chat(
            message=next_agent_prompt,
            model="command-r-plus"
        )
        
        return {
            "response": response.text,
            "tool_calls": getattr(response, 'tool_calls', [])
        }
    except Exception as e:
        return {"error": f"Handoff failed: {str(e)}"}