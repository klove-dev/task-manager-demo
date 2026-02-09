"""A simple task manager that persists tasks to a JSON file."""

import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    """Read tasks from tasks.json and return as a list.

    Returns an empty list if the file doesn't exist or contains invalid JSON.
    """
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_tasks(tasks):
    """Write the tasks list to tasks.json.

    Args:
        tasks: List of task dictionaries to persist.
    """
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description):
    """Add a new task with an auto-incremented id.

    Args:
        description: Text description of the task.

    Returns:
        The newly created task dictionary.

    Raises:
        ValueError: If description is empty or blank.
    """
    if not description or not description.strip():
        raise ValueError("Task description cannot be empty.")
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": task_id, "description": description.strip(), "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    return task


def list_tasks():
    """Return all tasks.

    Returns:
        List of task dictionaries.
    """
    return load_tasks()


def complete_task(task_id):
    """Mark a task as completed.

    Args:
        task_id: The id of the task to complete.

    Returns:
        The updated task dictionary.

    Raises:
        ValueError: If no task with the given id exists.
    """
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            return task
    raise ValueError(f"Task with id {task_id} not found.")


def delete_task(task_id):
    """Remove a task by id.

    Args:
        task_id: The id of the task to delete.

    Returns:
        The deleted task dictionary.

    Raises:
        ValueError: If no task with the given id exists.
    """
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted = tasks.pop(i)
            save_tasks(tasks)
            return deleted
    raise ValueError(f"Task with id {task_id} not found.")
