# src/storage.py
from typing import List, Optional
from models import Task

class TaskStorage:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Creates a new task and adds it to the list."""
        new_task = Task(
            id=self.next_id,
            title=title,
            description=description,
            status="pending"
        )
        self.tasks.append(new_task)
        self.next_id += 1
        return new_task

    def get_all_tasks(self) -> List[Task]:
        """Returns the list of all tasks."""
        return self.tasks

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by ID. Returns True if deleted, False if not found."""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i)
                return True
        return False

    def update_task(self, task_id: int, new_title: str = None, new_desc: str = None) -> bool:
        """Updates task title or description."""
        task = self.get_task_by_id(task_id)
        if task:
            if new_title:
                task.title = new_title
            if new_desc:
                task.description = new_desc
            return True
        return False

    def toggle_complete(self, task_id: int) -> bool:
        """Marks task as completed or pending."""
        task = self.get_task_by_id(task_id)
        if task:
            if task.status == "pending":
                task.status = "completed"
            else:
                task.status = "pending"
            return True
        return False

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Helper to find a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None