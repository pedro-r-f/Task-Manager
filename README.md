# Python To-Do List

A simple command-line To-Do List application developed in Python. The program allows users to manage their daily tasks through a menu-based interface, storing task information in a JSON file.

## Features

- **Add Tasks:** Create new tasks.
- **View Tasks:** Display all registered tasks and their current status.
- **Delete Tasks:** Remove tasks using their index.
- **Edit Tasks:** Modify the name of an existing task.
- **Complete Tasks:** Change a task's status from Pending to Completed.

## Technologies

- Python 3
- JSON
- Built-in `json` module

## Project Structure

```text
python-todo-list/
├── task-manager.py
├── tasks.json  # Generated when the first task is added
└── README.md
```

## Getting Started

### Requirements

- Python 3.x

No external libraries are required.

### Installation

Clone this repository:

```bash
git clone https://github.com/pedro-r-f/Task-Manager.git
```


### Running the Application

Execute the following command:

```bash
python task-manager.py
```

Follow the instructions displayed in the terminal to manage your tasks.

**Note:** Add your first task before using the other task management features, since the JSON file is created when a task is added.

## Data Storage

Tasks are stored locally in a `tasks.json` file.

Each task is represented as a Python dictionary containing two fields:

- `name`: The task description.
- `status`: The current task status (`Pending` or `Completed!`).

Example:

```json
[
    {
        "name": "Study Python",
        "status": "Pending"
    },
    {
        "name": "Practice C",
        "status": "Completed!"
    }
]
```

## Learning Objectives

This project was developed to practice fundamental Python programming concepts, including:

- Functions and modularization.
- Lists and dictionaries.
- Loops and conditional statements.
- Exception handling.
- File handling.
- JSON serialization and deserialization.
- CRUD operations (Create, Read, Update, Delete).

## Future Improvements

- Add task deadlines and priorities.
- Filter tasks by completion status.
- Improve input validation and error handling.
- Organize the application into multiple modules.
- Add automated tests.

Developed as a personal learning project to strengthen Python programming fundamentals.
