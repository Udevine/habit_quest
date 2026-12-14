import json
from datetime import date
from pathlib import Path

from habitquest.models import Habit

DATA_FILE = Path.home() / ".habitquest.json"


def _to_dict(habit: Habit) -> dict:
    return {
        "name": habit.name,
        "created": habit.created.isoformat(),
        "completed_dates": [d.isoformat() for d in habit.completed_dates],
    }


def _from_dict(data: dict) -> Habit:
    return Habit(
        name=data["name"],
        created=date.fromisoformat(data["created"]),
        completed_dates=[date.fromisoformat(d) for d in data["completed_dates"]],
    )


def save_habits(habits: list[Habit], path: Path = DATA_FILE) -> None:
    path.write_text(json.dumps([_to_dict(h) for h in habits], indent=2))


def load_habits(path: Path = DATA_FILE) -> list[Habit]:
    if not path.exists():
        return []
    return [_from_dict(d) for d in json.loads(path.read_text())]
