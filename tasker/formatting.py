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
