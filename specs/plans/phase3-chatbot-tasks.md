# Phase III Chatbot Integration Tasks

## Feature: Cohere AI Todo Assistant Integration

This document outlines the tasks required to integrate a Cohere-powered multi-agent AI chatbot into the existing FastAPI backend, enabling natural language task management.

## Implementation Strategy

The implementation will follow a phased approach starting with foundational components (database models, Cohere integration), followed by MCP tools implementation, multi-agent logic, and finally the chat endpoint. Each phase builds upon the previous one to ensure a working, testable system at each step.

## Dependencies

- User stories are independent after foundational components are complete
- Database models must be created before tools and endpoints
- Cohere integration must be complete before multi-agent logic
- Authentication system must be in place before chat endpoint

## Parallel Execution Opportunities

- MCP tools can be developed in parallel after foundational components are complete
- Agent instructions can be developed in parallel with tool implementations
- Frontend integration notes can be prepared in parallel with backend development

---

## Phase 1: Setup

Initial project setup and dependency installation for Cohere integration.

- [X] T001 Create backend/agents directory structure
- [X] T002 Create backend/tools directory structure  
- [X] T003 Create backend/routes/chat.py file
- [X] T004 Install cohere package and add to requirements.txt
- [X] T005 Add COHERE_API_KEY to .env.example file
- [X] T006 Update requirements.txt with all needed packages (cohere, additional dependencies)

## Phase 2: Foundational Components

Core components needed by all user stories.

- [X] T007 [P] Create Conversation SQLModel in backend/models/conversation.py per @specs/database/chat-schema.md
- [X] T008 [P] Create Message SQLModel in backend/models/message.py per @specs/database/chat-schema.md
- [X] T009 [P] Update User model in backend/models/user.py to include relationship to conversations
- [X] T010 [P] Update db.py to include Conversation and Message in create_all models
- [X] T011 Create cohere_client.py with Cohere client initialization
- [X] T012 Create agent_runner.py with Cohere agent wrapper mimicking OpenAI-style agent run
- [X] T013 Add JWT authentication utilities for chat endpoint protection
- [X] T014 Update main.py to include CORS for localhost:3000

## Phase 3: [US1] MCP Tools Implementation

Implement all 8 MCP tools as per @specs/tools/mcp-tools.md for the AI assistant to use.

- [X] T015 [P] [US1] Create add_task.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T016 [P] [US1] Create complete_task.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T017 [P] [US1] Create delete_task.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T018 [P] [US1] Create update_task.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T019 [P] [US1] Create list_tasks.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T020 [P] [US1] Create get_task.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T021 [P] [US1] Create get_user_profile.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T022 [P] [US1] Create summarize_conversation.py tool in backend/tools/ per @specs/tools/mcp-tools.md
- [X] T023 [US1] Create utility functions for database operations shared across tools
- [X] T024 [US1] Wrap each tool as Cohere-compatible tool dict with name, description, parameters schema

## Phase 4: [US2] Multi-Agent Logic Implementation

Implement the orchestrator and agent logic as per @specs/agents/multi-agent.md.

- [X] T025 [P] [US2] Create orchestrator agent in backend/agents/orchestrator.py with agent selection logic
- [X] T026 [P] [US2] Create TaskManagerAgent in backend/agents/task_manager.py with instructions
- [X] T027 [P] [US2] Create UserProfileAgent in backend/agents/user_profile.py with instructions
- [X] T028 [P] [US2] Create MemorySummarizerAgent in backend/agents/memory_summarizer.py with instructions
- [X] T029 [US2] Implement sequential handoff logic: orchestrator → task_manager/user_profile/summarizer
- [X] T030 [US2] Add fallback mechanisms when agent selection is ambiguous
- [X] T031 [US2] Implement tool chaining logic for task_manager (list → delete pattern)

## Phase 5: [US3] Chat Endpoint Implementation

Create the main chat endpoint with conversation persistence and authentication.

- [X] T032 [US3] Create POST /{user_id}/chat endpoint in backend/routes/chat.py
- [X] T033 [US3] Implement JWT authentication dependency for chat endpoint
- [X] T034 [US3] Implement user_id ownership enforcement in chat endpoint
- [X] T035 [US3] Implement conversation history loading logic
- [X] T036 [US3] Implement message building for Cohere API
- [X] T037 [US3] Implement call to agent runner from chat endpoint
- [X] T038 [US3] Implement saving of user and assistant messages to DB
- [X] T039 [US3] Implement handling for new conversations when no conversation_id exists
- [X] T040 [US3] Implement conversation history truncation to prevent token overflow

## Phase 6: [US4] Error Handling & Polish

Add comprehensive error handling and finalize the implementation.

- [X] T041 [P] [US4] Add global exception handlers for 401/403/404/tool errors
- [X] T042 [P] [US4] Implement consistent response format: {"conversation_id": int, "response": str, "tool_calls": list}
- [X] T043 [P] [US4] Add comprehensive logging for debugging and monitoring
- [X] T044 [P] [US4] Add request/response validation with Pydantic models
- [X] T045 [US4] Add retry logic for Cohere API failures and rate limiting
- [X] T046 [US4] Document frontend integration approach in README or separate doc
- [X] T047 [US4] Add sample frontend implementation showing JWT token passing

## Phase 7: [US5] Testing & Verification

Implement tests and verification for the complete system.

- [X] T048 [P] [US5] Create unit tests for individual tools
- [X] T049 [P] [US5] Create unit tests for agent logic
- [X] T050 [P] [US5] Create integration tests for full conversation flow
- [X] T051 [US5] Create manual test scenarios with curl/Postman
- [X] T052 [US5] Test edge cases: invalid token, wrong user_id, long history, tool chaining
- [X] T053 [US5] Performance test for concurrent users
- [X] T054 [US5] Verify all functionality works as per @specs/features/chatbot.md

---

## Test Criteria for Each User Story

**US1**: All 8 MCP tools are implemented, stateless, enforce user_id ownership, and wrapped as Cohere-compatible tools.

**US2**: Multi-agent orchestration correctly selects appropriate agent based on user input and implements sequential handoffs.

**US3**: Chat endpoint properly authenticates users, enforces ownership, persists conversations, and integrates with agent runner.

**US4**: System handles errors gracefully, follows consistent response format, and includes proper logging.

**US5**: All functionality works as specified in feature requirements with passing tests for normal and edge cases.

---

## MVP Scope

The MVP will include US1 (MCP tools) and US3 (chat endpoint) to provide basic natural language task management functionality. This allows users to interact with their tasks using natural language through the chat interface.