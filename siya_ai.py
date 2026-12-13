
import json
import os
import time
from plyer import notification
from datetime import datetime

FILE = "siya_memory.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        saved_tasks = json.load(f)

    tasks = []

    for task in saved_tasks:
        if isinstance(task, str):
            tasks.append({
                "name": task,
                "completed": False,
                "due": None
            })
        else:
            task.setdefault("completed", False)
            task.setdefault("due", None)
            tasks.append(task)

    return tasks


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def show_tasks(tasks):
    if not tasks:
        print("SIYA: No tasks saved.")
        return

    print("\nSIYA: Your tasks:")

    for i, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        due = task["due"] or "No schedule"
        print(f'{i}. {task["name"]} | {status} | {due}')


tasks = load_tasks()

print("SIYA: Welcome back, Harshu!")
print("Commands: add, show, done, remind, exit")

while True:
    command = input("\nHarshu: ").strip().lower()

    if command == "add":
        name = input("SIYA: Task name: ").strip()

        if not name:
            print("SIYA: Please enter a task.")
            continue

        due = input(
            "SIYA: Date/time (YYYY-MM-DD HH:MM), or Enter to skip: "
        ).strip()

        if due:
            try:
                datetime.strptime(due, "%Y-%m-%d %H:%M")
            except ValueError:
                print("SIYA: Invalid date/time format.")
                print("Example: 2026-10-23 18:30")
                continue

        tasks.append({
            "name": name,
            "completed": False,
            "due": due or None
        })

        save_tasks(tasks)
        print("SIYA: Task saved!")

    elif command == "show":
        show_tasks(tasks)

    elif command == "done":
        show_tasks(tasks)

        if tasks:
            try:
                number = int(input("SIYA: Completed task number: "))

                if 1 <= number <= len(tasks):
                    tasks[number - 1]["completed"] = True
                    save_tasks(tasks)
                    print("SIYA: Task marked as done!")
                else:
                    print("SIYA: Invalid task number.")

            except ValueError:
                print("SIYA: Enter a valid number.")

    elif command == "remind":
        now = datetime.now()
        found = False

        for task in tasks:
            if task["due"] and not task["completed"]:
                due_time = datetime.strptime(
                    task["due"], "%Y-%m-%d %H:%M"
                )

                if due_time <= now:
                    print("SIYA: Due task -", task["name"])
                    found = True

        if not found:
            print("SIYA: No overdue or due tasks right now.")

    elif command == "exit":
        print("SIYA: Goodbye, Harshu!")
        break

    else:
        print("SIYA: Try add, show, done, remind, or exit.")
notification.notify(
    title="SIYA Assistant",
    message="Harshu, notification test successful!",
    timeout=5
)