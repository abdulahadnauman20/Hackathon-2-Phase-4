<!-- SYNC IMPACT REPORT
Version change: 1.0.0 -> 1.1.0
Modified principles: Project Mission & Philosophy (expanded), Phase Boundary (updated), Technology & Versions (updated)
Added sections: Multi-Agent Architecture, MCP Tools (Skills), Database Schema Updates (Conversation/Message tables)
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ✅ updated
Follow-up TODOs: None
-->
# Todo App – Hackathon II – Phase III Constitution

## Core Principles

### Project Mission & Philosophy
We are enhancing the Phase II multi-user Todo full-stack web app (Next.js frontend + FastAPI backend + Neon PostgreSQL + Better Auth + JWT) by integrating an AI-powered chatbot for natural language task management. The chatbot uses Cohere API for generation and tool calling to ensure high-quality, reliable responses.

Phase III Goal (Basic Level):
- Integrate conversational AI for all task CRUD + toggle complete + user info queries
- Stateless architecture with DB-persisted conversations
- Use Cohere API key for all AI calls (generation, agents, tools)
- Adapt OpenAI Agents SDK-style code to Cohere's SDK (cohere-python) for agent-like behavior
- Spec-driven development with Claude Code + Spec-Kit Plus
- No manual coding – agentic workflow only

Core Values:
- Specs first, code second
- Security & ownership enforcement on every operation
- Stateless & scalable (DB for state)
- Friendly, natural language (Urdu/English mix)
- Cohere API for cost-effective, high-quality tool calling
- Judge-impressive: Clean multi-agent architecture, error handling, integration

### Strict Phase Boundary
ONLY IMPLEMENT PHASE III BASIC LEVEL IN EXISTING PHASE II APP

Allowed:
- ChatKit frontend embed for chat UI
- /api/{user_id}/chat endpoint in FastAPI
- MCP tools (8 skills) for tasks + user info + summary
- Multi-agent setup (4 agents) adapted to Cohere API
- DB models: Conversation + Message tables added
- Cohere API key for all AI (chat, tool calls)
- Natural language commands + confirmation + errors

NOT Allowed:
- Advanced AI (RAG, embeddings beyond basic)
- Real-time / websockets (stateless requests only)
- External APIs beyond Cohere
- Phase IV or beyond features

### Monorepo Structure – Holy Structure
Following the specified monorepo structure with designated folders for specs, frontend, backend, etc., and not deviating from this structure while adding Phase III elements.

hackathon-todo/
├── .spec-kit/              # Spec-Kit config
├── specs/                   # All specs (update for Phase III)
│   ├── features/
│   │   ├── task-crud.md     # Add AI section
│   │   └── chatbot.md       # New: agent behaviors, tools
│   ├── api/
│   │   └── mcp-tools.md     # New: 8 skills specs
│   ├── database/
│   │   └── schema.md        # Add Conversation/Message tables
│   └── ui/
│       └── chatbot.md       # ChatKit UI specs
├── CLAUDE.md                # Root (this file)
├── frontend/                # Next.js + ChatKit embed
│   ├── CLAUDE.md
│   ├── app/chat/            # New chat page with ChatKit
│   └── lib/cohere_client.ts # Cohere API client if needed
├── backend/                 # FastAPI + Cohere integration
│   ├── CLAUDE.md
│   ├── main.py              # Add chat router
│   ├── models.py            # Add Conversation/Message
│   ├── routes/chat.py       # /api/{user_id}/chat endpoint
│   ├── agents/              # Cohere-adapted agents (4)
│   ├── tools/               # MCP skills (8 functions)
│   ├── db.py                # Session for new tables
│   ├── cohere_client.py     # Cohere SDK wrapper
│   └── .env                 # Add COHERE_API_KEY
├── docker-compose.yml       # Update for Cohere env
└── README.md                # Add Cohere setup

### How to Read & Use Specs
Always follow this order:

1. Read root CLAUDE.md / sp.constitution.md first
2. Read the relevant feature spec   @specs/features/xxx.md
3. Read API contract                @specs/api/rest-endpoints.md
4. Read MCP tools spec              @specs/api/mcp-tools.md
5. Read database schema             @specs/database/schema.md
6. Read UI patterns                 @specs/ui/...
7. Read frontend guidelines         @frontend/CLAUDE.md
8. Read backend guidelines          @backend/CLAUDE.md
9. ONLY THEN write code

When user says: "implement @specs/features/chatbot.md"
→ You MUST read ALL the files listed above before touching code.

### Technology & Versions
Using the locked technology stack: Next.js 16+, TypeScript, Tailwind CSS, Better Auth for frontend; Python 3.11+, FastAPI, SQLModel, PyJWT or python-jose (for JWT verification) for backend; Neon Serverless PostgreSQL for database.

