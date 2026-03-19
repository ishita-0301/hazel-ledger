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

    def next_id(self) -> int:
        return max(self._tasks, default=0) + 1

    def complete(self, task_id: int) -> bool:
        task = self._tasks.get(task_id)
        if task is None:
            return False
        task.status = Status.DONE
        return True

    def update(self, task_id: int, **fields) -> bool:
        task = self._tasks.get(task_id)
        if task is None:
            return False
        for key, value in fields.items():
            setattr(task, key, value)
        return True

    def save(self, path: str) -> None:
        data = [t.to_dict() for t in self.all()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def load(self, path: str) -> None:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        self._tasks = {d["id"]: Task.from_dict(d) for d in data}
