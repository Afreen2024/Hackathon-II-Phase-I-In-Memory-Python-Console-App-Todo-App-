# API Contract: Main Todo App

## Overview
This document defines the API contract for the Main Todo App, specifying the interface between the user and the application.

## Application Entry Point

### main() function
- **Purpose**: Entry point for the application
- **Input**: None (reads user input from console)
- **Output**: None (writes output to console)
- **Behavior**: Runs the main application loop with menu interface

## Menu Interface

### Display Menu
- **Purpose**: Show the main menu options to the user
- **Input**: None
- **Output**: Prints menu options to console:
  1. Add Task
  2. Delete Task
  3. Update Task
  4. View Tasks
  5. Mark Task Complete
  6. Exit
- **Behavior**: Outputs menu options to console

## Task Operations

### Add Task
- **Purpose**: Add a new task to the task list
- **Input**: Task description (string)
- **Output**: Success message or error message
- **Behavior**: 
  - Prompts user for task description
  - Creates new task with next available ID
  - Sets completion status to False
  - Adds task to global task list
  - Returns success message

### Delete Task
- **Purpose**: Remove a task from the task list
- **Input**: Task ID (integer)
- **Output**: Success message or error message
- **Behavior**:
  - Prompts user for task ID
  - Validates that task exists
  - Removes task from global task list
  - Returns success or error message

### Update Task
- **Purpose**: Modify the description of an existing task
- **Input**: Task ID (integer), new description (string)
- **Output**: Success message or error message
- **Behavior**:
  - Prompts user for task ID and new description
  - Validates that task exists
  - Updates task description
  - Returns success or error message

### View Tasks
- **Purpose**: Display all tasks in the task list
- **Input**: None
- **Output**: Formatted list of tasks or "No tasks" message
- **Behavior**:
  - Iterates through all tasks in global task list
  - Formats and prints each task as "ID:X - Desc (Completed: Yes/No)"
  - If no tasks exist, prints "No tasks"

### Mark Task Complete
- **Purpose**: Toggle the completion status of a task
- **Input**: Task ID (integer)
- **Output**: Success message with new status or error message
- **Behavior**:
  - Prompts user for task ID
  - Validates that task exists
  - Toggles completion status
  - Returns success message with new status

### Exit
- **Purpose**: Terminate the application
- **Input**: None
- **Output**: None
- **Behavior**: Exits the main application loop

## Error Handling

### Invalid Menu Selection
- **Input**: Invalid menu option (not 1-6)
- **Output**: Error message and menu display
- **Behavior**: Prints error message and redisplays menu

### Invalid Task ID
- **Input**: Task ID that doesn't exist
- **Output**: Error message
- **Behavior**: Prints error message and returns to menu

### Invalid Input Type
- **Input**: Non-numeric input where numeric expected
- **Output**: Error message
- **Behavior**: Prints error message and prompts again

## Data Model Contract

### Task Structure
- **Format**: Dictionary with keys: id (int), description (str), completed (bool)
- **Example**: {"id": 1, "description": "Task description", "completed": False}

### Task List Structure
- **Format**: List of task dictionaries
- **Example**: [{"id": 1, "description": "Task 1", "completed": False}, ...]

## Global Variables Contract

### tasks
- **Type**: List of task dictionaries
- **Initial Value**: Empty list []
- **Access**: Read/write by all task operation functions
- **Purpose**: Store all tasks in memory