import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Invalid task file format")
            return data
    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: File missing or damaged. Starting with empty tasks.")
        return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    """Add a new task."""
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    due_date = input("Enter due date (YYYY-MM-DD) or leave blank: ").strip()

    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")
            return

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "due_date": due_date,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def list_tasks(tasks):
    """Display tasks sorted by status and due date."""
    sorted_tasks = sorted(
        tasks,
        key=lambda t: (t["done"], t["due_date"] or "9999-12-31")
    )

    if not sorted_tasks:
        print("No tasks available.")
        return

    print("\n----- YOUR TASKS -----")
    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"
        print(
            f"ID: {task['id']} | {task['title']} | "
            f"Due: {task['due_date'] or 'No date'} | {status}"
        )


def mark_done(tasks):
    """Mark a task as completed."""
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task ID does not exist!")


def delete_task(tasks):
    """Delete a task."""
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print("Task ID does not exist!")


def main():
    """Run the To-Do Manager."""
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO MANAGER =====")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()