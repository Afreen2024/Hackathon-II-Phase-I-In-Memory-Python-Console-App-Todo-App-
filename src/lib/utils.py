"""
Utility Functions
Provides common utility functions for the todo application.
"""


def get_task_by_id(tasks, task_id):
    """
    Find and return a task by its ID.
    
    Args:
        tasks (list): The global task list
        task_id (int): ID of the task to find
        
    Returns:
        dict: The task dictionary if found, None otherwise
    """
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


def is_valid_task_id(tasks, task_id):
    """
    Check if a task ID exists in the task list.
    
    Args:
        tasks (list): The global task list
        task_id (int): ID to check
        
    Returns:
        bool: True if the task ID exists, False otherwise
    """
    return get_task_by_id(tasks, task_id) is not None