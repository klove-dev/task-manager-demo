# Task Manager Demo

A simple command-line task manager built with Python. Tasks are stored in a local `tasks.json` file and managed through a CLI interface.

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Add a task

```bash
python cli.py add "Buy groceries"
```

### List all tasks

```bash
python cli.py list
```

### Mark a task as completed

```bash
python cli.py complete 1
```

### Delete a task

```bash
python cli.py delete 1
```

## Running Tests

```bash
pytest test_task_manager.py -v
```
