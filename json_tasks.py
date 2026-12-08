import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent / "tasks.json"


def load_tasks():
    try:
        with FILE_PATH.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        tasks = []
        save_tasks(tasks)
        return tasks


def save_tasks(tasks):
    with FILE_PATH.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)