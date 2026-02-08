---
name: get_user_info
description: Returns the user's email, name, etc.
triggers: my email, who am I, my name, profile, account info, logged in as
---

Tool to fetch current user's profile.

Rules & behavior:
- Return only: name, email, subscription level if available
- Example reply: "You are Abdul Ahad. Email: [email]. Logged in."
- Never reveal other users' info
- If asked for password or sensitive → "I can't share that for security"