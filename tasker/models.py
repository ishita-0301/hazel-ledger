"""Task domain models."""
from dataclasses import dataclass, field
from datetime import date
from enum import IntEnum
from typing import List, Optional


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4


class Status(IntEnum):
    TODO = 0
    DOING = 1
    DONE = 2


@dataclass
class Task:
    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO
    tags: List[str] = field(default_factory=list)
    due: Optional[date] = None

    def is_overdue(self, today: Optional[date] = None) -> bool:
        """True if the task has a past due date and isn't done."""
        if self.due is None or self.status == Status.DONE:
            return False
        return self.due < (today or date.today())

    def to_dict(self) -> dict:
        return {
            "id": self.id, "title": self.title,
            "priority": int(self.priority), "status": int(self.status),
            "tags": list(self.tags),
            "due": self.due.isoformat() if self.due else None,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "Task":
        due = date.fromisoformat(d["due"]) if d.get("due") else None
        return cls(id=d["id"], title=d["title"],
                   priority=Priority(d.get("priority", 2)),
                   status=Status(d.get("status", 0)),
                   tags=list(d.get("tags", [])), due=due)
