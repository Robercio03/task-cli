import argparse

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
    
    args = parser.parse_args()
    
    if args.action == "update":
        print(f"The selected action is {args.action}")
        
    
    
if __name__ == "__main__":
    main()
