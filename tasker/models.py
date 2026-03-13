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
