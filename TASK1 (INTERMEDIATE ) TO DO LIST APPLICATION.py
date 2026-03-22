# todo.py
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            
            for task in data:
                task.setdefault("id", 0)
                task.setdefault("description", "")
                task.setdefault("done", False)
                task.setdefault("created", "")
            return data
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error loading tasks: {e}. Starting with empty list.")
        return []


def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
    except IOError as e:
        print(f"Error saving tasks: {e}")


def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(description):
    tasks = load_tasks()
    new_task = {
        "id": get_next_id(tasks),
        "description": description.strip(),
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added: '{description}' (ID: {new_task['id']})")


def list_tasks(show_all=False):
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    print("\nTo-Do List:")
    print("-" * 60)
    print(f"{'ID':>3}  {'Status':<8}  {'Created':<16}  Description")
    print("-" * 60)

    for task in tasks:
        status = "✓ Done" if task["done"] else "Pending"
        if show_all or not task["done"]:
            print(f"{task['id']:>3}  {status:<8}  {task['created']:<16}  {task['description']}")
    print("-" * 60)


def mark_done(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"Task {task_id} is already marked as done.")
            else:
                task["done"] = True
                save_tasks(tasks)
                print(f"Task {task_id} marked as done: '{task['description']}'")
            return
    print(f"Task with ID {task_id} not found.")


def delete_task(task_id):
    tasks = load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) == original_count:
        print(f"Task with ID {task_id} not found.")
    else:
        save_tasks(tasks)
        print(f"Task {task_id} deleted successfully.")


def show_help():
    print("\nTo-Do List Application Commands:")
    print("  add <description>          Add a new task")
    print("  list                       Show only pending tasks")
    print("  list all                   Show all tasks (including completed)")
    print("  done <id>                  Mark task as completed")
    print("  delete <id>                Delete a task")
    print("  help                       Show this help message")
    print("  quit / exit                Exit the program\n")


def main():
    print("To-Do List Application (Level 2 - Intermediate)")
    print("Type 'help' to see available commands\n")

    while True:
        try:
            command = input("> ").strip()
            parts = command.split(maxsplit=1)

            if not parts:
                continue

            cmd = parts[0].lower()

            if cmd in ("quit", "exit", "q"):
                print("Goodbye!")
                break

            elif cmd == "help":
                show_help()

            elif cmd == "add":
                if len(parts) < 2:
                    print("Usage: add <task description>")
                else:
                    add_task(parts[1])

            elif cmd == "list":
                show_all = len(parts) > 1 and parts[1].lower() == "all"
                list_tasks(show_all=show_all)

            elif cmd == "done":
                if len(parts) < 2:
                    print("Usage: done <task_id>")
                else:
                    try:
                        task_id = int(parts[1])
                        mark_done(task_id)
                    except ValueError:
                        print("Task ID must be a number.")

            elif cmd == "delete":
                if len(parts) < 2:
                    print("Usage: delete <task_id>")
                else:
                    try:
                        task_id = int(parts[1])
                        delete_task(task_id)
                    except ValueError:
                        print("Task ID must be a number.")

            else:
                print(f"Unknown command: '{cmd}'. Type 'help' for commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
