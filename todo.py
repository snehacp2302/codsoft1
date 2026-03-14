import json
import os

TODO_FILE = "todos.json"


def load_todos():
    """Load todos from file."""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []


def save_todos(todos):
    """Save todos to file."""
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_task(todos, title):
    """Add a new task."""
    task = {"id": len(todos) + 1, "title": title, "done": False}
    todos.append(task)
    save_todos(todos)
    print(f"✅ Added: '{title}'")


def list_tasks(todos):
    """Display all tasks."""
    if not todos:
        print("📭 No tasks yet! Add one with option 1.")
        return

    print("\n📋 Your To-Do List:")
    print("-" * 35)
    for task in todos:
        status = "✔" if task["done"] else "○"
        print(f"  [{status}] {task['id']}. {task['title']}")
    print("-" * 35)
    done = sum(1 for t in todos if t["done"])
    print(f"  {done}/{len(todos)} tasks completed\n")


def complete_task(todos, task_id):
    """Mark a task as done."""
    for task in todos:
        if task["id"] == task_id:
            if task["done"]:
                print(f"⚠️  Task {task_id} is already completed.")
            else:
                task["done"] = True
                save_todos(todos)
                print(f"🎉 Completed: '{task['title']}'")
            return
    print(f"❌ Task {task_id} not found.")


def delete_task(todos, task_id):
    """Delete a task by ID."""
    for i, task in enumerate(todos):
        if task["id"] == task_id:
            removed = todos.pop(i)
            # Re-number remaining tasks
            for j, t in enumerate(todos):
                t["id"] = j + 1
            save_todos(todos)
            print(f"🗑️  Deleted: '{removed['title']}'")
            return
    print(f"❌ Task {task_id} not found.")


def clear_completed(todos):
    """Remove all completed tasks."""
    before = len(todos)
    todos[:] = [t for t in todos if not t["done"]]
    for i, t in enumerate(todos):
        t["id"] = i + 1
    save_todos(todos)
    removed = before - len(todos)
    print(f"🧹 Cleared {removed} completed task(s).")


def print_menu():
    print("\n====== TO-DO LIST APP ======")
    print("  1. Add task")
    print("  2. View tasks")
    print("  3. Complete task")
    print("  4. Delete task")
    print("  5. Clear completed")
    print("  6. Quit")
    print("============================")


def main():
    todos = load_todos()
    print("Welcome to your To-Do List! 📝")

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                add_task(todos, title)
            else:
                print("⚠️  Task title cannot be empty.")

        elif choice == "2":
            list_tasks(todos)

        elif choice == "3":
            list_tasks(todos)
            try:
                task_id = int(input("Enter task ID to complete: "))
                complete_task(todos, task_id)
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice == "4":
            list_tasks(todos)
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(todos, task_id)
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice =="5":
            clear_completed(todos)

        elif choice =="6":
            print(" Goodbye! Saty productive!")
            break
        else:
            print(" Invalid choice. please pick 1-6.")

if __name__=="__main__":
    main()
