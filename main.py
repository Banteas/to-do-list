import json
import os

# Name of the file where tasks are stored
FILE_NAME = "tasks.json"


def load_tasks():
    """
    Loads all tasks from the JSON file.
    If the file does not exist yet, an empty list is returned.
    """
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks):
    """
    Saves the current list of tasks to the JSON file.
    """
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    """
    Displays all existing tasks in the console.
    """
    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        status = "✓" if task["done"] else " "
        print(f'{task["id"]}. [{status}] {task["title"]}')


def add_task(tasks):
    """
    Adds a new task to the task list.
    """
    title = input("Enter task title: ").strip()

    if title == "":
        print("Task title cannot be empty.")
        return

    task_id = len(tasks) + 1

    task = {
        "id": task_id,
        "title": title,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


def mark_task_done(tasks):
    """
    Marks a task as completed.
    """
    show_tasks(tasks)

    try:
        task_id = int(input("Enter task ID to mark as done: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task marked as done.")
            return

    print("Task not found.")


def delete_task(tasks):
    """
    Deletes a task from the task list.
    """
    show_tasks(tasks)

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted.")
            return

    print("Task not found.")


def main():
    """
    Main function of the application.
    Displays the menu and handles user input.
    """
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# This block ensures that the program starts only
# when this file is executed directly
if __name__ == "__main__":
    main()
