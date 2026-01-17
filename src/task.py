"""Task entity for the Todo CLI application.

This module defines the Task class that represents a single todo item.
"""


class Task:
    """A single task in the todo list.

    Attributes:
        id: Unique identifier (auto-generated, sequential)
        description: Task content (non-empty string)
        completed: Completion status (default: False)
    """

    def __init__(self, id: int, description: str, completed: bool = False) -> None:
        """Initialize a new Task.

        Args:
            id: Unique identifier for the task
            description: The task description (must not be empty)
            completed: Whether the task is complete (default: False)

        Raises:
            ValueError: If description is empty or whitespace-only
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        self.id = id
        self.description = description.strip()
        self.completed = completed

    def __str__(self) -> str:
        """Return string representation of the task.

        Returns:
            Formatted string with ID, description, and status indicator
        """
        status = "[x]" if self.completed else "[ ]"
        return f"{self.id}  {self.description}  {status}"
