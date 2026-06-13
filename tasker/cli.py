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


def cmd_list(store: TaskStore) -> str:
    return format_table(store.all())


def cmd_done(store: TaskStore, task_id: int) -> bool:
    return store.complete(task_id)


def cmd_rm(store: TaskStore, task_id: int) -> bool:
    return store.remove(task_id)


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = TaskStore()
    if args.command == "add":
        task = cmd_add(store, args)
        print("added #%d: %s" % (task.id, task.title))
    elif args.command == "list":
        print(cmd_list(store))
    elif args.command == "done":
        print("done" if cmd_done(store, args.id) else "not found")
    elif args.command == "rm":
        print("removed" if cmd_rm(store, args.id) else "not found")
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
