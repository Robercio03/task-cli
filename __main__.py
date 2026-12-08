import argparse

from actions import add, delete, update

def main():
    
    parser = argparse.ArgumentParser(description="A task tracker command-line tool.")
    parser.add_argument(
        'action',
        type=str,
        help="Action you want to perform",
        choices=["add", "delete", "update"]
    )
    
    parser.add_argument(
        '--description', 
        '-d',
        type=str, 
        help="Description of the task you want to update|add|delete"
    )
    
    parser.add_argument(
        '--status',
        '-s',
        type=str,
        default="todo",
        choices=["todo","done","in-progress"],
        help="Status of the task should be: todo, done or in-progress"
    )
    
    parser.add_argument(
        '--task',
        '-ts',
        type=int,
        help="Select the task ID you want to work with."
    )
    
    args = parser.parse_args()
    
    if args.action == "add":
        if args.description is None:
            print("You need to add a description before adding a new task.")
            exit(1)
        
        add(description=args.description, status=args.status)
        
    elif args.action == "update" or args.action == "delete":
        
        if args.task is None:
            print("ERROR: Task ID is required when updating or deleting")
            exit(1)
            
        if args.action == "delete":
            delete(task_selector=args.task)
        
        if args.action == "update":
                    update(task_selector=args.task, description=args.description)
    
    
if __name__ == "__main__":
    main()
