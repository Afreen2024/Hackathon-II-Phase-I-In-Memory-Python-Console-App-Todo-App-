# Data Model: Main Todo App

## Overview
This document defines the data model for the Main Todo App, specifying the structure of tasks and their relationships.

## Task Entity

### Fields
- **id** (integer): Unique identifier for each task
  - Auto-incremented when new tasks are added
  - Required field
  - Positive integer values only

- **description** (string): Text description of the task
  - Required field
  - Can contain any valid string characters
  - Maximum length: 500 characters (to prevent overly long descriptions)

- **completed** (boolean): Completion status of the task
  - Required field
  - Default value: False (new tasks are incomplete by default)
  - True = completed, False = incomplete

### Example Task Object
```python
{
    "id": 1,
    "description": "Complete the project proposal",
    "completed": False
}
```

## Task List Structure

### Global Task List
- **Variable name**: `tasks`
- **Type**: List of dictionaries
- **Initial value**: Empty list `[]`
- **Access**: Global variable accessible by all functions that need to manipulate tasks

### Example Task List
```python
tasks = [
    {
        "id": 1,
        "description": "Complete the project proposal",
        "completed": False
    },
    {
        "id": 2,
        "description": "Schedule team meeting",
        "completed": True
    }
]
```

## Validation Rules

### ID Validation
- Must be a positive integer
- Must be unique within the task list
- New tasks receive the next available ID (max existing ID + 1)

### Description Validation
- Must not be empty or None
- Must be a string
- Should be less than 500 characters
- Can contain special characters and spaces

### Completion Status Validation
- Must be a boolean value (True or False)
- Default value for new tasks is False

## State Transitions

### Task Completion
- Initial state: `completed: False`
- Action: Mark task as complete
- Result: `completed: True`

### Task Incompletion
- Initial state: `completed: True`
- Action: Mark task as incomplete
- Result: `completed: False`

## Operations

### Add Task
- Creates a new task dictionary with provided description
- Assigns the next available ID
- Sets completion status to False by default
- Appends the new task to the global task list

### Delete Task
- Removes a task from the global task list by ID
- Validates that the ID exists before deletion
- Returns success or failure status

### Update Task
- Modifies the description of an existing task by ID
- Validates that the ID exists before updating
- Returns success or failure status

### Mark Complete/Incomplete
- Toggles the completion status of an existing task by ID
- Validates that the ID exists before updating
- Returns success or failure status

### View Tasks
- Returns the entire task list
- Returns empty list if no tasks exist