---
id: 1
title: update-constitution-for-phase-iii
stage: constitution
date_iso: 2026-02-08
surface: agent
model: Qwen
feature: todo-chatbot
branch: main
user: Abdul Ahad
command: /sp.constitution
labels: ["constitution", "phase-iii", "ai-integration", "todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
prompt_text: |
  Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
  
  You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.
  
  Follow this execution flow:
  
  1. Load the existing constitution template at `.specify/memory/constitution.md`.
     - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
     **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.
  
  2. Collect/derive values for placeholders:
     - If user input (conversation) supplies a value, use it.
     - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
     - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
     - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
       - MAJOR: Backward incompatible governance/principle removals or redefinitions.
       - MINOR: New principle/section added or materially expanded guidance.
       - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
     - If version bump type ambiguous, propose reasoning before finalizing.
  
  3. Draft the updated constitution content:
     - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
     - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
     - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
     - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.
  
  4. Consistency propagation checklist (convert prior checklist into active validations):
     - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
     - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
     - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
     - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
     - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.
  
  5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
     - Version change: old → new
     - List of modified principles (old title → new title if renamed)
     - Added sections
     - Removed sections
     - Templates requiring updates (✅ updated / ⚠ pending) with file paths
     - Follow-up TODOs if any placeholders intentionally deferred.
  
  6. Validation before final output:
     - No remaining unexplained bracket tokens.
     - Version line matches report.
     - Dates ISO format YYYY-MM-DD.
     - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).
  
  7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).
  
  8. Output a final summary to the user with:
     - New version and bump rationale.
     - Any files flagged for manual follow-up.
     - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).
  
  Formatting & Style Requirements:
  
  - Use Markdown headings exactly as in the template (do not demote/promote levels).
  - Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
  - Keep a single blank line between sections.
  - Avoid trailing whitespace.
  
  If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.
  
  If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.
  
  Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.
response_text: |
  I have successfully updated the constitution file for Phase III of the Todo App Hackathon project. The updated constitution now includes all the necessary elements for integrating an AI Todo Chatbot with Cohere API into the existing full-stack application.
  
  Key changes made:
  - Updated the project mission to include AI integration with Cohere API
  - Defined the strict phase boundary for Phase III
  - Added details about the multi-agent architecture (Orchestrator, TaskManager, UserProfile, MemorySummarizer)
  - Included specifications for the 8 MCP tools (skills) that will power the chatbot
  - Added database schema updates for Conversation and Message tables
  - Included Cohere-specific workflow and technology stack details
  
  The constitution version has been incremented from 1.0.0 to 1.1.0 to reflect the addition of new principles and sections for Phase III AI integration. All required templates have been checked for consistency.
outcome: |
  Successfully updated the project constitution to include specifications for Phase III AI Todo Chatbot integration with Cohere API. The updated constitution provides clear guidance for implementing the multi-agent architecture and MCP tools while maintaining security and stateless design principles.
evaluation: |
  The constitution update is complete and follows all specified requirements. The document now properly guides the implementation of the AI chatbot integration while preserving all existing Phase II functionality requirements.
---