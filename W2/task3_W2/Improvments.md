Day 3 Refinements & Enhancements
On Day 3, the focus was shifted from building core features to code refinement, polishing user experience (UX), and implementing robust error handling. Five major refinements were introduced to elevate the CLI To-Do application:

1. Robust Input Validation (Preventing Empty Tasks)
The Issue: Previously, users could accidentally add empty tasks by just hitting Enter.

The Refinement: Implemented strict input validation using .strip(). The program now actively checks and blocks empty descriptions, prompting the user for valid inputs and preventing data corruption.


2. UI/UX Polish (Tabular CLI Layout)
The Issue: The task list was displayed as basic unformatted text, making it hard to scan.

The Refinement: Redesigned the display interface using structured string formatting ({:<}). Tasks are now rendered in a clean, professional, aligned tabular format with clear headers, making the list highly readable.


3. Safe Deletion & Exception Handling
The Issue: Typing a letter instead of a number, or entering an out-of-bounds index during deletion, would crash the script with a ValueError or IndexError.


The Refinement: Added integer type-checking (.isdigit()) and strict index-bound validation. The program now handles invalid inputs gracefully, outputting clear error messages without crashing.


4. Smart Date Defaults & Shortcuts
The Issue: Forcing the user to manually type the full date every single time ruins the fast-paced CLI experience.

The Refinement: Added natural shortcut parsing. Users can now simply press [Enter] to instantly default to today's date, or type quick relative keywords like today or tomorrow (case-insensitive and bilingual).


5. Context-Aware Smart Date Auto-Complete (The Core Highlight 🌟)
The Issue: Writing full dates (e.g., 14-07-2026) is tedious.

The Refinement: Developed an intelligent date parser that acts on partial inputs:

Day Only (e.g., 25): Auto-completes the date using the current month and year.

Day-Month (e.g., 11-02): Auto-completes the year. Crucially, if the parsed date has already passed in the current calendar year, the system intelligently rolls it over to the next year (2027), assuming the user is scheduling a future task.

2-Digit Years (e.g., 27): Automatically normalizes into a full 4-digit year format (2027).


6. Selective Task Editing (Interactive Update)
The Issue: If a user made a typo in a task description or wanted to reschedule a due date, they previously had to delete the task and re-create it from scratch.

The Refinement: Introduced an interactive edit feature. Users can select a task by its index and update its description, due date, or both. Pressing [Enter] without typing anything automatically keeps the existing value, preventing accidental data loss and ensuring a highly flexible workflow.

