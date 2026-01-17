"""Main entry point for the Todo CLI application.

This module contains the main loop and menu routing logic.
"""

from src.task_manager import TaskManager
from src.cli import (
    display_menu,
    get_menu_choice,
    display_message,
    handle_add_task,
    handle_view_tasks,
    handle_toggle_task,
    handle_update_task,
    handle_delete_task,
)


def main() -> None:
    """Main application entry point.

    Initializes the TaskManager and runs the main menu loop until
    the user chooses to exit.
    """
    manager = TaskManager()

    while True:
        try:
            print()  # Blank line for readability
            display_menu()
            choice = get_menu_choice()

            if choice is None:
                continue

            if choice == 1:
                handle_add_task(manager)
            elif choice == 2:
                handle_view_tasks(manager)
            elif choice == 3:
                handle_update_task(manager)
            elif choice == 4:
                handle_delete_task(manager)
            elif choice == 5:
                handle_toggle_task(manager)
            elif choice == 6:
                display_message("Goodbye!")
                break

        except KeyboardInterrupt:
            print()  # New line after ^C
            display_message("Goodbye!")
            break
        except Exception as e:
            display_message(f"An unexpected error occurred: {e}")
            display_message("Returning to main menu...")


if __name__ == "__main__":
    main()
