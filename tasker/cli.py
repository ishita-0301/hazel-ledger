"""Command-line interface for tasker."""
import argparse

from tasker.store import TaskStore
from tasker.models import Task, Priority
from tasker.dates import parse_due
from tasker.formatting import format_table


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tasker",
                                     description="A tiny task manager.")
    sub = parser.add_subparsers(dest="command")

    add = sub.add_parser("add", help="add a task")
    add.add_argument("title")
    add.add_argument("-p", "--priority", type=int, default=2)
    add.add_argument("-t", "--tag", action="append", default=[])
    add.add_argument("-d", "--due")

    sub.add_parser("list", help="list tasks")
    done = sub.add_parser("done", help="mark a task done")
    done.add_argument("id", type=int)
    rm = sub.add_parser("rm", help="remove a task")
    rm.add_argument("id", type=int)
    return parser


def cmd_add(store: TaskStore, args) -> Task:
    due = parse_due(args.due) if args.due else None
    task = Task(store.next_id(), args.title, Priority(args.priority),
                tags=list(args.tag), due=due)
    return store.add(task)
