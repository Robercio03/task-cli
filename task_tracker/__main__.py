import argparse

from .actions import add, delete, update
from .status import mark_in_progress, mark_done
from .listing import list_tasks

def main() -> None:
    
    parser = build_parser()
    
    args = parser.parse_args()
    
    if args.action == "add":
        add(description=args.description, status=args.status)
        
    elif args.action == "list":
        list_tasks(status_selector=args.status)
            
    elif args.action == "delete":
        delete(task_selector=args.task)

    elif args.action == "update":
        update(task_selector=args.task, description=args.description)
    
    elif args.action == "mark-in-progress":
        mark_in_progress(task_selector=args.task)
        
    elif args.action == "mark-done":
        mark_done(task_selector=args.task)

    
    
def build_parser() -> argparse.ArgumentParser:

    parser = argparse.ArgumentParser(
        description="A task tracker command-line tool."
    )

    subparsers = parser.add_subparsers(
        dest="action",
        required=True
    )

    add_parser = subparsers.add_parser(
        "add",
        help="Add a new task"
    )

    add_parser.add_argument(
        "--description",
        "-d",
        type=str,
        required=True
    )

    add_parser.add_argument(
        "--status",
        "-s",
        choices=["todo", "done", "in-progress"]
    )

    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete an existing task"
    )

    delete_parser.add_argument(
        "--task",
        "-t",
        type=int,
        required=True
    ) 
    
    update_parser = subparsers.add_parser(
        "update",
        help="Update the description of an existing task"
    )

    update_parser.add_argument(
        "--task",
        "-t",
        type=int,
        required=True
    )
    
    update_parser.add_argument(
        "--description",
        "-d",
        type=int,
        required=True
    ) 
    
    list_parser = subparsers.add_parser(
        "list",
        help="List tasks"
    )
    
    list_parser.add_argument(
        "--status",
        "-s",
        type=str,
        choices=["done", "in-progress", "todo"]
    )
    
    mark_done_parser = subparsers.add_parser(
        "mark-done",
        help="Mark a task as done"
    )
    
    mark_done_parser.add_argument(
        "--task",
        "-t",
        type=int,
        required=True
    )
    
    mark_in_progress_parser = subparsers.add_parser(
        "mark-in-progress",
        help="Mark a task as in-progress"
    )
    
    mark_in_progress_parser.add_argument(
        "--task",
        "-t",
        type=int,
        required=True
    )
    
    return parser  
    
if __name__ == "__main__":
    main()
