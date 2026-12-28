import argparse

from habitquest import db
from habitquest.errors import HabitError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="habitquest", description="Track your habits.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="add a new habit")
    add_parser.add_argument("name", help="habit name (use quotes if it has spaces)")

    done_parser = subparsers.add_parser("done", help="log a habit as done today")
    done_parser.add_argument("name", help="name of an existing habit")

    subparsers.add_parser("list", help="show all habits")
    return parser


def cmd_add(name: str) -> None:
    conn = db.connect()
    habit = db.add_habit(conn, name)
    print(f"Added habit: {habit.name}")


def cmd_done(name: str) -> None:
    conn = db.connect()
    db.log_done(conn, name)
    print(f"Logged '{name}' for today.")


def cmd_list() -> None:
    conn = db.connect()
    rows = db.list_habits(conn)
    if not rows:
        print('No habits yet. Add one with: python -m habitquest add "Read 10 pages"')
        return
    for number, (name, count) in enumerate(rows, start=1):
        streak = db.current_streak(conn, name)
        print(f"{number}. {name} (logged {count} times, streak: {streak} days)")


def main() -> None:
    args = build_parser().parse_args()
    try:
        if args.command == "add":
            cmd_add(args.name)
        elif args.command == "done":
            cmd_done(args.name)
        elif args.command == "list":
            cmd_list()
    except HabitError as error:
        print(f"Error: {error}")
        raise SystemExit(1)
