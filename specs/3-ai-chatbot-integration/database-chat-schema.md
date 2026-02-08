# Chat Database Schema Specification

## Overview
This specification defines the database schema additions required for the AI chatbot functionality. These tables will store conversation history and message data to maintain context between user interactions.

## New Tables

### conversations
Stores metadata about each conversation between a user and the AI chatbot.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | Integer | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the conversation |
| user_id | String | NOT NULL, FOREIGN KEY (references users.id) | ID of the user who owns this conversation |
| created_at | DateTime | NOT NULL, DEFAULT NOW() | Timestamp when the conversation was initiated |
| updated_at | DateTime | NOT NULL, DEFAULT NOW() ON UPDATE | Timestamp when the conversation was last updated |

**Indexes:**
- conversations(user_id): Index on user_id for efficient retrieval of user's conversations

### messages
Stores individual messages within conversations, including both user inputs and AI responses.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | Integer | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the message |
| conversation_id | Integer | NOT NULL, FOREIGN KEY (references conversations.id) | ID of the conversation this message belongs to |
| role | String | NOT NULL, ENUM('user', 'assistant') | Role of the message sender ('user' or 'assistant') |
| content | Text | NOT NULL | The actual content of the message |
| created_at | DateTime | NOT NULL, DEFAULT NOW() | Timestamp when the message was created |

**Indexes:**
- messages(conversation_id): Index on conversation_id for efficient retrieval of messages in a conversation
- messages(conversation_id, created_at): Composite index for ordered retrieval of messages in a conversation

## Relationships
- conversations.user_id → users.id (one-to-many relationship)
- conversations.id → messages.conversation_id (one-to-many relationship)

## Constraints
- Referential integrity must be maintained for all foreign key relationships
- A conversation must belong to a valid user
- Messages must belong to a valid conversation
- Role must be either 'user' or 'assistant'

## Access Patterns
- Retrieve all conversations for a specific user (filtered by user_id)
- Retrieve all messages for a specific conversation (filtered by conversation_id)
- Retrieve messages in chronological order within a conversation (ordered by created_at)
- Insert new messages to a conversation

## Security Requirements
- Users can only access conversations where user_id matches their authenticated user_id
- Backend must validate user ownership before returning conversation data
- No user should be able to access another user's conversations or messages

## Performance Requirements
- Queries to retrieve conversations by user_id must complete within 100ms (95th percentile)
- Queries to retrieve messages by conversation_id must complete within 100ms (95th percentile)
- Database indexes must be optimized for the defined access patterns

## Data Retention Policy
- Conversation data shall be retained as long as the user account exists
- Upon user account deletion, associated conversations and messages shall be deleted
- Optional: Implement automatic archival of conversations older than 1 year (configurable)