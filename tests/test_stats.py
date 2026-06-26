from tasker.models import Task, Status
from tasker.stats import status_counts, completion_rate, tag_frequency


def _sample():
    return [
        Task(1, "a", status=Status.DONE, tags=["x"]),
        Task(2, "b", status=Status.TODO, tags=["x", "y"]),
    ]


def test_status_counts():
    counts = status_counts(_sample())
    assert counts["DONE"] == 1 and counts["TODO"] == 1


def test_completion_rate():
    assert completion_rate(_sample()) == 0.5
    assert completion_rate([]) == 0.0


def test_tag_frequency():
    assert tag_frequency(_sample())["x"] == 2
