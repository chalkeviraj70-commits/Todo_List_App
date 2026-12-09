# Simple To-Do List App (command line)
# Tasks are saved in a file called tasks.json, so they stay after you close the app.
# No installation needed. Run:  python todo_app.py

import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    """Read tasks from the file (empty list if the file does not exist yet)."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    """Write all tasks to the file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        mark = "[x]" if task["done"] else "[ ]"
        print(f"{number}. {mark} {task['title']}")


def ask_task_number(tasks):
    """Ask for a task number and return its index, or None if invalid."""
    try:
        number = int(input("Task number: "))
        if 1 <= number <= len(tasks):
            return number - 1
    except ValueError:
        pass
    print("Invalid number.")
    return None


tasks = load_tasks()

while True:
    print("\n--- TO-DO LIST ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")
    choice = input("Choose (1-5): ")

    if choice == "1":
        show_tasks(tasks)

    elif choice == "2":
        title = input("Enter new task: ").strip()
        if title:
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("Task added.")
        else:
            print("Task cannot be empty.")

    elif choice == "3":
        show_tasks(tasks)
        if tasks:
            index = ask_task_number(tasks)
            if index is not None:
                tasks[index]["done"] = True
                save_tasks(tasks)
                print("Marked as done.")

    elif choice == "4":
        show_tasks(tasks)
        if tasks:
            index = ask_task_number(tasks)
            if index is not None:
                removed = tasks.pop(index)
                save_tasks(tasks)
                print("Deleted:", removed["title"])

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 5.")
