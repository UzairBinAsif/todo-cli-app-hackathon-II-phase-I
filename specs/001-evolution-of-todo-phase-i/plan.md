# Implementation Plan: Evolution of Todo Phase I

**Branch**: `001-evolution-of-todo-phase-i` | **Date**: 2026-01-17 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-evolution-of-todo-phase-i/spec.md`

## Summary

Phase I implements a minimal in-memory Python console application for task management. The application provides five core CRUD operations (Add, View, Update, Delete, Toggle Status) through a menu-driven CLI interface. All data is stored in memory using Python's built-in data structures with no external dependencies or persistence.

## Technical Context

**Language/Version**: Python 3.x (3.8+ recommended for type hints)
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (Python list of dictionaries)
**Testing**: pytest (for unit and integration tests)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single Python module
**Performance Goals**: N/A (single-user, in-memory, interactive CLI)
**Constraints**: No persistence, no external dependencies, no network
**Scale/Scope**: Single user, runtime-only data, ~50-100 tasks practical limit

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| Simplicity | ✅ PASS | Single module, no external dependencies |
| Test-First | ✅ READY | pytest structure defined, TDD approach |
| CLI Interface | ✅ PASS | Menu-driven stdin/stdout interface |
| No Over-engineering | ✅ PASS | Minimal viable implementation only |

**Gate Status**: ✅ PASSED - Proceed to implementation planning

## Project Structure

### Documentation (this feature)

```text
specs/001-evolution-of-todo-phase-i/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Entity definitions
├── quickstart.md        # Developer guide
├── contracts/
│   └── cli-menu.md      # CLI interaction contracts
└── checklists/
    └── requirements.md  # Validation checklist
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Entry point, main loop
├── task.py              # Task entity class
├── task_manager.py      # Business logic (CRUD operations)
└── cli.py               # CLI display and input handling

tests/
├── __init__.py
├── test_task.py         # Task entity unit tests
├── test_task_manager.py # Business logic unit tests
└── test_cli.py          # CLI integration tests
```

**Structure Decision**: Single project structure with separation of concerns:
- `task.py`: Data entity (what a task IS)
- `task_manager.py`: Operations (what you can DO with tasks)
- `cli.py`: Presentation (how tasks are SHOWN to users)
- `main.py`: Orchestration (how components work TOGETHER)

## Complexity Tracking

> No constitution violations - minimal complexity by design.

| Aspect | Decision | Justification |
|--------|----------|---------------|
| No ORM/DB | In-memory list | Spec constraint: no persistence |
| No frameworks | Standard library | Spec constraint: no dependencies |
| Single module option | 4-file structure | Separation of concerns improves testability |

---

## Architecture Design

### 1. High-Level Application Structure

```
┌─────────────────────────────────────────────────────────────┐
│                        main.py                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                   Main Loop                          │    │
│  │  1. Display menu (cli.py)                           │    │
│  │  2. Get user input (cli.py)                         │    │
│  │  3. Route to operation (task_manager.py)            │    │
│  │  4. Display result (cli.py)                         │    │
│  │  5. Repeat until exit                               │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
┌─────────────┐      ┌─────────────────┐    ┌──────────┐
│   cli.py    │      │ task_manager.py │    │ task.py  │
│             │      │                 │    │          │
│ • display   │◄────►│ • add_task()    │───►│ Task     │
│   menu()    │      │ • get_tasks()   │    │ (entity) │
│ • get_input │      │ • update_task() │    │          │
│ • show_     │      │ • delete_task() │    │ • id     │
│   tasks()   │      │ • toggle_task() │    │ • desc   │
│ • show_     │      │ • find_task()   │    │ • done   │
│   message() │      │                 │    │          │
└─────────────┘      └─────────────────┘    └──────────┘
                              │
                              ▼
                     ┌─────────────────┐
                     │  tasks: list[]  │
                     │  (in-memory)    │
                     │  next_id: int   │
                     └─────────────────┘
```

### 2. In-Memory Data Structures

```python
# Task entity representation
class Task:
    id: int           # Unique identifier (auto-incremented)
    description: str  # Task text (non-empty)
    completed: bool   # Status flag (default: False)

