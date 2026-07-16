# =====================================================================
# Project: Robust CLI To-Do List App (Final Shipped Version)
# Stage: Week 2 - Day 5 (Final Release with Bulk Delete)
# Features: CRUD Operations, Priority, JSON Persistence, Smart Date Parser, Bulk Delete
# Language: English
# =====================================================================

import json
import os
from datetime import datetime, timedelta

TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from JSON file safely"""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("⚠️ Warning: Data file is corrupted! Starting a new task list.")
        return []

def save_tasks(tasks):
    """Save tasks to JSON file safely"""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"❌ Error: Failed to save tasks to file: {e}")

def get_next_id(tasks):
    """Calculate the next guaranteed unique ID"""
    if not tasks:
        return 1
    return max(task["id"] for task["id"] in tasks) + 1

def parse_relative_date(date_input):
    """Translate relative date words in Arabic or English into YYYY-MM-DD"""
    date_input = date_input.strip().lower()
    
    today_date = datetime.now()
    tomorrow_date = today_date + timedelta(days=1)
    
    # Translation Dictionary for relative dates
    relative_map = {
        "today": today_date.strftime("%Y-%m-%d"),
        "tomorrow": tomorrow_date.strftime("%Y-%m-%d"),
        "اليوم": today_date.strftime("%Y-%m-%d"),
        "بكره": tomorrow_date.strftime("%Y-%m-%d"),
        "بكرة": tomorrow_date.strftime("%Y-%m-%d"),
        "غدا": tomorrow_date.strftime("%Y-%m-%d"),
        "غداً": tomorrow_date.strftime("%Y-%m-%d"),
         "بكرا": tomorrow_date.strftime("%Y-%m-%d"),

    }
    
    return relative_map.get(date_input, date_input)

def add_task(tasks):
    """Add a new task with custom priority and validated due date (supports smart shortcuts)"""
    print("\n--- ➕ Add New Task ---")
    title = input("📝 Enter task title: ").strip()
    if not title:
        print("❌ Error: Task title cannot be empty!")
        return

    print("🎯 Select Priority Level:")
    print("1. High")
    print("2. Medium")
    print("3. Low")
    choice = input("👉 Enter your choice (Default is Medium): ").strip()
    priority_map = {"1": "High", "2": "Medium", "3": "Low"}
    priority = priority_map.get(choice, "Medium")

    # Strict Due Date Validation Loop with Smart Translation
    while True:
        raw_input = input("📅 Enter due date (YYYY-MM-DD, or 'today'/'tomorrow'/'اليوم') or press Enter to skip: ").strip()
        
        if not raw_input:
            due_date = None
            break
        
        # 1. Translate the input first
        translated_date = parse_relative_date(raw_input)
        
        try:
            # 2. Validate the result with strict date validation
            datetime.strptime(translated_date, "%Y-%m-%d")
            due_date = translated_date
            
            # Print a helpful auto-resolve message if a relative word was used
            if translated_date != raw_input:
                print(f"💡 Auto-resolved '{raw_input}' to: {due_date}")
            break
        except ValueError:
            print("❌ Error: Invalid date! Please use YYYY-MM-DD or valid shortcuts (today, tomorrow, بكره، اليوم).")

    task = {
        "id": get_next_id(tasks),
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Success: Task '{title}' added successfully!")

def view_tasks(tasks):
    """Display all tasks in a clean tabular format"""
    if not tasks:
        print("\n📭 Your task list is empty! Start by adding some tasks.")
        return

    print("\n" + "="*80)
    print(f"{'ID':<5} | {'Task Title':<30} | {'Priority':<10} | {'Due Date':<15} | {'Status':<12}")
    print("="*80)
    for task in tasks:
        status = "✅ Done" if task["completed"] else "⏳ Pending"
        due = task["due_date"] if task["due_date"] else "---"
        print(f"{task['id']:<5} | {task['title'][:30]:<30} | {task['priority']:<10} | {due:<15} | {status:<12}")
    print("="*80)

def complete_task(tasks):
    """Mark a task as completed using its unique ID"""
    if not tasks:
        print("\n📭 No tasks available to complete!")
        return
    view_tasks(tasks)
    try:
        task_id = int(input("\n✔️ Enter the ID of the completed task: "))
        for task in tasks:
            if task["id"] == task_id:
                if task["completed"]:
                    print("💡 Info: This task is already marked as completed!")
                    return
                task["completed"] = True
                save_tasks(tasks)
                print(f"🎉 Awesome! Task '{task['title']}' is now marked as Completed.")
                return
        print("❌ Error: Task ID not found.")
    except ValueError:
        print("❌ Error: Invalid input! Please enter a valid numerical ID.")

def delete_task(tasks):
    """Delete single or multiple tasks permanently (e.g., '1' or '1, 2, 3')"""
    if not tasks:
        print("\n📭 No tasks available to delete!")
        return
    
    view_tasks(tasks)
    raw_input = input("\n❌ Enter the ID(s) to delete permanently (separate multiple IDs with commas, e.g., 1, 2, 3): ").strip()
    
    if not raw_input:
        print("❌ Error: Input cannot be empty!")
        return

    # معالجة المدخلات وتقسيمها عبر الفاصلة
    id_tokens = raw_input.split(",")
    target_ids = []
    invalid_tokens = []

    for token in id_tokens:
        token_clean = token.strip()
        if token_clean.isdigit():
            target_ids.append(int(token_clean))
        elif token_clean:  # لحمايته في حال أدخل المستخدم نصاً خاطئاً
            invalid_tokens.append(token_clean)

    if invalid_tokens:
        print(f"⚠️ Warning: Ignored invalid inputs: {', '.join(invalid_tokens)}")

    if not target_ids:
        print("❌ Error: No valid IDs found to delete!")
        return

    # تصفية المهام وحذف المطلوب منها
    initial_count = len(tasks)
    tasks[:] = [task for task in tasks if task["id"] not in target_ids]
    deleted_count = initial_count - len(tasks)

    if deleted_count > 0:
        save_tasks(tasks)
        print(f"🗑️ Success: {deleted_count} task(s) deleted permanently!")
    else:
        print("❌ Error: None of the entered IDs were found in the list.")

def main():
    tasks = load_tasks()
    while True:
        print("\n" + "═"*40)
        print("     🌟 CLI To-Do List App (v1.6) 🌟")
        print("     --- Final Shipped Version ---")
        print("═"*40)
        print("1. ➕ Add New Task")
        print("2. 📋 View All Tasks")
        print("3. ✔️ Mark Task as Completed")
        print("4. 🗑️ Delete Task Permanently")
        print("5. 🚪 Save and Exit")
        
        choice = input("\n👉 Select an option: ").strip()
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("\n👋 Changes saved. Thank you for using CLI To-Do List! Goodbye!")
            break
        else:
            print("❌ Error: Invalid option! Please select a number between 1 and 5.")

if __name__ == "__main__":
    main()