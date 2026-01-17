# CLI Interaction Flow: Todo App Phase I

## Main Menu Display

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

## Operation Flows

### 1. Add Task
**Input**: User selects option 1
**Prompt**: "Enter task description: "
**Validation**: Description must not be empty
**Success Output**: "Task added successfully! (ID: {id})"
**Error Output**: "Error: Task description cannot be empty."
**Return**: Main menu

### 2. View Tasks
**Input**: User selects option 2
**If tasks exist**:
```
========== YOUR TASKS ==========
ID    Description                    Status
--    -----------                    ------
1     Buy groceries                  [ ]
2     Finish report                  [x]
3     Call mom                       [ ]
================================
```
**If no tasks**:
```
Todo list is empty. Add a task to get started!
```
**Return**: Main menu

### 3. Update Task
**Input**: User selects option 3
**If list empty**: "No tasks to update." → Return to menu
**Prompt 1**: "Enter task ID to update: "
**Validation**: ID must exist
**Prompt 2**: "Enter new description: "
**Validation**: Description must not be empty
**Success Output**: "Task {id} updated successfully!"
**Error Output (invalid ID)**: "Error: Task with ID {id} not found."
**Error Output (empty desc)**: "Error: Task description cannot be empty."
**Return**: Main menu

### 4. Delete Task
**Input**: User selects option 4
**If list empty**: "No tasks to delete." → Return to menu
**Prompt**: "Enter task ID to delete: "
**Validation**: ID must exist
**Success Output**: "Task {id} deleted successfully!"
**Error Output**: "Error: Task with ID {id} not found."
**Return**: Main menu

### 5. Mark Complete/Incomplete
**Input**: User selects option 5
**If list empty**: "No tasks to mark." → Return to menu
**Prompt**: "Enter task ID to toggle status: "
**Validation**: ID must exist
**Success Output (to complete)**: "Task {id} marked as complete!"
**Success Output (to incomplete)**: "Task {id} marked as incomplete!"
**Error Output**: "Error: Task with ID {id} not found."
**Return**: Main menu

### 6. Exit
**Input**: User selects option 6
**Output**: "Goodbye!"
**Action**: Terminate application

## Error Handling

### Invalid Menu Selection
**Trigger**: User enters non-numeric or out-of-range value
**Output**: "Invalid choice. Please enter a number between 1 and 6."
**Return**: Main menu

### Invalid ID Input
**Trigger**: User enters non-numeric value when ID is requested
**Output**: "Error: Please enter a valid numeric ID."
**Return**: Main menu

### Non-existent ID
**Trigger**: User enters numeric ID that doesn't exist
**Output**: "Error: Task with ID {id} not found."
**Return**: Main menu

## Display Format Conventions
- Status indicators: `[ ]` = Incomplete, `[x]` = Complete
- Task IDs are displayed as integers
- Descriptions are displayed as-is (no truncation for Phase I)
- Menu loop continues until Exit is selected