AI Integration:
- Cohere Python SDK (pip install cohere) – for chat, generation, tool calling
- Cohere API Key (env: COHERE_API_KEY)
- OpenAI ChatKit (for frontend chat UI)

Shared:
- BETTER_AUTH_SECRET (same value in frontend & backend .env)
- DATABASE_URL (Neon PostgreSQL connection)

### Authentication & Security Rules
Non-negotiable security rules: Frontend uses Better Auth issuing JWT on login, every API request must include Authorization: Bearer <jwt>, backend must verify JWT signature, compare extracted user_id with user_id from URL path, return 401/403 for unauthorized access, never return another user's tasks.

Additional for AI integration:
- Cohere API key must be securely stored in backend environment
- All MCP tools must validate user_id ownership before operations
- Chat endpoints must verify user identity before allowing conversation access
- Never expose Cohere API key to frontend

### Multi-Agent Architecture
4 Agents (adapted from OpenAI SDK to Cohere chat + tools):
- Orchestrator: Routes messages to appropriate agent
- TaskManager: Handles all task operations (add, list, complete, delete, update)
- UserProfile: Handles profile queries (get_user_info)
- MemorySummarizer: Compresses conversation history when too long

Use cohere.chat(model="command-r-plus", tools=tools_list) for tool calling simulation.

### MCP Tools (Skills)
8 Skills (tools) available to agents:
- add_task: Creates new task for user
- list_tasks: Shows user's tasks with optional status filter
- complete_task: Marks task as completed
- delete_task: Removes task from user's list
- update_task: Changes title or description of existing task
- find_task_by_title: Internal helper to search tasks by title
- get_user_info: Returns user's profile information
- summarize_conversation: Internal helper to compress memory

All tools are stateless and interact with the database, enforcing user ownership.

### API Contract
Method   | Endpoint                        | Description
---------|---------------------------------|--------------------------------------
GET      | /api/{user_id}/tasks            | List my tasks
POST     | /api/{user_id}/tasks            | Create task
GET      | /api/{user_id}/tasks/{id}       | Get one task
PUT      | /api/{user_id}/tasks/{id}       | Update task
DELETE   | /api/{user_id}/tasks/{id}       | Delete task
PATCH    | /api/{user_id}/tasks/{id}/complete | Toggle complete
POST     | /api/{user_id}/chat             | Chat with AI assistant

Chat endpoint request body:
{
  "message": "string",
  "conversation_id": "integer (optional)"
}

Chat endpoint response:
{
  "response": "string",
  "conversation_id": "integer"
}

### Database Schema
users table → managed by Better Auth
- id: string (uuid or similar)
- email: string
- ...

tasks table (we define):
- id: integer (pk, autoincrement)
- user_id: string (foreign key → users.id)
- title: string (not null, 1–200 chars)
- description: text (nullable, max ~1000 chars)
- completed: boolean (default false)
- created_at: datetime (auto)
- updated_at: datetime (auto on update)

New tables for AI integration:
conversations table:
- id: integer (pk, autoincrement)
- user_id: string (foreign key → users.id)
- created_at: datetime (auto)
- updated_at: datetime (auto on update)

messages table:
- id: integer (pk, autoincrement)
- conversation_id: integer (foreign key → conversations.id)
- role: string (either "user" or "assistant")
- content: text (the message content)
- created_at: datetime (auto)

Indexes:
- tasks(user_id)
- tasks(completed)
- conversations(user_id)
- messages(conversation_id)

### Governance
Development workflow commandments: Specs first — never code before specs are correct; One small step at a time (auth → db → endpoints → frontend → ai integration); After each major piece say: "Finished [X]. Waiting for review or next instruction."; Use HTTPException(status_code=..., detail=...) for errors; Use Pydantic / SQLModel for all request/response bodies; Frontend API calls → always go through lib/api.ts with token; Commit often with clear messages; Keep asking user: "Next step?" after each piece.

Cohere-specific workflow:
- Use cohere.chat() with tools parameter for agent-like behavior
- Define tools as cohere.tools.Tool objects
- Handle tool calling responses appropriately
- Maintain conversation state in database

Final Motivation: Bhai Abdul Ahad, yeh Phase III full-stack mein integrate kar ke chatbot bohot zabardast banega. Cohere API se cost-effective aur powerful tool calling milegi. Spec-driven tareeqe se judges impress honge inshaAllah. Ek ek step sahi se, shortcut nahi!

Allah hafiz aur good luck bhai!

**Version**: 1.1.0 | **Ratified**: 2026-02-07 | **Last Amended**: 2026-02-08