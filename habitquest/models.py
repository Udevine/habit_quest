from dataclasses import dataclass, field
from datetime import date

from habitquest.errors import HabitError


@dataclass
class Habit:
    name: str
    created: date = field(default_factory=date.today)
    completed_dates: list[date] = field(default_factory=list)

    def __post_init__(self):
        self.name = self.name.strip()
        if not self.name:
            raise HabitError("Habit name cannot be empty.")

    def complete(self, on: date | None = None) -> None:
        on = on or date.today()
        if on in self.completed_dates:
            raise HabitError(f"'{self.name}' is already logged for {on}.")
        self.completed_dates.append(on)
