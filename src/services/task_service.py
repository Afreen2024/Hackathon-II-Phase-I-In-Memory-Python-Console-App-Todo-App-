"""
Task Service
Handles all task-related operations such as adding, deleting, updating,
viewing, and marking tasks as complete/incomplete.
"""

import sys
import os
# Add the src directory to the path so we can import from models
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from models.task import Task


def add_task(tasks, description):
    """
    Add a new task to the task list.
    
    Args:
        tasks (list): The global task list
        description (str): Description of the new task
        
    Returns:
        bool: True if task was added successfully, False otherwise
    """
    if not description or not isinstance(description, str):
        return False
    
    # Validate description length
    if len(description) > 500:
        print("Error: Task description is too long (max 500 characters)")
        return False
    
    # Determine the next available ID
    next_id = 1
    if tasks:
        next_id = max(task['id'] for task in tasks) + 1
    
    # Create new task dictionary
    new_task = {
        "id": next_id,
        "description": description,
        "completed": False
    }
    
    tasks.append(new_task)
    print(f"Task added successfully with ID: {next_id}")
    return True


def delete_task(tasks, task_id):
    """
    Delete a task by its ID.
    
    Args:
        tasks (list): The global task list
        task_id (int): ID of the task to delete
        
    Returns:
        bool: True if task was deleted successfully, False otherwise
    """
    try:
        # Find and remove the task with the given ID
        for i, task in enumerate(tasks):
            if task['id'] == task_id:
                tasks.pop(i)
                print(f"Task with ID {task_id} deleted successfully")
                return True
        print(f"Error: Task with ID {task_id} not found")
        return False
    except Exception as e:
        print(f"Error deleting task: {str(e)}")
        return False


def update_task(tasks, task_id, new_description):
    """
    Update the description of a task by its ID.
    
    Args:
        tasks (list): The global task list
        task_id (int): ID of the task to update
        new_description (str): New description for the task
        
    Returns:
        bool: True if task was updated successfully, False otherwise
    """
    if not new_description or not isinstance(new_description, str):
        print("Error: Invalid task description")
        return False
    
    # Validate description length
    if len(new_description) > 500:
        print("Error: Task description is too long (max 500 characters)")
        return False
    
    try:
        # Find and update the task with the given ID
        for task in tasks:
            if task['id'] == task_id:
                old_description = task['description']
                task['description'] = new_description
                print(f"Task with ID {task_id} updated successfully")
                return True
        print(f"Error: Task with ID {task_id} not found")
        return False
    except Exception as e:
        print(f"Error updating task: {str(e)}")
        return False


def view_tasks(tasks):
    """
    Display all tasks in the task list.
    
    Args:
        tasks (list): The global task list
    """
    if not tasks:
        print("No tasks")
        return
    
    for task in tasks:
        status = "Yes" if task['completed'] else "No"
        print(f"ID:{task['id']} - {task['description']} (Completed: {status})")


def mark_task_complete(tasks, task_id):
    """
    Toggle the completion status of a task by its ID.
    
    Args:
        tasks (list): The global task list
        task_id (int): ID of the task to mark as complete/incomplete
        
    Returns:
        bool: True if task status was toggled successfully, False otherwise
    """
    try:
        # Find and toggle the completion status of the task with the given ID
        for task in tasks:
            if task['id'] == task_id:
                task['completed'] = not task['completed']
                status = "complete" if task['completed'] else "incomplete"
                print(f"Task with ID {task_id} marked as {status}")
                return True
        print(f"Error: Task with ID {task_id} not found")
        return False
    except Exception as e:
        print(f"Error marking task complete: {str(e)}")
        return False