"""Tests for task_manager module."""

import os
import pytest
import task_manager


@pytest.fixture(autouse=True)
def temp_tasks_file(tmp_path, monkeypatch):
    """Use a temporary tasks.json for every test."""
    temp_file = str(tmp_path / "tasks.json")
    monkeypatch.setattr(task_manager, "TASKS_FILE", temp_file)
    return temp_file


def test_load_empty_tasks():
    """Loading when no tasks.json exists returns an empty list."""
    assert task_manager.load_tasks() == []


def test_add_task():
    """Adding a task persists it with correct fields."""
    task = task_manager.add_task("Buy groceries")
    assert task["id"] == 1
    assert task["description"] == "Buy groceries"
    assert task["completed"] is False
    # Verify it was persisted
    tasks = task_manager.load_tasks()
    assert len(tasks) == 1
    assert tasks[0] == task


def test_list_tasks():
    """Listing tasks returns all added tasks."""
    task_manager.add_task("Task one")
    task_manager.add_task("Task two")
    tasks = task_manager.list_tasks()
    assert len(tasks) == 2
    assert tasks[0]["description"] == "Task one"
    assert tasks[1]["description"] == "Task two"


def test_complete_task():
    """Completing a task sets completed to True."""
    task_manager.add_task("Finish report")
    updated = task_manager.complete_task(1)
    assert updated["completed"] is True
    # Verify it was persisted
    tasks = task_manager.load_tasks()
    assert tasks[0]["completed"] is True


def test_delete_task():
    """Deleting a task removes it from the list."""
    task_manager.add_task("Temporary task")
    deleted = task_manager.delete_task(1)
    assert deleted["description"] == "Temporary task"
    assert task_manager.load_tasks() == []
