import datetime

from .json_tasks import save_tasks, load_tasks

def mark_in_progress(task_selector: int) -> None:
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_selector:
            if task["status"] == "in-progress":
                print(f"The task with ID {task_selector} is already in-progress.")
                return
            task["status"] = "in-progress"
            task["updatedAt"] = datetime.datetime.now().isoformat()
            print(f"The task with ID {task["id"]} is now in progress")
    save_tasks(tasks)
    return

def mark_done(task_selector: int) -> None:
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_selector:
            if task["status"] == "done":
                print(f"The task with ID {task_selector} is already done.")
                return
            task["status"] = "done"
            task["updatedAt"] = datetime.datetime.now().isoformat()
            print(f"The task with ID {task["id"]} is now marked as done")
    save_tasks(tasks)
    return