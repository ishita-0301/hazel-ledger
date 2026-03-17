"""In-memory task store with JSON persistence."""
import json
from typing import Dict, List, Optional

from tasker.models import Task, Status


class TaskStore:
    """Holds tasks keyed by id."""

    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}

    def add(self, task: Task) -> Task:
        self._tasks[task.id] = task
        return task

    def get(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def all(self) -> List[Task]:
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def remove(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None
