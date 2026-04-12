"""Filtering helpers over lists of tasks."""
from typing import List

from tasker.models import Task, Status, Priority


def by_status(tasks: List[Task], status: Status) -> List[Task]:
    return [t for t in tasks if t.status == status]


def by_priority(tasks: List[Task], priority: Priority) -> List[Task]:
    return [t for t in tasks if t.priority == priority]


def by_tag(tasks: List[Task], tag: str) -> List[Task]:
    return [t for t in tasks if tag in t.tags]


def search(tasks: List[Task], term: str) -> List[Task]:
    term = term.lower()
    return [t for t in tasks if term in t.title.lower()]


def sort_by_priority(tasks: List[Task]) -> List[Task]:
    return sorted(tasks, key=lambda t: t.priority, reverse=True)


def sort_by_due(tasks: List[Task]) -> List[Task]:
    from datetime import date
    return sorted(tasks, key=lambda t: t.due or date.max)
