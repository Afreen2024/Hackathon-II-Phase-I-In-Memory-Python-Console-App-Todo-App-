"""
Task Model
Defines the structure and basic operations for task objects in the todo app.
"""

class Task:
    """
    Represents a single task in the todo application.
    
    Attributes:
        id (int): Unique identifier for the task
        description (str): Description of the task
        completed (bool): Completion status of the task
    """
    
    def __init__(self, task_id, description, completed=False):
        """
        Initialize a new task.
        
        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
            completed (bool): Completion status, defaults to False
        """
        self.id = task_id
        self.description = description
        self.completed = completed
    
    def to_dict(self):
        """
        Convert the task object to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }
    
    @staticmethod
    def from_dict(task_dict):
        """
        Create a Task object from a dictionary representation.
        
        Args:
            task_dict (dict): Dictionary representation of a task
            
        Returns:
            Task: Task object created from the dictionary
        """
        return Task(
            task_id=task_dict["id"],
            description=task_dict["description"],
            completed=task_dict.get("completed", False)
        )