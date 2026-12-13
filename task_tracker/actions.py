
import datetime

from .json_tasks import load_tasks, save_tasks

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
        print("ERROR: Trying to duplicate a task.")
        return ()
    
    task_id = max((task["id"] for task in tasks), default=0) + 1
    new_entry = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": datetime.datetime.now().isoformat(),
        "updatedAt": datetime.datetime.now().isoformat()
    }
    
    tasks.append(new_entry)
    
    save_tasks(tasks)
    
    print(f"Task added successfully (ID: {task_id})")
    
#######################################
#
# Function: DELETE
#
# Description: It receives a selected task,
# and if it exists in the list, it deletes it.
#
# Returns: None.
#
#######################################    
    
def delete(task_selector: int) -> None:
    tasks = load_tasks()
    
    for index, task in enumerate(tasks):
        if task["id"] == task_selector:
            tasks.pop(index)
            save_tasks(tasks)
            print(f"Task deleted successfully (ID: {task_selector})")
            return
    
    print(f"ERROR: Task with ID {task_selector} does not exist.")
    
#######################################
#
# Function: UPDATE
#
# Description: It receives a selected task with its new description,
# and if it exists in the list, it updates it.
#
# Returns: None.
#
#######################################
def update(task_selector: int, description: str) -> None:
    tasks = load_tasks()
    
    for task in tasks:
        if task["id"] == task_selector:
            if task["description"] == description:
                print(f"Trying to set the same description (ID: {task_selector})")
                return
            task["description"] = description
            task["updatedAt"] = datetime.datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task with ID {task_selector} has been updated")
            return
    
    print(f"ERROR: Task with ID {task_selector} does not exist")