# Tasks: Evolution of Todo Phase I

**Input**: Design documents from `/specs/001-evolution-of-todo-phase-i/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-menu.md
**Date**: 2026-01-17
**Branch**: `001-evolution-of-todo-phase-i`

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Exact file paths included in descriptions

## Path Conventions (Single Project)

```
src/
├── __init__.py
├── main.py
├── task.py
├── task_manager.py
└── cli.py

tests/
├── __init__.py
├── test_task.py
├── test_task_manager.py
└── test_cli.py
```

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and basic configuration

**Reference**: [plan.md - Project Structure](./plan.md#project-structure)

- [x] T001 Create `src/` directory structure with `__init__.py` at `src/__init__.py`
- [x] T002 [P] Create `tests/` directory structure with `__init__.py` at `tests/__init__.py`
- [x] T003 [P] Create `requirements-dev.txt` with pytest dependency at repository root

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Core Entity & Storage)

**Purpose**: Implement Task entity and TaskManager - required by ALL user stories

**Reference**: [data-model.md - Entities](./data-model.md#entities), [plan.md - In-Memory Data Structures](./plan.md#2-in-memory-data-structures)

**⚠️ CRITICAL**: No user story can be implemented until this phase is complete

### Task Entity

- [x] T004 Create Task class with `id`, `description`, `completed` fields in `src/task.py`
  - **Preconditions**: T001 complete
  - **Output**: Task class with `__init__`, `__str__` methods
  - **Spec Reference**: [spec.md - Key Entities](./spec.md#key-entities)

- [x] T005 Add description validation (non-empty) to Task class in `src/task.py`
  - **Preconditions**: T004 complete
  - **Output**: ValueError raised for empty/whitespace descriptions
  - **Spec Reference**: [spec.md - FR-008](./spec.md#functional-requirements)

### TaskManager (Storage & Operations)

- [x] T006 Create TaskManager class with `_tasks` list and `_next_id` counter in `src/task_manager.py`
  - **Preconditions**: T004 complete
  - **Output**: TaskManager with initialized empty storage
  - **Spec Reference**: [data-model.md - TaskManager](./data-model.md#taskmanager)

- [x] T007 Implement `add_task(description)` method in `src/task_manager.py`
  - **Preconditions**: T006 complete
  - **Output**: Creates Task with auto-incremented ID, appends to list, returns Task
  - **Spec Reference**: [plan.md - ID Generation](./plan.md#3-task-identification-strategy)

- [x] T008 Implement `get_all_tasks()` method in `src/task_manager.py`
  - **Preconditions**: T006 complete
  - **Output**: Returns copy of tasks list
  - **Spec Reference**: [data-model.md - Operations](./data-model.md#operations)

- [x] T009 Implement `find_task(id)` method in `src/task_manager.py`
  - **Preconditions**: T006 complete
  - **Output**: Returns Task if found, None otherwise
  - **Spec Reference**: [spec.md - FR-007](./spec.md#functional-requirements)

- [x] T010 Implement `is_empty()` method in `src/task_manager.py`
  - **Preconditions**: T006 complete
  - **Output**: Returns True if no tasks, False otherwise
  - **Spec Reference**: [spec.md - Edge Cases](./spec.md#edge-cases)

**Checkpoint**: Task entity and basic TaskManager ready - user story implementation can begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks to the todo list

**Reference**: [spec.md - User Story 1](./spec.md#user-story-1---add-task-priority-p1)

**Independent Test**: Start app → Select "Add Task" → Enter description → Verify success message and ID returned

### CLI Input Functions

- [x] T011 [US1] Create `get_task_description()` function in `src/cli.py`
  - **Preconditions**: T001 complete
  - **Output**: Prompts user, returns non-empty string or None on empty input
  - **Spec Reference**: [contracts/cli-menu.md - Add Task](./contracts/cli-menu.md#1-add-task)

- [x] T012 [US1] Add empty description validation in `get_task_description()` in `src/cli.py`
  - **Preconditions**: T011 complete
  - **Output**: Prints error message, returns None for empty input
  - **Spec Reference**: [spec.md - FR-008](./spec.md#functional-requirements)

### CLI Output Functions

- [x] T013 [US1] Create `display_message(text)` function in `src/cli.py`
  - **Preconditions**: T001 complete
  - **Output**: Prints formatted message to stdout
  - **Spec Reference**: [contracts/cli-menu.md - Success Output](./contracts/cli-menu.md#1-add-task)

### Add Task Handler

- [x] T014 [US1] Create `handle_add_task(manager)` function in `src/cli.py`
  - **Preconditions**: T007, T011, T012, T013 complete
  - **Output**: Gets description via CLI, calls manager.add_task(), displays success with ID
  - **Spec Reference**: [spec.md - User Story 1 Acceptance Scenarios](./spec.md#user-story-1---add-task-priority-p1)

**Checkpoint**: Add Task feature complete and independently testable

---

## Phase 4: User Story 2 - View Task List (Priority: P1) 🎯 MVP

**Goal**: Users can see all their tasks with ID, description, and status

**Reference**: [spec.md - User Story 2](./spec.md#user-story-2---view-task-list-priority-p1)

**Independent Test**: Add tasks → Select "View Tasks" → Verify all tasks displayed with correct format

### View Tasks Display

- [x] T015 [US2] Create `display_tasks(tasks)` function in `src/cli.py`
  - **Preconditions**: T004 complete
  - **Output**: Formats and prints task list with ID, Description, Status columns
  - **Spec Reference**: [contracts/cli-menu.md - View Tasks](./contracts/cli-menu.md#2-view-tasks)

- [x] T016 [US2] Handle empty list case in `display_tasks()` in `src/cli.py`
  - **Preconditions**: T015 complete
  - **Output**: Prints "Todo list is empty. Add a task to get started!"
  - **Spec Reference**: [contracts/cli-menu.md - If no tasks](./contracts/cli-menu.md#2-view-tasks)

### View Tasks Handler

- [x] T017 [US2] Create `handle_view_tasks(manager)` function in `src/cli.py`
  - **Preconditions**: T008, T015, T016 complete
  - **Output**: Gets all tasks from manager, displays formatted list
  - **Spec Reference**: [spec.md - User Story 2 Acceptance Scenarios](./spec.md#user-story-2---view-task-list-priority-p1)

**Checkpoint**: View Tasks feature complete - users can now add and view tasks

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status

**Reference**: [spec.md - User Story 3](./spec.md#user-story-3---mark-task-completeincomplete-priority-p2)

**Independent Test**: Add task → Mark complete → View (verify [x]) → Mark incomplete → View (verify [ ])

### TaskManager Toggle Method

- [x] T018 [US3] Implement `toggle_task(id)` method in `src/task_manager.py`
  - **Preconditions**: T009 complete
  - **Output**: Flips completed flag, returns True if found, False otherwise
  - **Spec Reference**: [data-model.md - Operations](./data-model.md#operations)

### CLI ID Input

- [x] T019 [US3] Create `get_task_id(prompt)` function in `src/cli.py`
  - **Preconditions**: T001 complete
  - **Output**: Prompts user, returns integer ID or None on invalid input
  - **Spec Reference**: [contracts/cli-menu.md - Invalid ID Input](./contracts/cli-menu.md#invalid-id-input)

- [x] T020 [US3] Add non-numeric validation in `get_task_id()` in `src/cli.py`
  - **Preconditions**: T019 complete
  - **Output**: Prints error "Please enter a valid numeric ID", returns None
  - **Spec Reference**: [spec.md - Edge Cases](./spec.md#edge-cases)

### Toggle Handler

- [x] T021 [US3] Create `handle_toggle_task(manager)` function in `src/cli.py`
  - **Preconditions**: T010, T018, T019, T020 complete
  - **Output**: Checks empty list, gets ID, toggles task, displays appropriate message
  - **Spec Reference**: [contracts/cli-menu.md - Mark Complete/Incomplete](./contracts/cli-menu.md#5-mark-completeincomplete)

- [x] T022 [US3] Add empty list check in `handle_toggle_task()` in `src/cli.py`
  - **Preconditions**: T021 complete
  - **Output**: Returns immediately with "No tasks to mark." if list empty
  - **Spec Reference**: [spec.md - Edge Cases - Empty List Operations](./spec.md#edge-cases)

- [x] T023 [US3] Add task not found error handling in `handle_toggle_task()` in `src/cli.py`
  - **Preconditions**: T021 complete
  - **Output**: Prints "Error: Task with ID {id} not found."
  - **Spec Reference**: [contracts/cli-menu.md - Non-existent ID](./contracts/cli-menu.md#non-existent-id)

**Checkpoint**: Toggle status feature complete

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Users can modify task descriptions

**Reference**: [spec.md - User Story 4](./spec.md#user-story-4---update-task-priority-p2)

**Independent Test**: Add task → Update description → View list → Verify new description shown

### TaskManager Update Method

- [x] T024 [US4] Implement `update_task(id, description)` method in `src/task_manager.py`
  - **Preconditions**: T009 complete
  - **Output**: Updates description if task found, returns True/False
  - **Spec Reference**: [data-model.md - Operations](./data-model.md#operations)

### Update Handler

- [x] T025 [US4] Create `handle_update_task(manager)` function in `src/cli.py`
  - **Preconditions**: T010, T011, T019, T024 complete
  - **Output**: Checks empty, gets ID, gets new description, updates task, displays result
  - **Spec Reference**: [contracts/cli-menu.md - Update Task](./contracts/cli-menu.md#3-update-task)

- [x] T026 [US4] Add empty list check in `handle_update_task()` in `src/cli.py`
  - **Preconditions**: T025 complete
  - **Output**: Returns immediately with "No tasks to update." if list empty
  - **Spec Reference**: [spec.md - Edge Cases](./spec.md#edge-cases)

- [x] T027 [US4] Add empty description validation in `handle_update_task()` in `src/cli.py`
  - **Preconditions**: T025 complete
  - **Output**: Prints error "Task description cannot be empty." for empty input
  - **Spec Reference**: [spec.md - Edge Cases - Empty Description Update](./spec.md#edge-cases)

- [x] T028 [US4] Add task not found error handling in `handle_update_task()` in `src/cli.py`
  - **Preconditions**: T025 complete
  - **Output**: Prints "Error: Task with ID {id} not found."
  - **Spec Reference**: [contracts/cli-menu.md - Error Output (invalid ID)](./contracts/cli-menu.md#3-update-task)

**Checkpoint**: Update task feature complete

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Users can remove tasks from the list

**Reference**: [spec.md - User Story 5](./spec.md#user-story-5---delete-task-priority-p2)

**Independent Test**: Add task → Note ID → Delete it → View list → Verify task removed

### TaskManager Delete Method

- [x] T029 [US5] Implement `delete_task(id)` method in `src/task_manager.py`
  - **Preconditions**: T009 complete
  - **Output**: Removes task from list if found, returns True/False
  - **Spec Reference**: [data-model.md - Operations](./data-model.md#operations)

### Delete Handler

- [x] T030 [US5] Create `handle_delete_task(manager)` function in `src/cli.py`
  - **Preconditions**: T010, T019, T029 complete
  - **Output**: Checks empty, gets ID, deletes task, displays result
  - **Spec Reference**: [contracts/cli-menu.md - Delete Task](./contracts/cli-menu.md#4-delete-task)

- [x] T031 [US5] Add empty list check in `handle_delete_task()` in `src/cli.py`
  - **Preconditions**: T030 complete
  - **Output**: Returns immediately with "No tasks to delete." if list empty
  - **Spec Reference**: [spec.md - Edge Cases](./spec.md#edge-cases)

- [x] T032 [US5] Add task not found error handling in `handle_delete_task()` in `src/cli.py`
  - **Preconditions**: T030 complete
  - **Output**: Prints "Error: Task with ID {id} not found."
  - **Spec Reference**: [contracts/cli-menu.md - Error Output](./contracts/cli-menu.md#4-delete-task)

**Checkpoint**: Delete task feature complete

---

## Phase 8: Application Shell (Menu & Main Loop)

**Purpose**: Implement main menu display and application control flow

**Reference**: [plan.md - CLI Control Flow](./plan.md#4-cli-control-flow), [contracts/cli-menu.md - Main Menu](./contracts/cli-menu.md#main-menu-display)

### Menu Display

- [x] T033 Create `display_menu()` function in `src/cli.py`
  - **Preconditions**: T001 complete
  - **Output**: Prints formatted menu with 6 options as per contract
  - **Spec Reference**: [contracts/cli-menu.md - Main Menu Display](./contracts/cli-menu.md#main-menu-display)

### Menu Input

- [x] T034 Create `get_menu_choice()` function in `src/cli.py`
  - **Preconditions**: T001 complete
  - **Output**: Prompts user, returns integer 1-6 or None on invalid input
  - **Spec Reference**: [contracts/cli-menu.md - Invalid Menu Selection](./contracts/cli-menu.md#invalid-menu-selection)

- [x] T035 Add invalid menu choice error handling in `get_menu_choice()` in `src/cli.py`
  - **Preconditions**: T034 complete
  - **Output**: Prints "Invalid choice. Please enter a number between 1 and 6."
  - **Spec Reference**: [spec.md - FR-003](./spec.md#functional-requirements)

### Main Loop

- [x] T036 Create `main()` function with main loop in `src/main.py`
  - **Preconditions**: T006 complete (TaskManager available)
  - **Output**: Initializes TaskManager, loops displaying menu until exit
  - **Spec Reference**: [plan.md - Main Loop](./plan.md#1-high-level-application-structure)

- [x] T037 Implement menu choice routing in `main()` in `src/main.py`
  - **Preconditions**: T014, T017, T021, T025, T030, T033, T034, T036 complete
  - **Output**: Routes choices 1-5 to handlers, 6 to exit
  - **Spec Reference**: [spec.md - FR-002](./spec.md#functional-requirements)

### Exit Handling

- [x] T038 Implement exit handler (choice 6) in `src/main.py`
  - **Preconditions**: T036 complete
  - **Output**: Prints "Goodbye!" and terminates cleanly
  - **Spec Reference**: [contracts/cli-menu.md - Exit](./contracts/cli-menu.md#6-exit)

### Entry Point

- [x] T039 Add `if __name__ == "__main__"` block in `src/main.py`
  - **Preconditions**: T036 complete
  - **Output**: Allows direct execution via `python src/main.py`
  - **Spec Reference**: [spec.md - FR-001](./spec.md#functional-requirements)

**Checkpoint**: Complete application shell - all features connected and working

---

## Phase 9: Polish & Error Recovery

**Purpose**: Add robust error handling and edge case coverage

**Reference**: [plan.md - Error Handling Strategy](./plan.md#6-error-handling-strategy)

- [x] T040 Add try/except wrapper around main loop in `src/main.py`
  - **Preconditions**: T036 complete
  - **Output**: Catches unexpected exceptions, prints user-friendly message, continues loop
  - **Spec Reference**: [spec.md - SC-002](./spec.md#measurable-outcomes)

- [x] T041 Add KeyboardInterrupt handling in `src/main.py`
  - **Preconditions**: T040 complete
  - **Output**: Catches Ctrl+C, prints "Goodbye!" and exits gracefully
  - **Spec Reference**: [plan.md - Error Recovery](./plan.md#6-error-handling-strategy)

**Checkpoint**: Application is production-ready for Phase I requirements

---

## Dependencies

### Task Dependencies Graph

```
Phase 1 (Setup)
  T001 ─┬─► T004 (Task class)
        │     ↓
  T002 ─┘   T005 (validation)
        │     ↓
  T003 ─┘   T006 (TaskManager) ─┬─► T007 (add_task)
                                ├─► T008 (get_all_tasks)
                                ├─► T009 (find_task) ─┬─► T018 (toggle)
                                │                     ├─► T024 (update)
                                │                     └─► T029 (delete)
                                └─► T010 (is_empty)