# TaskManager storage
class TaskManager:
    _tasks: list[Task]  # All tasks in insertion order
    _next_id: int       # Counter for ID generation (starts at 1)
```

**Storage Strategy**:
- Tasks stored in a Python list for O(n) lookup by ID
- Simple and appropriate for expected scale (~50-100 tasks)
- No need for dict/hash-based lookup optimization in Phase I

### 3. Task Identification Strategy

```
ID Generation:
┌────────────────────────────────────────────────┐
│ _next_id starts at 1                           │
│                                                │
│ On add_task():                                 │
│   1. new_task.id = _next_id                   │
│   2. _next_id += 1                            │
│   3. Append task to list                      │
│                                                │
│ On delete_task():                              │
│   - Remove task from list                      │
│   - DO NOT reuse ID                           │
│   - DO NOT decrement _next_id                 │
└────────────────────────────────────────────────┘

Example sequence:
  add("Buy milk")     → ID 1
  add("Call mom")     → ID 2
  add("Exercise")     → ID 3
  delete(2)           → Removes "Call mom"
  add("Read book")    → ID 4 (not ID 2!)
```

### 4. CLI Control Flow

```
┌─────────────────────────────────────────────────────────────┐
│                     APPLICATION START                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    MAIN MENU LOOP                            │
│  ┌───────────────────────────────────────────────────────┐  │
│  │              Display Menu Options                      │  │
│  │  1. Add Task  2. View  3. Update  4. Delete           │  │
│  │  5. Toggle Status  6. Exit                            │  │
│  └───────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │              Get User Choice                           │  │
│  │              (validate: 1-6, integer)                  │  │
│  └───────────────────────────────────────────────────────┘  │
│                              │                               │
│            ┌────────┬────────┼────────┬────────┬────────┐   │
│            ▼        ▼        ▼        ▼        ▼        ▼   │
│         ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐     │
│         │ 1  │  │ 2  │  │ 3  │  │ 4  │  │ 5  │  │ 6  │     │
│         │ADD │  │VIEW│  │UPD │  │DEL │  │TOG │  │EXIT│     │
│         └────┘  └────┘  └────┘  └────┘  └────┘  └────┘     │
│            │        │        │        │        │     │      │
│            ▼        ▼        ▼        ▼        ▼     │      │
│         prompt   show     prompt   prompt   prompt   │      │
│         desc     list     ID+desc  ID       ID       │      │
│            │        │        │        │        │     │      │
│            └────────┴────────┴────────┴────────┘     │      │
│                              │                       │      │
│                              ▼                       │      │
│                       Display Result                 │      │
│                       (success/error)                │      │
│                              │                       │      │
│                              └───────────────────────┘      │
│                                         │                    │
└─────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────┐
│                     APPLICATION EXIT                         │
│                     "Goodbye!"                               │
└─────────────────────────────────────────────────────────────┘
```

### 5. Separation of Responsibilities

| Module | Responsibility | Does NOT Handle |
|--------|----------------|-----------------|
| `task.py` | Define Task entity, validation | Storage, display, user input |
| `task_manager.py` | CRUD operations, ID generation, task lookup | User interaction, formatting |
| `cli.py` | Display formatting, user input parsing, messages | Business logic, data storage |
| `main.py` | Application lifecycle, routing, error recovery | Any specific operation logic |

**Dependency Direction**:
```
main.py → cli.py → (displays data from) → task_manager.py → task.py
                                               ↓
                                        (stores in memory)
```

### 6. Error Handling Strategy

```
┌─────────────────────────────────────────────────────────────┐
│                    ERROR HANDLING LAYERS                     │
└─────────────────────────────────────────────────────────────┘

Layer 1: INPUT VALIDATION (cli.py)
├── Non-numeric menu choice → "Invalid choice. Please enter 1-6."
├── Non-numeric ID → "Error: Please enter a valid numeric ID."
└── Empty description → "Error: Task description cannot be empty."

