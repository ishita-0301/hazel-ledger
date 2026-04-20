from tasker.models import Task, Status
from tasker.store import TaskStore


def test_add_get():
    s = TaskStore()
    s.add(Task(1, "a"))
    assert s.get(1).title == "a"
    assert s.get(99) is None


def test_next_id():
    s = TaskStore()
    assert s.next_id() == 1
    s.add(Task(1, "a"))
    assert s.next_id() == 2


def test_complete_remove():
    s = TaskStore()
    s.add(Task(1, "a"))
    assert s.complete(1)
    assert s.get(1).status == Status.DONE
    assert s.remove(1)
    assert not s.remove(1)


def test_save_load(tmp_path):
    s = TaskStore()
    s.add(Task(1, "a", tags=["x"]))
    path = tmp_path / "tasks.json"
    s.save(str(path))
    s2 = TaskStore()
    s2.load(str(path))
    assert s2.get(1).tags == ["x"]
