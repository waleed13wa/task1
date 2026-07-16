# 📑 Week 2 Project Reflection: CLI To-Do List App

## 1. Where the AI Helped:
* **Initial Scaffolding (MVP):** The AI was incredibly efficient at generating the initial skeleton code and basic control loops (CRUD structure) in Python.
* **Database Design (JSON Integration):** Setting up the serialization and deserialization functions for `tasks.json` was quick and bug-free, saving development time on standard boilerplate code.
* **Interface Formatting:** The AI designed a clean, tabular structure in the CLI using string formatting (`{:<25}`), making the CLI look clean and structured.

## 2. Where Manual Intervention was Necessary:
* **The "Index vs Unique ID" Bug:** Initially, tasks were referenced by their list index. However, when tasks were deleted or completed out of order, this caused mismatched updates or `IndexError` crashes. I had to manually step in and force the system to use a strict unique ID system (`max(task["id"]) + 1`) to ensure data integrity.
* **Strict Date Validation:** The initial date system accepted invalid strings (like gibberish texts), which caused the app to crash later. I manually designed a strict input loop using `datetime.strptime` inside a try-except block to force correct "YYYY-MM-DD" formatting.
* **Edge Case Handling:** When the user attempted to edit or complete tasks while the JSON file was empty or corrupted, the app crashed. I added defensive handling to make sure tasks are safely verified before taking user inputs.

## 3. What the AI Got Wrong (AI Limitations):
* **Context Over-Engineering:** At times, the AI suggested adding complex features (such as sending SMTP emails or webhooks) when the requirement was a robust, simple CLI app. This "scope creep" required human intervention to pull back and focus on the core spec document.
* **Ignorance of Runtime Environment Limitations:** When building secondary scripts (like the Steam scraper), the AI did not foresee the TLS/SSL handshake rejection from complex corporate/academic firewalls, suggesting `verify=False` which led to instant Cloudflare 403 blocks. Manual troubleshooting was required to adopt libraries like `curl_cffi` to mimic realistic browser TLS fingerprints.