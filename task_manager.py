#!/usr/bin/env python3
import json
import os
import sys
from datetime import datetime

TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    tasks = load_tasks()
    task = {
        'id': len(tasks) + 1,
        'description': description,
        'status': 'pending',
        'created_at': datetime.now().isoformat()
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: {description}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    print("-" * 50)
    for task in tasks:
        status_icon = "✓" if task['status'] == 'done' else "○"
        print(f"{status_icon} [{task['id']}] {task['description']}")
    print("-" * 50)

def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['status'] = 'done'
            save_tasks(tasks)
            print(f"Task {task_id} marked as complete!")
            return
    print(f"Task {task_id} not found.")

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t['id'] != task_id]
    save_tasks(tasks)
    print(f"Task {task_id} deleted.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python task_manager.py [add|list|done|delete] [args]")
        return

    command = sys.argv[1]

    if command == 'add' and len(sys.argv) > 2:
        add_task(' '.join(sys.argv[2:]))
    elif command == 'list':
        list_tasks()
    elif command == 'done' and len(sys.argv) > 2:
        complete_task(int(sys.argv[2]))
    elif command == 'delete' and len(sys.argv) > 2:
        delete_task(int(sys.argv[2]))
    else:
        print("Invalid command. Use: add, list, done, or delete")

if __name__ == "__main__":
    main()