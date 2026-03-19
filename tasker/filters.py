"""Filtering helpers over lists of tasks."""
from typing import List

from tasker.models import Task, Status, Priority


def by_status(tasks: List[Task], status: Status) -> List[Task]:
    return [t for t in tasks if t.status == status]


def by_priority(tasks: List[Task], priority: Priority) -> List[Task]:
    return [t for t in tasks if t.priority == priority]


def by_tag(tasks: List[Task], tag: str) -> List[Task]:
    return [t for t in tasks if tag in t.tags]
