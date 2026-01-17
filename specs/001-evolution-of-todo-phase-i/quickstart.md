# Quickstart: Evolution of Todo Phase I

**Date**: 2026-01-17
**Related**: [plan.md](./plan.md) | [spec.md](./spec.md)

## Prerequisites

- Python 3.8 or higher
- No additional dependencies required

## Running the Application

```bash
# From repository root
python -m src.main

# Or directly
python src/main.py
```

## Menu Options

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

| Option | Action | Input Required |
|--------|--------|----------------|
| 1 | Add a new task | Task description |
| 2 | View all tasks | None |
| 3 | Update task text | Task ID, new description |
| 4 | Delete a task | Task ID |
| 5 | Toggle complete status | Task ID |
| 6 | Exit application | None |

## Example Session

```
========== TODO APP ==========
1. Add Task
...
Enter your choice (1-6): 1
Enter task description: Buy groceries
Task added successfully! (ID: 1)

Enter your choice (1-6): 1
Enter task description: Call mom
Task added successfully! (ID: 2)

Enter your choice (1-6): 2
========== YOUR TASKS ==========
ID    Description                    Status
--    -----------                    ------
1     Buy groceries                  [ ]
2     Call mom                       [ ]
================================

Enter your choice (1-6): 5
Enter task ID to toggle status: 1
Task 1 marked as complete!

Enter your choice (1-6): 2
========== YOUR TASKS ==========
ID    Description                    Status
--    -----------                    ------
1     Buy groceries                  [x]
2     Call mom                       [ ]
================================

Enter your choice (1-6): 6
Goodbye!
```

## Important Notes

- **Data is NOT saved** - All tasks are lost when you exit
- Task IDs are never reused after deletion
- Empty descriptions are not allowed

## Running Tests

```bash
# Install pytest (one-time)
pip install pytest

# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test file
pytest tests/test_task_manager.py
```

## Project Structure

```
src/
├── __init__.py          # Package marker
├── main.py              # Entry point
├── task.py              # Task entity
├── task_manager.py      # Business logic
└── cli.py               # User interface

tests/
├── __init__.py
├── test_task.py
├── test_task_manager.py
└── test_cli.py
```

## Development Workflow (TDD)

1. Write a failing test in `tests/`
2. Run `pytest` to confirm it fails
3. Implement minimal code in `src/`
4. Run `pytest` to confirm it passes
5. Refactor if needed
6. Repeat

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run from repository root with `-m` flag |
| Invalid input error | Enter numbers only for menu/ID prompts |
| Task not found | Check ID exists with "View Tasks" first |
