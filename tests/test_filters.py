from tasker.models import Task, Status, Priority
from tasker.filters import (
    by_status, by_priority, by_tag, search, sort_by_priority,
)


def _sample():
    return [
        Task(1, "alpha", Priority.LOW, Status.TODO, ["home"]),
        Task(2, "beta", Priority.HIGH, Status.DONE, ["work"]),
        Task(3, "gamma", Priority.HIGH, Status.TODO, ["work"]),
    ]


def test_by_status():
    assert len(by_status(_sample(), Status.TODO)) == 2


def test_by_priority():
    assert len(by_priority(_sample(), Priority.HIGH)) == 2


def test_by_tag():
    assert len(by_tag(_sample(), "work")) == 2


def test_search():
    assert search(_sample(), "ALP")[0].id == 1


def test_sort_by_priority():
    assert sort_by_priority(_sample())[0].priority == Priority.HIGH
