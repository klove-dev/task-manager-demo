"""Command-line interface for the task manager."""

import argparse
import sys

from task_manager import add_task, complete_task, delete_task, list_tasks


def cmd_add(args):
    """Handle the add command."""
    task = add_task(args.description)
    print(f"Added task {task['id']}: {task['description']}")


def cmd_list(args):
    """Handle the list command."""
    tasks = list_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        status = "done" if task["completed"] else "todo"
        print(f"  [{status}] {task['id']}: {task['description']}")


def cmd_complete(args):
    """Handle the complete command."""
    try:
        task = complete_task(args.task_id)
        print(f"Completed task {task['id']}: {task['description']}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_delete(args):
    """Handle the delete command."""
    try:
        task = delete_task(args.task_id)
        print(f"Deleted task {task['id']}: {task['description']}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Task description")
    add_parser.set_defaults(func=cmd_add)

    # list
    list_parser = subparsers.add_parser("list", help="Show all tasks")
    list_parser.set_defaults(func=cmd_list)

    # complete
    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("task_id", type=int, help="Task ID to complete")
    complete_parser.set_defaults(func=cmd_complete)

    # delete
    delete_parser = subparsers.add_parser("delete", help="Remove a task")
    delete_parser.add_argument("task_id", type=int, help="Task ID to delete")
    delete_parser.set_defaults(func=cmd_delete)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
