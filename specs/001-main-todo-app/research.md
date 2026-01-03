# Research: Main Todo App

## Overview
This document captures research findings for the Main Todo App implementation, resolving all NEEDS CLARIFICATION markers from the feature specification.

## Research Tasks Completed

### 1. Task Persistence Decision
**Question**: Should the application persist tasks between sessions or only maintain them in memory during the current session?

**Decision**: In-memory storage only
**Rationale**: Aligns with the constitution's simplicity principle and the feature specification which mentions "Global tasks = [] (list of dicts)" indicating in-memory storage. This keeps the implementation simple and focused on core functionality.
**Alternatives considered**: 
- File-based persistence (JSON, CSV)
- Database storage (SQLite)
- In-memory only (selected)

### 2. Task Dictionary Fields
**Question**: What specific fields should be included in each task dictionary?

**Decision**: ID, description, completion status
**Rationale**: These are the minimum required fields to implement all specified functionality (Add, Delete, Update, View, Mark Complete). This aligns with the constitution's simplicity principle.
**Alternatives considered**:
- ID, description, completion status (selected)
- ID, description, completion status, creation date
- ID, description, completion status, priority level

## Technology Decisions

### Python Implementation
**Decision**: Pure Python 3 implementation with standard libraries only
**Rationale**: As specified in the constitution and feature requirements, no external dependencies should be used.
**Alternatives considered**: 
- Python with external libraries (rejected to maintain simplicity)
- Other languages (rejected as Python was specified)

### Menu Navigation
**Decision**: Console-based menu with numbered options (1-6) using if-elif structure
**Rationale**: Directly specified in the feature requirements: "Console loop with menu: 1.Add, 2.Delete, 3.Update, 4.View, 5.Mark, 6.Exit. Use while loop, input() for choices."
**Alternatives considered**:
- GUI interface (rejected as console interface was specified)
- Command-line arguments (rejected as menu interface was specified)
- Web interface (rejected as console interface was specified)

### Error Handling
**Decision**: Try-except blocks for input validation and error handling
**Rationale**: Directly specified in the feature requirements: "Error handling: Try-except for inputs."
**Alternatives considered**: 
- Manual validation without try-except (rejected as try-except was specified)
- Different error handling patterns (rejected as try-except was specified)

## Architecture Patterns

### Data Model
**Decision**: Global list of dictionaries for task storage
**Rationale**: Directly specified in the feature requirements: "Global tasks = [] (list of dicts)."
**Structure**: Each task dictionary contains:
- id: integer identifier
- description: string description
- completed: boolean completion status

### Application Flow
**Decision**: While loop with menu-driven interface
**Rationale**: Directly specified in the feature requirements: "Use while loop, input() for choices. Run until exit."
**Flow**: Display menu → Get user input → Process selection → Loop until exit option selected

## Implementation Approach

### Separation of Concerns
**Decision**: Separate modules for different concerns
- main.py: Application entry point and menu loop
- models/task.py: Task data model
- services/task_service.py: Task operations (add, delete, update, etc.)
- services/menu_service.py: Menu navigation logic
- lib/utils.py: Utility functions

**Rationale**: Maintains clean code organization while keeping the implementation simple as per the constitution.

## Security Considerations

### Input Validation
**Decision**: Validate user inputs to prevent errors and ensure data integrity
**Rationale**: Required for a user-friendly interface as specified in the constitution
**Approach**: Use try-except blocks to handle invalid inputs gracefully

## Performance Considerations

### Memory Usage
**Decision**: In-memory storage with reasonable limits
**Rationale**: As an in-memory application, performance will be optimal for small to medium task lists
**Limitation**: Application will not scale to very large numbers of tasks due to memory constraints