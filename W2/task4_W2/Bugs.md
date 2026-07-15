📝 Bug Log - Day 4
Project: CLI Smart To-Do List (V1.3)

Objective: Document and resolve 3 logical and runtime bugs fixed during the Day 3 code refinement and enhancement phase.

🛑 Bug #1: Invalid Day Crash (App Crash on Non-Existent Calendar Dates)
Symptom:

When a user adds a task and types a day that does not exist in the current month (e.g., entering 30 in February, or 31 in April), the program crashes instantly, throwing a runtime error:

ValueError: day is out of range for month

Diagnosis:

The smart date parser parse_smart_date attempted to build a real calendar date directly using Python's sensitive datetime constructor: datetime(current_year, current_month, day) without first validating if the day was valid for that specific month. This caused the library to throw an unhandled exception, terminating the script and losing all current session tasks.

Fix:

The code block responsible for constructing the date was wrapped inside a try-except block to capture the ValueError. If an invalid date error is caught, the program bypasses the crash gracefully (pass) and returns the user's raw input string as-is, preventing the application from closing.

python: [
    try:
        # Scenario A: User enters Day only (e.g., "25")
        if len(parts) == 1 and parts[0].isdigit():
            day = int(parts[0])
            constructed_date = datetime(current_year, current_month, day)
            
            if constructed_date < now:
                if current_month == 12:
                    constructed_date = datetime(current_year + 1, 1, day)
                else:
                    constructed_date = datetime(current_year, current_month + 1, day)
                    
            return constructed_date.strftime("%d-%m-%Y")
]




Bug #2: Empty Tasks Bug (List Corruption with Whitespaces)
Symptom:

If a user hits [Enter] without typing a description, or inputs only spaces (blank characters), the app accepts the input and appends empty rows to the task list, which clutters and ruins the CLI visual layout.

Diagnosis:

The application lacked strict input validation. It passed the raw input directly to the tasks list without checking for empty strings or stripping out leading and trailing whitespaces.

Fix:

Implemented robust input validation. The input is now sanitized using the .strip() method to remove empty spaces. If the resulting string is empty, the program blocks the addition, prompts an error message, and safely returns the user to the menu:

python: [
description = input("Enter task description: ").strip()
if not description:
    print("❌ Error: Task description cannot be empty!")
    continue
]





Bug #3: Premature Year-Rollover on Edit (Accidental Year Modification)
Symptom:

When editing an existing task (Option 3) and pressing [Enter] on the date prompt to keep the current date unchanged, the program automatically updates the task's year to the next calendar year (e.g., rolling it over from 2026 to 2027) without the user's consent.

Diagnosis:

This was caused by a conflict between the "Selective Task Editing" feature and the "Smart Date Auto-Complete" logic. When pressing [Enter] to keep the existing date, the empty value triggered parse_smart_date. Since the original task date had already passed (even by a few hours or days), the smart parser assumed it was a past date and rolled it over to the next year to schedule it for the future.

Fix:

The interactive edit logic was updated to check if the new date input new_date_raw is empty. If the user presses [Enter], the app immediately retains the stored task date and skips passing it to parse_smart_date altogether, preventing unwanted date modifications.

python: [
    # [FIX FOR BUG #3]: Explicitly check if the user entered a new date.
                # If they pressed Enter (empty), we skip parse_smart_date completely to avoid accidental year rollover.
                if new_date_raw:
                    target_task['date'] = parse_smart_date(new_date_raw)
                    
                print("✅ Task updated successfully!")
            else:
                print("❌ Invalid task number!")
        else:
            print("❌ Please enter a valid number!")
]





Bug #1: Silent Failure / Exception Swallowing (Accepting Impossible Dates)
Symptom:

When adding a task and entering a completely invalid calendar date (e.g., day 250, or day 30 in February), the application accepts it without any warning and successfully adds the task showing: ✅ Task added successfully! [Due: 250].

Diagnosis:

In the parse_smart_date function, the code wraps date construction in a try-except ValueError block. However, inside the except block, it uses pass and then blindly executes return date_input. This "swallows" the exception silently, converting a failed date-parsing attempt into a raw, unvalidated string that gets saved as a valid date.

Fix (Practical):

Instead of returning the invalid input silently, the parser should return None (or raise a custom flag) when a ValueError occurs. The adding/editing logic can then check for this and reject the task or prompt the user to enter a correct date:

python: [
# Inside parse_smart_date
except ValueError:
    return None

# Inside Add/Edit options
if final_date is None:
    print("❌ Error: Invalid date entered! Task was not added.")
    continue
]