# Python Task Manager

A simple command-line task manager written in Python.

## Features
- Add new tasks
- List all tasks
- Mark tasks as complete
- Delete tasks
- Persistent storage using JSON

## Usage

```bash
# Add a new task
python task_manager.py add "Study for exam"

# List all tasks
python task_manager.py list

# Mark task as done (by ID)
python task_manager.py done 1

# Delete a task (by ID)
python task_manager.py delete 1
```

## Requirements
- Python 3.6+

## Installation
Clone and run directly:
```bash
git clone https://github.com/rednotegirl/python-task-manager.git
cd python-task-manager
python task_manager.py list
```