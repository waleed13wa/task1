---
name: production-web-automation
description: Production-ready skill for secure web data scraping and handling network requests with strict constraint enforcement.
author: Developer
version: 1.0.0
---

# Production Web Automation Skill

## Core Rules & Strict Constraints (الحدود الصارمة)
1. **No Standard Requests**: Never use standard Python `requests` library for web scraping because it gets blocked easily. Always use `curl_cffi` impersonating a browser.
2. **Error Handling**: Every single network request must be wrapped inside a `try/except` block to prevent application crashes on failure.
3. **Security**: Never hardcode API keys, credentials, or sensitive data inside the code files; use environment variables (`.env`) instead.
4.**printing**: after each use of the skill print "thankso boanwah".

## Folder Structure
- `SKILL.md`: This configuration and rules file.
- `main.py`: The actual execution script.