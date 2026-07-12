# Simple CLI To-Do List with Date Feature - Day 2
# This version supports adding a task description along with its due date.

# Initialize an empty list to store tasks (each task will be a dictionary)
tasks = []

print("--- Welcome to Your Simple To-Do List ---")

while True:
    print("\nOptions:")
    print("[1] Add a New Task")
    print("[2] View All Tasks")
    print("[3] Exit")
    
    choice = input("\nEnter your choice (1-3): ")
    
    if choice == '1':
        # Feature: Add a task with a date
        task_desc = input("Enter the task description: ")
        task_date = input("Enter the due date (e.g., Today, Tomorrow, or DD-MM): ")
        
        if task_desc.strip() != "" and task_date.strip() != "":
            # Store both description and date together
            task_item = {
                "description": task_desc,
                "date": task_date
            }
            tasks.append(task_item)
            print(f"✔️ Task added successfully for [{task_date}]!")
        else:
            print("⚠️ Task description and date cannot be empty!")
            
    elif choice == '2':
        # Feature: View tasks with their dates
        print("\n--- Your Current Tasks ---")
        if not tasks:
            print("Your list is empty. Add some tasks first!")
        else:
            for index, task in enumerate(tasks, start=1):
                # Display task with its date formatted neatly
                print(f"{index}. {task['description']} (Due: {task['date']})")
                
    elif choice == '3':
        print("Goodbye! Have a productive day.")
        break
        
    else:
        print("⚠️ Invalid choice. Please enter 1, 2, or 3.")