Phase 3-7 (User Stories) - Can run in parallel after Phase 2
  US1 (Add): T011-T014
  US2 (View): T015-T017
  US3 (Toggle): T018-T023
  US4 (Update): T024-T028
  US5 (Delete): T029-T032

Phase 8 (Shell): T033-T039 (requires all handlers)
Phase 9 (Polish): T040-T041 (requires T036)
```

### User Story Independence

| Story | Dependencies | Can Start After |
|-------|-------------|-----------------|
| US1 (Add) | T007, T001 | Phase 2 |
| US2 (View) | T008, T004 | Phase 2 |
| US3 (Toggle) | T009, T010, T018 | Phase 2 |
| US4 (Update) | T009, T010, T024 | Phase 2 |
| US5 (Delete) | T009, T010, T029 | Phase 2 |

---

## Parallel Execution Opportunities

### Within Phase 1
```
T001 ──┐
T002 ──┼── (all parallel)
T003 ──┘
```

### Within Phase 2 (after T004)
```
T005 ──┐
T006 ──┴── T007, T008, T009, T010 (sequential after T006)
```

### User Stories (after Phase 2)
```
US1 (T011-T014) ──┐
US2 (T015-T017) ──┼── (all parallel)
US3 (T018-T023) ──┤
US4 (T024-T028) ──┤
US5 (T029-T032) ──┘
```

---

## Implementation Strategy

### MVP Scope (Minimum Viable Product)
**Complete Phase 1 + Phase 2 + US1 + US2 + Phase 8 (minimal)**

This delivers:
- Add tasks
- View all tasks
- Working menu loop

### Incremental Delivery Order
1. **MVP**: Setup → Foundational → Add → View → Basic Shell
2. **+Toggle**: US3 (Mark Complete/Incomplete)
3. **+Update**: US4 (Edit descriptions)
4. **+Delete**: US5 (Remove tasks)
5. **+Polish**: Error recovery and edge cases

---

## Summary

| Phase | Task Count | Description |
|-------|------------|-------------|
| Phase 1: Setup | 3 | Project structure |
| Phase 2: Foundational | 7 | Task entity and TaskManager |
| Phase 3: US1 Add | 4 | Add task feature |
| Phase 4: US2 View | 3 | View tasks feature |
| Phase 5: US3 Toggle | 6 | Toggle completion status |
| Phase 6: US4 Update | 5 | Update task description |
| Phase 7: US5 Delete | 4 | Delete task feature |
| Phase 8: Shell | 7 | Menu and main loop |
| Phase 9: Polish | 2 | Error handling |
| **Total** | **41** | Complete Phase I |

---

## Validation Checklist

- [x] All tasks follow format: `- [ ] T### [P?] [US?] Description with file path`
- [x] Tasks organized by user story for independent implementation
- [x] Each user story has independent test criteria
- [x] Preconditions and references included
- [x] File paths specified for all implementation tasks
- [x] No new features beyond Phase I specification
- [x] No references to future phases
- [x] All 5 user stories covered (Add, View, Toggle, Update, Delete)
- [x] All edge cases from spec addressed
- [x] Parallel opportunities identified
