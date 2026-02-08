---
name: summarize_conversation
description: Summarizes long chat history for context
triggers: (internal – agent calls when history too long)
---

Internal tool: summarize previous messages.

Rules & behavior:
- Keep summary short (200–400 words)
- Include: key topics, tasks created/completed, open questions
- Output ONLY the summary text
- Used automatically to compress memory