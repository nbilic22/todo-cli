# todo-cli

A simple command-line task manager built with Python and SQLite.

## Features

- Add tasks with priority levels (low, medium, high)
- List all tasks or filter by status
- Mark tasks as done
- Delete tasks
- Data persists between sessions (SQLite)

## Installation

1. Clone the repository
```bash
   git clone https://github.com/nbilic22/todo-cli.git
   cd todo-cli
```

2. Create and activate a virtual environment
```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Mac/Linux
```

3. Install dependencies
```bash
   pip install -r requirements.txt
```

## Usage
```bash
# Add a task
python -m todo.main add "Buy groceries" --priority high

# List all tasks
python -m todo.main list

# List only pending tasks
python -m todo.main list --pending

# List only completed tasks
python -m todo.main list --done

# Mark a task as done
python -m todo.main done 1

# Delete a task
python -m todo.main delete 1
```

## Example
```
○ [1] Buy groceries [high]
○ [2] Read a book [low]
✓ [3] Learn Python [medium]
```

## Running Tests
```bash
pytest tests/
```

## Tech Stack

- Python 3.10+
- [Click](https://click.palletsprojects.com/) — CLI framework
- SQLite — database
- pytest — testing