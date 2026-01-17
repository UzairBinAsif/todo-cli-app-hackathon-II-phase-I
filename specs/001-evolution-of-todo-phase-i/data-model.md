# Data Model: Evolution of Todo Phase I

**Date**: 2026-01-17
**Related**: [plan.md](./plan.md) | [spec.md](./spec.md)

## Entities

### Task

The core entity representing a single todo item.

```python
class Task:
    """A single task in the todo list."""

    id: int           # Unique identifier (auto-generated, sequential)
    description: str  # Task content (non-empty string)
    completed: bool   # Completion status (default: False)
```

#### Fields

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| `id` | `int` | Unique, positive, auto-generated | N/A | Sequential identifier starting at 1 |
| `description` | `str` | Non-empty, no max length | N/A | The task text entered by user |
| `completed` | `bool` | N/A | `False` | Whether task is marked complete |

#### Validation Rules

1. **id**: Must be a positive integer, assigned by TaskManager
2. **description**: Must not be empty or whitespace-only
3. **completed**: Boolean only (no nullable states)

#### State Transitions

```
                    ┌─────────────────┐
                    │                 │
                    ▼                 │
┌──────────┐    ┌──────────┐    ┌──────────┐
│  CREATE  │───►│INCOMPLETE│◄──►│ COMPLETE │
│  (new)   │    │completed │    │completed │
│          │    │ = False  │    │ = True   │
└──────────┘    └──────────┘    └──────────┘
                    │
                    ▼
              ┌──────────┐
              │ DELETED  │
              │(removed) │
              └──────────┘
```

- **Create**: New task starts as incomplete
- **Toggle**: User can switch between complete/incomplete
- **Delete**: Task is removed from list entirely

#### String Representation

```python
def __str__(self) -> str:
    status = "[x]" if self.completed else "[ ]"
    return f"{self.id}  {self.description}  {status}"
```

---

### TaskManager

The storage and operations manager for tasks.

```python
class TaskManager:
    """Manages the collection of tasks in memory."""

    _tasks: list[Task]  # All tasks in insertion order
    _next_id: int       # Counter for ID generation
```

#### Fields

| Field | Type | Initial Value | Description |
|-------|------|---------------|-------------|
| `_tasks` | `list[Task]` | `[]` | In-memory storage |
| `_next_id` | `int` | `1` | Next ID to assign |

#### Operations

| Operation | Input | Output | Side Effects |
|-----------|-------|--------|--------------|
| `add_task(description)` | `str` | `Task` | Increments `_next_id`, appends to `_tasks` |
| `get_all_tasks()` | None | `list[Task]` | None (returns copy) |
| `find_task(id)` | `int` | `Task \| None` | None |
| `update_task(id, description)` | `int, str` | `bool` | Modifies task in place |
| `delete_task(id)` | `int` | `bool` | Removes from `_tasks` |
| `toggle_task(id)` | `int` | `bool` | Flips `completed` flag |
| `is_empty()` | None | `bool` | None |

---

## Storage Strategy

### In-Memory Implementation

```python
# Conceptual storage structure
tasks: list[Task] = [
    Task(id=1, description="Buy groceries", completed=False),
    Task(id=2, description="Finish report", completed=True),
    Task(id=3, description="Call mom", completed=False),
]
next_id: int = 4  # Next task will get ID 4
```

### Characteristics

| Property | Value | Notes |
|----------|-------|-------|
| Persistence | None | Lost on application exit |
| Lookup complexity | O(n) | Linear scan by ID |
| Insert complexity | O(1) | Append to list |
| Delete complexity | O(n) | Find + remove |
| Memory limit | ~RAM | Practical limit ~1000 tasks |

### Why List (not Dict)?

For Phase I scale (~50-100 tasks):
- List is simpler to implement
- O(n) lookup is acceptable
- Preserves insertion order naturally
- No premature optimization needed

---

## Relationships

```
┌────────────────────────────────────────┐
│            TaskManager                  │
│  ┌────────────────────────────────────┐│
│  │         _tasks: list[Task]         ││
│  │  ┌──────┐ ┌──────┐ ┌──────┐       ││
│  │  │Task 1│ │Task 2│ │Task 3│ ...   ││
│  │  └──────┘ └──────┘ └──────┘       ││
│  └────────────────────────────────────┘│
│                                        │
│  _next_id: int                        │
└────────────────────────────────────────┘
```

- **Cardinality**: TaskManager → Task (1:N)
- **Ownership**: TaskManager owns all Task instances
- **Lifetime**: Tasks exist only while TaskManager exists

---

## Constraints Summary

| Constraint | Enforcement | Error |
|------------|-------------|-------|
| Non-empty description | `Task.__init__`, `TaskManager.add_task` | `ValueError` |
| Unique ID | `TaskManager._next_id` counter | N/A (guaranteed) |
| Valid ID for operations | `TaskManager.find_task` | Returns `None` |

---

## Example Scenarios

### Scenario 1: Add Three Tasks, Delete Middle

```
Initial: _tasks=[], _next_id=1

add("Buy milk")    → Task(1, "Buy milk", False)
                     _tasks=[Task1], _next_id=2

add("Call mom")    → Task(2, "Call mom", False)
                     _tasks=[Task1, Task2], _next_id=3

add("Exercise")    → Task(3, "Exercise", False)
                     _tasks=[Task1, Task2, Task3], _next_id=4

delete(2)          → True
                     _tasks=[Task1, Task3], _next_id=4 (unchanged!)

add("Read book")   → Task(4, "Read book", False)
                     _tasks=[Task1, Task3, Task4], _next_id=5
```

### Scenario 2: Toggle Status

```
Task(1, "Buy milk", False)

toggle(1) → Task(1, "Buy milk", True)   # Now complete
toggle(1) → Task(1, "Buy milk", False)  # Back to incomplete
```
