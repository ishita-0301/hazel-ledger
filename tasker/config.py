"""Runtime configuration for tasker."""
import os

APP_NAME = "tasker"
DEFAULT_FILENAME = "tasks.json"


def data_dir() -> str:
    """Directory where task data is stored (respects TASKER_HOME)."""
    return os.environ.get("TASKER_HOME") or os.path.join(
        os.path.expanduser("~"), ".tasker")


def data_path() -> str:
    return os.path.join(data_dir(), DEFAULT_FILENAME)