Layer 2: BUSINESS VALIDATION (task_manager.py)
├── Task not found → raises TaskNotFoundError
├── Empty description → raises ValidationError
└── Returns result objects (success/failure)

Layer 3: RECOVERY (main.py)
├── Catches all exceptions
├── Displays user-friendly message
├── Returns to main menu (never crashes)
└── No stack traces shown to user

┌─────────────────────────────────────────────────────────────┐
│                    ERROR FLOW EXAMPLE                        │
│                                                              │
│  User enters "abc" for task ID                              │
│      ↓                                                       │
│  cli.get_task_id() catches ValueError                       │
│      ↓                                                       │
│  Returns None, displays "Please enter valid numeric ID"     │
│      ↓                                                       │
│  main.py receives None, skips operation                     │
│      ↓                                                       │
│  Loop continues, menu displayed again                       │
└─────────────────────────────────────────────────────────────┘
```

**Error Categories**:

| Error Type | Source | User Message | Recovery |
|------------|--------|--------------|----------|
| Invalid menu choice | cli.py | "Invalid choice. Please enter a number between 1 and 6." | Re-show menu |
| Non-numeric ID | cli.py | "Error: Please enter a valid numeric ID." | Return to menu |
| Task not found | task_manager.py | "Error: Task with ID {id} not found." | Return to menu |
| Empty description | cli.py | "Error: Task description cannot be empty." | Return to menu |
| Empty list operation | task_manager.py | "No tasks to {operation}." | Return to menu |

---

## Implementation Phases

### Phase 1: Core Entity (task.py)
- Task class with id, description, completed
- String representation for debugging
- Validation in constructor (non-empty description)

### Phase 2: Business Logic (task_manager.py)
- TaskManager class with internal list storage
- add_task() - creates task with auto-ID
- get_all_tasks() - returns list copy
- find_task(id) - returns Task or None
- update_task(id, description) - modifies description
- delete_task(id) - removes from list
- toggle_task(id) - flips completed status

### Phase 3: User Interface (cli.py)
- display_menu() - prints menu options
- get_menu_choice() - reads and validates 1-6
- get_task_description() - reads non-empty string
- get_task_id() - reads and validates integer
- display_tasks(tasks) - formats task list
- display_message(text) - prints feedback

### Phase 4: Integration (main.py)
- Initialize TaskManager
- Main loop: menu → input → route → result → repeat
- Handle exit condition
- Wrap operations in try/except for robustness

---

## Test Strategy

### Unit Tests (test_task.py, test_task_manager.py)

| Test Case | Module | Description |
|-----------|--------|-------------|
| test_task_creation | task.py | Valid task created with defaults |
| test_task_empty_description | task.py | Rejects empty description |
| test_add_task_increments_id | task_manager.py | IDs auto-increment |
| test_delete_does_not_reuse_id | task_manager.py | Deleted ID not reused |
| test_find_nonexistent_task | task_manager.py | Returns None for missing ID |
| test_toggle_changes_status | task_manager.py | Flips completed flag |
| test_update_task_description | task_manager.py | Description changes |

### Integration Tests (test_cli.py)

| Test Case | Description |
|-----------|-------------|
| test_full_add_view_flow | Add task, view list, verify shown |
| test_add_update_delete_flow | Full CRUD cycle |
| test_invalid_input_recovery | Bad input doesn't crash app |
| test_empty_list_handling | Operations on empty list |

---

## Artifacts Generated

| Artifact | Status | Path |
|----------|--------|------|
| Implementation Plan | ✅ Complete | `specs/001-evolution-of-todo-phase-i/plan.md` |
| Data Model | ✅ Complete | `specs/001-evolution-of-todo-phase-i/data-model.md` |
| CLI Contracts | ✅ Complete | `specs/001-evolution-of-todo-phase-i/contracts/cli-menu.md` |
| Research | ✅ Complete | `specs/001-evolution-of-todo-phase-i/research.md` |
| Quickstart | 📝 To Update | `specs/001-evolution-of-todo-phase-i/quickstart.md` |

---

## Next Steps

Run `/sp.tasks` to generate the task breakdown for implementation.
