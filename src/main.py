#!/usr/bin/env python3
"""
Main Todo App
A console-based todo application with menu-driven interface allowing users to
add, delete, update, view, and mark tasks as complete.
"""

# Global task list - stores all tasks as dictionaries
tasks = []

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.menu_service import display_menu, get_user_choice
from services.task_service import add_task, delete_task, update_task, view_tasks, mark_task_complete


def main():
    """Main application entry point with menu loop"""
    print("Welcome to the Todo App!")

    while True:
        # Display menu and handle user input
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            # Add Task
            description = input("Enter task description: ")
            add_task(tasks, description)
        elif choice == 2:
            # Delete Task
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(tasks, task_id)
            except ValueError:
                print("Error: Please enter a valid task ID (number)")
        elif choice == 3:
            # Update Task
            try:
                task_id = int(input("Enter task ID to update: "))
                new_description = input("Enter new task description: ")
                update_task(tasks, task_id, new_description)
            except ValueError:
                print("Error: Please enter a valid task ID (number)")
        elif choice == 4:
            # View Tasks
            view_tasks(tasks)
        elif choice == 5:
            # Mark Task Complete
            try:
                task_id = int(input("Enter task ID to mark complete/incomplete: "))
                mark_task_complete(tasks, task_id)
            except ValueError:
                print("Error: Please enter a valid task ID (number)")
        elif choice == 6:
            # Exit
            print("Thank you for using the Todo App. Goodbye!")
            break
        else:
            # Invalid choice handled by get_user_choice, but adding this for safety
            if choice is not None:
                print("Invalid choice. Please select a number between 1 and 6.")


if __name__ == "__main__":
    main()