"""CLI module for the Todo application.

This module handles all user interface interactions including menu display,
user input, and output formatting.
"""

from src.task import Task
from src.task_manager import TaskManager


# =============================================================================
# Menu Display and Input
# =============================================================================

def display_menu() -> None:
    """Display the main menu options."""
    print("========== TODO APP ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print("==============================")


def get_menu_choice() -> int | None:
    """Get and validate menu choice from user.

    Returns:
        Integer 1-6 if valid, None if invalid input
    """
    try:
        choice = int(input("Enter your choice (1-6): "))
        if 1 <= choice <= 6:
            return choice
        print("Invalid choice. Please enter a number between 1 and 6.")
        return None
    except ValueError:
        print("Invalid choice. Please enter a number between 1 and 6.")
        return None


# =============================================================================
# Common Input Functions
# =============================================================================

def get_task_description() -> str | None:
    """Get task description from user.

    Returns:
        Non-empty description string, or None if empty input
    """
    description = input("Enter task description: ").strip()
    if not description:
        print("Error: Task description cannot be empty.")
        return None
    return description


def get_task_id(prompt: str) -> int | None:
    """Get task ID from user.

    Args:
        prompt: The prompt message to display

    Returns:
        Integer ID if valid, None if invalid input
    """
    try:
        return int(input(prompt))
    except ValueError:
        print("Error: Please enter a valid numeric ID.")
        return None


# =============================================================================
# Output Functions
# =============================================================================

def display_message(text: str) -> None:
    """Display a message to the user.

    Args:
        text: The message to display
    """
    print(text)


def display_tasks(tasks: list[Task]) -> None:
    """Display the task list in formatted output.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("Todo list is empty. Add a task to get started!")
        return

    print("========== YOUR TASKS ==========")
    print(f"{'ID':<6}{'Description':<30}{'Status':<8}")
    print(f"{'--':<6}{'-----------':<30}{'------':<8}")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{task.id:<6}{task.description:<30}{status:<8}")
    print("================================")


# =============================================================================
# Handler Functions (User Stories)
# =============================================================================

def handle_add_task(manager: TaskManager) -> None:
    """Handle the Add Task operation (US1).

    Args:
        manager: The TaskManager instance
    """
    description = get_task_description()
    if description is None:
        return

    task = manager.add_task(description)
    display_message(f"Task added successfully! (ID: {task.id})")


def handle_view_tasks(manager: TaskManager) -> None:
    """Handle the View Tasks operation (US2).

    Args:
        manager: The TaskManager instance
    """
    tasks = manager.get_all_tasks()
    display_tasks(tasks)


def handle_toggle_task(manager: TaskManager) -> None:
    """Handle the Mark Complete/Incomplete operation (US3).

    Args:
        manager: The TaskManager instance
    """
    if manager.is_empty():
        display_message("No tasks to mark.")
        return

    task_id = get_task_id("Enter task ID to toggle status: ")
    if task_id is None:
        return

    # Get current state before toggle to determine message
    task = manager.find_task(task_id)
    if task is None:
        display_message(f"Error: Task with ID {task_id} not found.")
        return

    was_completed = task.completed
    manager.toggle_task(task_id)

    if was_completed:
        display_message(f"Task {task_id} marked as incomplete!")
    else:
        display_message(f"Task {task_id} marked as complete!")


def handle_update_task(manager: TaskManager) -> None:
    """Handle the Update Task operation (US4).

    Args:
        manager: The TaskManager instance
    """
    if manager.is_empty():
        display_message("No tasks to update.")
        return

    task_id = get_task_id("Enter task ID to update: ")
    if task_id is None:
        return

    # Check if task exists before asking for new description
    if manager.find_task(task_id) is None:
        display_message(f"Error: Task with ID {task_id} not found.")
        return

    description = input("Enter new description: ").strip()
    if not description:
        display_message("Error: Task description cannot be empty.")
        return

    manager.update_task(task_id, description)
    display_message(f"Task {task_id} updated successfully!")


def handle_delete_task(manager: TaskManager) -> None:
    """Handle the Delete Task operation (US5).

    Args:
        manager: The TaskManager instance
    """
    if manager.is_empty():
        display_message("No tasks to delete.")
        return

    task_id = get_task_id("Enter task ID to delete: ")
    if task_id is None:
        return

    if manager.delete_task(task_id):
        display_message(f"Task {task_id} deleted successfully!")
    else:
        display_message(f"Error: Task with ID {task_id} not found.")
