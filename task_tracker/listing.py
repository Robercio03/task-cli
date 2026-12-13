
from .json_tasks import save_tasks, load_tasks

def list_tasks(status_selector: str) -> None:
    tasks = load_tasks()
    
    if any(task["status"] != status_selector for task in tasks):
        print("ERROR: No task with that status.")
        return ()
    
    print("| ID       | Description       | status       | createdAt         | updatedAt         |")
    print(" ------------------------------------------------------------------------------------- ")
    for task in tasks:
        if task["status"] == status_selector:
            print_task(task)
        elif status_selector is None:
            print_task(task)   
        

def print_task(task):
    print(f"| {task["id"]}      | {task["description"]}         | {task["status"]}        | {task["createdAt"]}       | {task["updatedAt"]}       |")