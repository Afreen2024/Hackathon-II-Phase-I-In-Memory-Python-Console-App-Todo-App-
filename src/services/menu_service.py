"""
Menu Service
Handles the display and navigation of the main menu for the todo application.
"""


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\nTodo App Menu:")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Update Task")
    print("4. View Tasks")
    print("5. Mark Task Complete")
    print("6. Exit")
    print()


def get_user_choice():
    """
    Get and validate the user's menu choice.
    
    Returns:
        int: The user's menu choice (1-6) or None if invalid
    """
    try:
        choice = int(input("Enter your choice (1-6): "))
        if 1 <= choice <= 6:
            return choice
        else:
            print("Error: Please enter a number between 1 and 6")
            return None
    except ValueError:
        print("Error: Please enter a valid number")
        return None