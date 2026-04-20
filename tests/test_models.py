from datetime import date, timedelta

from tasker.models import Task, Priority, Status


def test_defaults():
    t = Task(1, "write report")
    assert t.priority == Priority.MEDIUM
    assert t.status == Status.TODO
    assert t.tags == []


def test_overdue():
    past = date.today() - timedelta(days=1)
    assert Task(1, "x", due=past).is_overdue()
    assert not Task(2, "y", due=past, status=Status.DONE).is_overdue()


def test_roundtrip():
    t = Task(3, "z", Priority.HIGH, Status.DOING, ["a", "b"], date(2025, 1, 1))
    assert Task.from_dict(t.to_dict()) == t
