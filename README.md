# Todo CLI App

A simple, in-memory command-line todo list application built with Python. This is Phase I of the "Evolution of Todo" project - a minimal viable product focusing on core task management functionality.

## Features

- **Add Task** - Create new tasks with auto-generated unique IDs
- **View Tasks** - Display all tasks with ID, description, and completion status
- **Update Task** - Modify task descriptions
- **Delete Task** - Remove tasks from the list
- **Mark Complete/Incomplete** - Toggle task completion status
- **Error Handling** - Graceful handling of invalid inputs

## Requirements

- Python 3.8+

## Quick Start

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/todo-cli-app.git
cd todo-cli-app

# Run the application
python -m src.main
```

## Usage

When you run the application, you'll see the main menu:

```
========== TODO APP ==========
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
==============================
Enter your choice (1-6):
```

### Adding Tasks

```
Enter your choice (1-6): 1
Enter task description: Buy groceries
Task added successfully! (ID: 1)
```

### Viewing Tasks

```
Enter your choice (1-6): 2
========== YOUR TASKS ==========
ID    Description                   Status
--    -----------                   ------
1     Buy groceries                 [ ]
2     Call mom                      [ ]
3     Finish report                 [x]
================================
```

### Marking Task Complete/Incomplete

```
Enter your choice (1-6): 5
Enter task ID to toggle status: 1
Task 1 marked as complete!
```

### Updating a Task

```
Enter your choice (1-6): 3
Enter task ID to update: 1
Enter new description: Buy groceries and vegetables
Task 1 updated successfully!
```

### Deleting a Task

```
Enter your choice (1-6): 4
Enter task ID to delete: 2
Task 2 deleted successfully!
```

### Error Handling

The app handles various error cases gracefully:

```
# Invalid menu choice
Enter your choice (1-6): 7
Invalid choice. Please enter a number between 1 and 6.

# Empty task list
Enter your choice (1-6): 2
Todo list is empty. Add a task to get started!

# Non-existent task ID
Enter task ID to toggle status: 99
Error: Task with ID 99 not found.

# Empty description
Enter task description:
Error: Task description cannot be empty.

# Non-numeric ID
Enter task ID to delete: abc
Error: Please enter a valid numeric ID.
```

## Project Structure

```
todo-cli-app/
├── src/
│   ├── __init__.py
│   ├── main.py          # Application entry point
│   ├── task.py          # Task entity class
│   ├── task_manager.py  # Business logic (CRUD operations)
│   └── cli.py           # CLI display and input handling
├── tests/
│   └── __init__.py
├── specs/               # Feature specifications
├── requirements-dev.txt # Development dependencies
└── README.md
```

## Limitations (Phase I)

- **No persistence** - All tasks are lost when the application exits
- **Single user** - No authentication or multi-user support
- **In-memory only** - No database or file storage

## License

MIT
