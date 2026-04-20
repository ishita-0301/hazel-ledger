"""Render tasks for the terminal."""
from typing import List

from tasker.models import Task, Priority

_SYMBOLS = {0: "[ ]", 1: "[~]", 2: "[x]"}


def format_task(task: Task) -> str:
    mark = _SYMBOLS.get(int(task.status), "[ ]")
    tags = (" " + " ".join("#" + t for t in task.tags)) if task.tags else ""
    return "%s %3d %s%s" % (mark, task.id, task.title, tags)


def format_table(tasks: List[Task]) -> str:
    return "\n".join(format_task(t) for t in tasks)


_COLORS = {
    Priority.LOW: "\033[37m", Priority.MEDIUM: "\033[36m",
    Priority.HIGH: "\033[33m", Priority.URGENT: "\033[31m",
}
_RESET = "\033[0m"


def colorize(task: Task) -> str:
    return _COLORS.get(task.priority, "") + format_task(task) + _RESET


def priority_label(priority: Priority) -> str:
    return priority.name.title()
