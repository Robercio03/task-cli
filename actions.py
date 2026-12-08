
import datetime

from json_tasks import load_tasks, save_tasks

#######################################
#
# Function: ADD
#
# Description: It receives a task description and status (optional),
# and if it does not already exist in the list, it adds it.
#
# Returns: None.
#
#######################################

def add(description: str, status: str) -> None:
    tasks = load_tasks()
    
    if any(task["description"] == description for task in tasks):
        print("Error: Trying to duplicate a task.")
        return ()
    
    task_id = max((task["id"] for task in tasks), default=0) + 1
    new_entry = {
        "id": task_id,
        "description": description,
        "status": status,
        "createdAt": datetime.datetime.now().isoformat(),
        "updatedAt": datetime.datetime.now().isoformat()
    }
    
    tasks.append(new_entry)
    
    save_tasks(tasks)
    
    print(f"Task added successfully (ID: {task_id})")
    