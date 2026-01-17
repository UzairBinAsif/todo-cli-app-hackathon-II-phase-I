"""TaskManager for the Todo CLI application.

This module provides the TaskManager class that handles all CRUD operations
for tasks, storing them in memory.
"""

from src.task import Task


class TaskManager:
    """Manages the collection of tasks in memory.

    Attributes:
        _tasks: List of all tasks in insertion order
        _next_id: Counter for ID generation (starts at 1)
    """

    def __init__(self) -> None:
        """Initialize an empty TaskManager."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> Task:
        """Add a new task to the list.

        Args:
            description: The task description (must not be empty)

        Returns:
            The newly created Task with auto-generated ID

        Raises:
            ValueError: If description is empty
        """
        task = Task(id=self._next_id, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            A copy of the tasks list
        """
        return self._tasks.copy()

    def find_task(self, task_id: int) -> Task | None:
        """Find a task by its ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            The Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def is_empty(self) -> bool:
        """Check if the task list is empty.

        Returns:
            True if no tasks exist, False otherwise
        """
        return len(self._tasks) == 0

    def toggle_task(self, task_id: int) -> bool:
        """Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if task was found and toggled, False otherwise
        """
        task = self.find_task(task_id)
        if task is None:
            return False
        task.completed = not task.completed
        return True

    def update_task(self, task_id: int, description: str) -> bool:
        """Update a task's description.

        Args:
            task_id: The ID of the task to update
            description: The new description (must not be empty)

        Returns:
            True if task was found and updated, False otherwise

        Raises:
            ValueError: If description is empty
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task = self.find_task(task_id)
        if task is None:
            return False
        task.description = description.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task from the list.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was found and deleted, False otherwise
        """
        task = self.find_task(task_id)
        if task is None:
            return False
        self._tasks.remove(task)
        return True
