---
name: export-conversation
description: Save the current session's conversation as a .txt file in the project's ./conversations folder. Use when the user asks to export, save or push this chat/conversation/session to the conversations folder, or invokes /export-conversation.
---

Run this and report the file path it prints:

```bash
CLAUDE_PROJECT_DIR="$PWD" python3 -I .claude/hooks/export_conversation.py --latest
```

If it prints nothing, tell the user no transcript was found. The same file is overwritten on later exports of the same session.
