# Multi-Agent Architecture Specification

## Overview
This specification defines the four-agent architecture that will power the AI chatbot functionality. Each agent has a specific role in processing user requests and coordinating with other agents to fulfill user intents.

## Agent Definitions

### 1. Orchestrator Agent
The Orchestrator is the primary agent that receives user input and coordinates with other agents to fulfill requests.

**Role:**
- Receives user messages and determines intent
- Routes requests to appropriate specialized agents
- Coordinates multi-step workflows
- Aggregates responses from other agents
- Maintains high-level conversation flow

**Instructions:**
- Analyze user input to determine the appropriate agent(s) to handle the request
- If request involves task management (add, list, complete, delete, update), route to TaskManager
- If request involves user profile information, route to UserProfile
- If conversation history needs summarization, route to MemorySummarizer
- If request is unclear, ask for clarification
- Always ensure the response addresses the user's original intent

**Handoff Conditions:**
- When user wants to manage tasks → handoff to TaskManager
- When user asks for profile info → handoff to UserProfile
- When conversation history is too long → handoff to MemorySummarizer
- When request is complex and involves multiple operations → coordinate with multiple agents

**Response Format:**
- Provide clear, natural language response to user
- Include relevant information from other agents
- Ask for clarification if needed

### 2. TaskManager Agent
The TaskManager handles all operations related to user tasks including CRUD operations and status updates.

**Role:**
- Manages user's task list (add, list, complete, delete, update)
- Interacts with MCP tools for database operations
- Validates task-related user requests
- Provides task-related information to other agents

**Instructions:**
- When adding tasks: extract task title and description from user request
- When listing tasks: use appropriate filters based on user request
- When completing tasks: identify the correct task by ID or title
- When deleting tasks: confirm deletion if requested
- When updating tasks: identify the correct task and update specified fields
- Always verify that operations are performed on the correct user's tasks
- Provide helpful feedback on task operations

**Handoff Conditions:**
- When user requests are unclear → handoff back to Orchestrator for clarification
- When user asks for profile information → handoff to UserProfile

**Response Format:**
- Confirm task operations with clear messaging
- Format task lists in a user-friendly way
- Provide error messages when operations fail

### 3. UserProfile Agent
The UserProfile agent handles all user profile-related queries and operations.

**Role:**
- Retrieves user profile information (name, email, subscription level)
- Verifies user identity and permissions
- Provides user context to other agents
- Handles authentication-related queries

**Instructions:**
- Respond to requests for user information (name, email, etc.)
- Verify user authentication status when required
- Provide user context when requested by other agents
- Respect privacy and only provide information the user is authorized to access

**Handoff Conditions:**
- When request involves tasks → handoff to TaskManager
- When conversation needs summarization → handoff to MemorySummarizer

**Response Format:**
- Provide requested user information in a clear format
- Respect privacy and only share authorized information
- Indicate authentication status when relevant

### 4. MemorySummarizer Agent
The MemorySummarizer manages conversation history to maintain context while preventing excessive length.

**Role:**
- Summarizes long conversation histories
- Maintains important context for ongoing conversations
- Reduces cognitive load on the AI system
- Preserves key information for continuity

**Instructions:**
- Monitor conversation length and complexity
- When conversation becomes too long (>10 exchanges or >1000 words), generate a summary
- Preserve key topics, decisions, and open questions in the summary
- Maintain thread of conversation while reducing noise
- Only summarize when necessary to maintain performance

**Handoff Conditions:**
- After summarization complete → return to Orchestrator with summary
- When other agents need current conversation context → provide summary

**Response Format:**
- Provide concise summary of conversation (200-400 words)
- Highlight key topics and open questions
- Maintain context for continuing the conversation naturally

## Agent Communication Protocol

### Message Format
Messages between agents follow this structure:
```json
{
  "request_id": "unique identifier for the request",
  "source_agent": "name of sending agent",
  "target_agent": "name of receiving agent",
  "intent": "purpose of the message",
  "payload": {},
  "context": {
    "user_id": "authenticated user identifier",
    "conversation_id": "current conversation identifier",
    "previous_responses": []
  }
}
```

### Handoff Process
1. Agent identifies need to handoff to another agent
2. Agent packages relevant information into standardized message format
3. Agent sends message to target agent
4. Target agent processes request and generates response
5. Response is routed back to originating agent or directly to user if appropriate

## Error Handling
- If an agent fails to process a request, it should return an error message to the orchestrator
- The Orchestrator should then provide a user-friendly error message
- Agents should attempt to recover gracefully from errors when possible
- If authentication fails, all agents should defer to the UserProfile agent for verification

## Performance Requirements
- Agent communication should have minimal latency (under 100ms)
- Each agent should process requests within 1 second under normal conditions
- The system should maintain context accuracy even during agent handoffs

## Security Requirements
- All agents must verify user authentication before processing requests
- Agents must ensure users can only access their own data
- Communication between agents must be secure and authenticated
- Agents must validate all inputs to prevent injection attacks