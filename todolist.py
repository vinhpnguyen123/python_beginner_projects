import json

tasks = []  # Each task will be stored as {"task": "Do homework", "category": "Study"}

def to_do_list_menu():
    print("\n📋 To-Do List Menu:")
    print("1. View all tasks")
    print("2. View tasks by category")
    print("3. Add a task")
    print("4. Remove a task")
    print("5. Mark as completed")
    print("6. Save to a file")
    print("7. Open from saved file")
    print("8. Exit")

def view_tasks(filtered_category=None):
    if not tasks:
        print("No tasks yet!")
        return
    for idx, task in enumerate(tasks, start=1):
        if filtered_category is None or task["category"].lower() == filtered_category.lower():
            print(f"{idx}. {task['task']} [{task['category']}]")

def list_categories():
    categories = {task["category"] for task in tasks}  # unique categories
    if not categories:
        print("⚠️ No categories available.")
        return []
    print("\n📂 Available categories:")
    for cat in categories:
        print(f"- {cat}")
    return categories

while True:
    to_do_list_menu()
    try:
        command = int(input("Enter your choice: "))
    except ValueError:
        print("❌ Please enter a number (1-8).")
        continue

    if command == 1:  # View all tasks
        view_tasks()

    elif command == 2:  # View by category
        categories = list_categories()
        if categories:
            category = input("Enter category to filter by: ").strip()
            if category not in categories:
                print("❌ Category not found.")
            else:
                view_tasks(category)

    elif command == 3:  # Add task
        new_task = input("Enter a new task: ").strip()
        category = input("Enter category (e.g., Work, Personal, Study): ").strip()
        if new_task and category:
            tasks.append({"task": new_task, "category": category})
            print(f"✅ Task '{new_task}' added under category '{category}'.")
        else:
            print("Task and category cannot be empty.")

    elif command == 4:  # Remove task
        if not tasks:
            print("No tasks to remove.")
            continue
        try:
            task_num = int(input("Enter task number to remove: "))
            removed = tasks.pop(task_num - 1)
            print(f"🗑️ Task '{removed['task']}' removed.")
        except (ValueError, IndexError):
            print("❌ Invalid task number.")

    elif command == 5:  # Mark completed
        if not tasks:
            print("No tasks to mark.")
            continue
        try:
            task_num = int(input("Enter task number to mark completed: "))
            tasks[task_num - 1]["task"] += " ✅"
            print(f"🎉 Task '{tasks[task_num - 1]['task']}' marked as completed.")
        except (ValueError, IndexError):
            print("❌ Invalid task number.")

    elif command == 6:  # Save to file
        try:
            with open("data.json", "r") as file:
                old_tasks = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            old_tasks = []

        all_tasks = old_tasks + tasks
        with open("data.json", "w") as file:
            json.dump(all_tasks, file, ensure_ascii=False, indent=4)
        print("💾 Tasks saved successfully!")

    elif command == 7:  # Open from file
        try:
            with open("data.json", "r") as file:
                tasks = json.load(file)
            print("📂 Tasks loaded successfully!")
            view_tasks()
        except (FileNotFoundError, json.JSONDecodeError):
            print("❌ No saved tasks found.")

    elif command == 8:
        print("👋 Bye! Thanks for using the To-Do List app.")
        break

    else:
        print("Please enter a valid command (1-8)!")
