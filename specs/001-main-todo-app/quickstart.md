# Quickstart Guide: Main Todo App

## Overview
This guide provides instructions for getting started with the Main Todo App, a console-based application for managing tasks.

## Prerequisites
- Python 3.6 or higher installed on your system
- Basic familiarity with command-line interfaces

## Running the Application

### 1. Clone or Download the Project
```bash
# If using Git
git clone <repository-url>
cd <project-directory>

# Or download and extract the project files
```

### 2. Navigate to the Source Directory
```bash
cd src
```

### 3. Run the Application
```bash
python main.py
```

## Using the Application

### Main Menu
Once the application starts, you'll see the main menu:
```
Todo App Menu:
1. Add Task
2. Delete Task
3. Update Task
4. View Tasks
5. Mark Task Complete
6. Exit
```

### Available Options

#### 1. Add Task
- Select option 1 from the menu
- Enter the task description when prompted
- The task will be added with a unique ID and "incomplete" status

#### 2. Delete Task
- Select option 2 from the menu
- Enter the ID of the task you want to delete
- The task will be removed from the list

#### 3. Update Task
- Select option 3 from the menu
- Enter the ID of the task you want to update
- Enter the new description for the task
- The task description will be updated

#### 4. View Tasks
- Select option 4 from the menu
- All tasks will be displayed in the format: "ID:X - Desc (Completed: Yes/No)"
- If no tasks exist, "No tasks" will be displayed

#### 5. Mark Task Complete
- Select option 5 from the menu
- Enter the ID of the task you want to mark
- The completion status will toggle (complete/incomplete)
- A confirmation message will be displayed

#### 6. Exit
- Select option 6 from the menu
- The application will terminate

## Example Workflow

1. Start the application: `python main.py`
2. Add a task: Select option 1, enter "Buy groceries"
3. View tasks: Select option 4, see "ID:1 - Buy groceries (Completed: No)"
4. Mark task complete: Select option 5, enter ID 1
5. View tasks: Select option 4, see "ID:1 - Buy groceries (Completed: Yes)"
6. Exit: Select option 6

## Error Handling
- If you enter an invalid menu option, an error message will appear and the menu will be displayed again
- If you enter an invalid task ID, an error message will appear and you'll be returned to the menu
- If you enter non-numeric input where a number is expected, an error message will appear
- Task descriptions are limited to 500 characters

## Troubleshooting

### Application won't start
- Ensure Python 3.6+ is installed
- Run from the correct directory containing main.py

### Menu not responding
- Ensure you're entering numbers 1-6 for menu options
- Check that your input doesn't contain extra spaces

### Task operations not working
- Verify the task ID exists before trying to update or delete
- Ensure you're following the prompts correctly

## Features Implemented

All functional requirements from the specification have been implemented:
- FR-001: Main menu with 6 options is displayed
- FR-002: Application runs in a while loop until exit is selected
- FR-003: Menu selections are processed using if-elif statements
- FR-004: Tasks are stored in a global list of dictionaries
- FR-005: Try-except blocks are used for error handling
- FR-006: Invalid menu selections are handled gracefully
- FR-007: All 5 task operations are accessible from the main menu
- FR-008: User inputs are validated for task IDs and other required fields
- FR-009: Clear feedback is provided to users after each operation
- FR-010: Application terminates gracefully when user selects "Exit"