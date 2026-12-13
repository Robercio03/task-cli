# task-cli

A lightweight command-line application for managing and tracking tasks, built entirely with Python and its standard library.

This project is based on the Task Tracker challenge from [roadmap.sh](https://roadmap.sh/projects/task-tracker) and aims to practice Python programming, command-line interfaces, modular design, and persistent data storage.

## Project Structure

```tree
task-tracker/
├── pyproject.toml
├── README.md
└── task_tracker/
    ├── __init__.py
    ├── __main__.py
    ├── actions.py
    ├── status.py
    ├── listing.py
    └── json_tasks.py
```

## Features

- Create, update and delete tasks.
- Mark tasks as in progress or completed.
- List all tasks or filter them by status.
- Store tasks persistently in a local JSON file.
- Track task creation and modification timestamps.
- Validate command-line arguments using argparse.
- Install and execute the application as a standalone CLI command.
- No external runtime dependencies.

## Prerequisites

- Python 3.10 or higher
- pip

## Installation

1. Clone the repository and navigate to the project directory.

```bash
git clone https://github.com/Robercio03/task-cli

cd task-cli
```

2. Create and navigate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install the package in editable mode:

```bash
pip install -e .
```

4. Verify the installation:

```bash
task-cli --help
```

## Usage

The general syntax of the application is:

```bash
task-cli <command> [options]
```

## Available commands

| Command          | Description                                 |
|------------------|---------------------------------------------|
| add              | Create a new task.                          |
| delete           | Delete an existing task.                    |
| update           | Update the description of an existing task. |
| mark-in-progress | Mark a task as in progress.                 |
| mark-done        | Mark a task as completed.                   |
| list             | List tasks, optionally filtering by status. |
