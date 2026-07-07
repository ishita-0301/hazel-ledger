# CLI Task Manager

A tiny, dependency-free command-line task manager written in Python.

## Features
- Add, list, complete, and remove tasks
- Priorities, tags, and due dates
- JSON persistence
- Zero third-party runtime dependencies

## Install
```bash
pip install -e .
```

## Usage

```bash
tasker add "Write the report" -p 3 -t work -d tomorrow
tasker list
tasker done 1
tasker rm 1
```

## Commands

| Command | Description          |
|---------|----------------------|
| `add`   | Add a new task       |
| `list`  | List all tasks       |
| `done`  | Mark a task complete |
| `rm`    | Remove a task        |
