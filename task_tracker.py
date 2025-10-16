# Study Task Tracker
# A simple console-based app to keep track of study or coursework tasks.
# Created by Dominik Kowalski

tasks = []

def show_menu():
    print("\n--- Study Task Tracker ---")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark a task as complete")
    print("4. Exit")

def add_task():
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append({"task": task, "done": False})
        print(f"Task '{task}' added!")
    else:
        print("Please enter a valid task.")

def view_tasks():
    if not tasks:
        print("No tasks yet. Add one!")
    else:
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, 1):
            status = "✅ Done" if t["done"] else "🕓 Pending"
            print(f"{i}. {t['task']} - {status}")

def mark_done():
    view_tasks()
    try:
        task_num = int(input("Enter the task number to mark as done: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["done"] = True
            print(f"Marked '{tasks[task_num - 1]['task']}' as complete!")
        else:
            print("Invalid number.")
    except ValueError:
        print("Please enter a valid number.")

while True:
    show_menu()
    choice = input("Choose an option: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        print("Goodbye! Keep studying 💪")
        break
    else:
        print("Invalid choice. Try again.")
