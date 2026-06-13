"""Aggregate statistics over a task list."""
from collections import Counter
from typing import Dict, List

from tasker.models import Task, Status


def status_counts(tasks: List[Task]) -> Dict[str, int]:
    counts = Counter(t.status.name for t in tasks)
    return {s.name: counts.get(s.name, 0) for s in Status}


def completion_rate(tasks: List[Task]) -> float:
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.status == Status.DONE)
    return round(done / len(tasks), 3)


def tag_frequency(tasks: List[Task]) -> Dict[str, int]:
    counts: Counter = Counter()
    for task in tasks:
        counts.update(task.tags)
    return dict(counts)
