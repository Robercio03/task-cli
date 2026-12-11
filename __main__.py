import argparse

from actions import add, delete, update
from status import mark_in_progress, mark_done
from listing import list_tasks

def main() -> None:
    
    parser = argparse.ArgumentParser(description="A task tracker command-line tool.")
    parser.add_argument(
        'action',
        type=str,
        help="Action you want to perform",
        choices=["add", "delete", "update", "mark-in-progress", "mark-done", "list"]
    )
    
    parser.add_argument(
        '--description', 
        '-d',
        type=str, 
        help="Description of the task you want to update|add"
    )
    
    parser.add_argument(
        '--status',
        '-s',
        type=str,
        choices=["todo","done","in-progress"],
        help="Status of the task should be: todo, done or in-progress"
    )
    
    parser.add_argument(
        '--task',
        '-t',
        type=int,
        help="Select the task ID you want to work with."
    )
    
    args = parser.parse_args()
    
    if args.action == "add":
        if args.description is None:
            parser.error("You need to add a description before adding a new task.")
        
        add(description=args.description, status=args.status)
        return
        
    elif args.action == "list":
        list_tasks(status_selector=args.status)
        return
    
    if args.task is None:
            parser.error(f"Task ID is required for {args.task}")
            
    if args.action == "delete":
        delete(task_selector=args.task)

    elif args.action == "update":
        if args.description is None:
            parser.error("If you want to update this task, indicate the new description")
            return
        update(task_selector=args.task, description=args.description)
    
    elif args.action == "mark-in-progress":
        mark_in_progress(task_selector=args.task)
        
    elif args.action == "mark-done":
        mark_done(task_selector=args.task)

    
if __name__ == "__main__":
    main()
