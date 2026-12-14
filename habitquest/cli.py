import argparse

from habitquest.errors import HabitError
from habitquest.models import Habit
from habitquest.storage import load_habits, save_habits


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="habitquest", description="Track your habits.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="add a new habit")
    add_parser.add_argument("name", help="habit name (use quotes if it has spaces)")

    subparsers.add_parser("list", help="show all habits")
    return parser


def cmd_add(name: str) -> None:
    habit = Habit(name)  # strips the name and raises HabitError if it is empty
    habits = load_habits()
    if any(h.name.lower() == habit.name.lower() for h in habits):
        raise HabitError(f"'{habit.name}' already exists.")
    habits.append(habit)
    save_habits(habits)
    print(f"Added habit: {habit.name}")


def cmd_list() -> None:
    habits = load_habits()
    if not habits:
        print('No habits yet. Add one with: python -m habitquest add "Read 10 pages"')
        return
    for number, habit in enumerate(habits, start=1):
        print(f"{number}. {habit.name} (logged {len(habit.completed_dates)} times)")


def main() -> None:
    args = build_parser().parse_args()
    try:
        if args.command == "add":
            cmd_add(args.name)
        elif args.command == "list":
            cmd_list()
    except HabitError as error:
        print(f"Error: {error}")
        raise SystemExit(1)