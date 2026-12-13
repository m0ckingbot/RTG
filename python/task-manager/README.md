# Task Manager

A desktop task management application built with Python and CustomTkinter, featuring a modern dark interface and persistent local storage.

## Features

- Create, complete and delete tasks.
- Separate pending and completed tasks.
- Scrollable task lists.
- Custom dark-themed interface.
- Persistent JSON storage.
- Unique task identifiers and UTC timestamps.
- Command-line and graphical interfaces.

## Technologies

- Python
- Tkinter & CustomTkinter
- Pillow
- JSON
- Git

## Project Structure

```text
task-manager/
├── assets/
│   └── title.png
├── gui.py
├── main.py
├── task.py
├── storage.py
├── requirements.txt
└── README.md
```

## Installation

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Ensure Tkinter is available in your Python installation.

## Usage

Launch the graphical interface:

```bash
python gui.py
```

Alternatively, launch the command-line interface:

```bash
python main.py
```

## Architecture

| Module | Responsibility |
|---|---|
| `gui.py` | Graphical interface and user interactions |
| `main.py` | Command-line interface |
| `task.py` | Task management and business logic |
| `storage.py` | Data persistence |

The application separates presentation, business logic and data persistence to improve maintainability.

## Limitations

- Local storage only.
- Single-user application.
- Corrupted JSON files are not automatically recovered.

## Author

Mohamed Nour Khedimi

## Preview

![Task Manager Preview](assets/screenshot.png)

