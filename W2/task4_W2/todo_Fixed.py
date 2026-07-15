from datetime import datetime, timedelta

# List to store tasks
tasks = []

def parse_smart_date(date_input):
    """
    Smart Date Parser (V1.4):
    - Auto-completes the month and year.
    - If the date has already passed in the current year, it automatically shifts it to next year.
    - Supports synonyms like 'today', 'tomorrow', 'بكره', 'غداً', etc. (case-insensitive).
    - [FIX FOR BUG #4]: Returns None if the date is invalid instead of swallowing the error.
    """
    cleaned = date_input.strip().lower()
    now = datetime.now()
    current_year = now.year
    current_month = now.month
    
    # 1. If empty, default to Today
    if not cleaned:
        return now.strftime("%d-%m-%Y")
        
    # 2. Synonym lists (Bilingual support)
    today_synonyms = ["today", "اليوم"]
    tomorrow_synonyms = ["tomorrow", "بكره", "بكرا", "بكرة", "غدا", "غداً"]
    
    if cleaned in today_synonyms:
        return now.strftime("%d-%m-%Y")
    elif cleaned in tomorrow_synonyms:
        return (now + timedelta(days=1)).strftime("%d-%m-%Y")
        
    cleaned = cleaned.replace("/", "-").replace(".", "-")
    parts = cleaned.split("-")
    
    # [FIX FOR BUG #1 & #4]: Protecting date construction with try-except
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
            
        # Scenario B: User enters Day and Month (e.g., "11-02")
        elif len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            day = int(parts[0])
            month = int(parts[1])
            constructed_date = datetime(current_year, month, day)
            
            if constructed_date.date() < now.date():
                constructed_date = datetime(current_year + 1, month, day)
                
            return constructed_date.strftime("%d-%m-%Y")
            
        # Scenario C: User enters full date (e.g., "11-02-26")
        elif len(parts) == 3:
            day = int(parts[0])
            month = int(parts[1])
            year = int(parts[2])
            
            if year < 100:
                year += 2000
                
            constructed_date = datetime(year, month, day)
            return constructed_date.strftime("%d-%m-%Y")
            
    except ValueError:
        # [BUG #4 FIX]: Return None to explicitly signal an invalid date
        return None
        
    # If the format doesn't match any scenario (e.g. random text "abc")
    return None

def show_menu():
    print("\n" + "="*45)
    print("        📋 CLI SMART TO-DO LIST (V1.4)      ")
    print("="*45)
    print("  1. View Tasks")
    print("  2. Add Task")
    print("  3. Edit Task")
    print("  4. Delete Task")
    print("  5. Exit")
    print("="*45)

while True:
    show_menu()
    choice = input("Choose an option (1-5): ").strip()
    
    # 1. View Tasks
    if choice == "1":
        print("\n" + "-"*15 + " Current Tasks " + "-"*15)
        if not tasks:
            print("No tasks found! Your list is clean. ✨")
        else:
            print(f"{'No.':<5} | {'Task Description':<25} | {'Due Date':<12}")
            print("-" * 48)
            for index, task in enumerate(tasks, start=1):
                # We show the task
                print(f"{index:<5} | {task['description']:<25} | {task['date']:<12}")
                
    # 2. Add Task
    elif choice == "2":
        print("\n--- Add New Task ---")
        description = input("Enter task description: ").strip()
        
        # [FIX FOR BUG #2]: Active check to block empty descriptions or pure whitespaces
        if not description:
            print("❌ Error: Task description cannot be empty!")
            continue
            
        print("💡 Quick Date: [Enter] for Today | Day only (e.g., 25) | Day-Month (e.g., 25-8)")
        date_raw = input("Enter due date: ").strip()
        
        final_date = parse_smart_date(date_raw)
        
        # [FIX FOR BUG #4]: Validate that the parsed date is actually valid
        if final_date is None:
            print("❌ Error: Invalid calendar date (e.g. 250, 30-2) or invalid format entered! Task not added.")
            continue
        
        tasks.append({
            "description": description,
            "date": final_date
        })
        print(f"✅ Task added successfully! [Due: {final_date}]")
        
    # 3. Edit Task
    elif choice == "3":
        print("\n--- Edit an Existing Task ---")
        if not tasks:
            print("No tasks to edit!")
            continue
            
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['description']} (Due: {task['date']})")
            
        task_no_input = input("\nEnter the task number to edit: ").strip()
        
        # Guard against crashes on non-digit inputs
        if task_no_input.isdigit():
            task_no = int(task_no_input)
            if 1 <= task_no <= len(tasks):
                target_task = tasks[task_no - 1]
                
                # Edit description
                print(f"\nCurrent Description: {target_task['description']}")
                new_desc = input("Enter new description (or press [Enter] to keep current): ").strip()
                if new_desc:
                    target_task['description'] = new_desc
                
                # Edit date
                print(f"Current Due Date: {target_task['date']}")
                print("💡 Quick Date: [Enter] to keep current | Day only (e.g., 25) | Day-Month (e.g., 25-8)")
                new_date_raw = input("Enter new due date: ").strip()
                
                # [FIX FOR BUG #3]: Explicitly check if the user entered a new date.
                # If empty, keep the current stored date and bypass the parser entirely.
                if new_date_raw:
                    parsed_date = parse_smart_date(new_date_raw)
                    # [FIX FOR BUG #4]: Ensure we don't save None on invalid edit input
                    if parsed_date is None:
                        print("❌ Error: Invalid date entered! Keeping the current task date.")
                    else:
                        target_task['date'] = parsed_date
                    
                print("✅ Task updated successfully!")
            else:
                print("❌ Invalid task number!")
        else:
            print("❌ Please enter a valid number!")
            
    # 4. Delete Task
    elif choice == "4":
        print("\n--- Delete a Task ---")
        if not tasks:
            print("No tasks to delete!")
            continue
            
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['description']} (Due: {task['date']})")
            
        task_no_input = input("\nEnter the task number to delete: ").strip()
        
        if task_no_input.isdigit():
            task_no = int(task_no_input)
            if 1 <= task_no <= len(tasks):
                removed_task = tasks.pop(task_no - 1)
                print(f"🗑️ Removed: '{removed_task['description']}'")
            else:
                print("❌ Invalid task number!")
        else:
            print("❌ Please enter a valid number!")
            
    # 5. Exit
    elif choice == "5":
        print("\nGoodbye! Have a productive day! 👋")
        break
        
    else:
        print("❌ Invalid choice! Please select a number between 1 and 5.")