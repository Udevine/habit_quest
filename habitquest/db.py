import sqlite3
from datetime import date, timedelta
from pathlib import Path

from habitquest.errors import HabitError
from habitquest.models import Habit

DB_FILE = Path.home() / ".habitquest.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS habits (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL UNIQUE COLLATE NOCASE,
    created TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS logs (
    id       INTEGER PRIMARY KEY,
    habit_id INTEGER NOT NULL REFERENCES habits(id),
    done_on  TEXT NOT NULL,
    UNIQUE (habit_id, done_on)
);
"""


def connect(path: Path = DB_FILE) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def add_habit(conn: sqlite3.Connection, name: str) -> Habit:
    habit = Habit(name)  # strips the name, raises HabitError if empty
    try:
        with conn:  # commits if the block succeeds
            conn.execute(
                "INSERT INTO habits (name, created) VALUES (?, ?)",
                (habit.name, habit.created.isoformat()),
            )
    except sqlite3.IntegrityError:
        raise HabitError(f"'{habit.name}' already exists.") from None
    return habit


def log_done(conn: sqlite3.Connection, name: str, on: date | None = None) -> None:
    on = on or date.today()
    row = conn.execute("SELECT id FROM habits WHERE name = ?", (name.strip(),)).fetchone()
    if row is None:
        raise HabitError(f"No habit named '{name}'.")
    try:
        with conn:
            conn.execute(
                "INSERT INTO logs (habit_id, done_on) VALUES (?, ?)",
                (row[0], on.isoformat()),
            )
    except sqlite3.IntegrityError:
        raise HabitError(f"'{name}' is already logged for {on}.") from None


def list_habits(conn: sqlite3.Connection) -> list[tuple[str, int]]:
    return conn.execute(
        """
        SELECT h.name, COUNT(l.id)
        FROM habits h
        LEFT JOIN logs l ON l.habit_id = h.id
        GROUP BY h.id
        ORDER BY h.id
        """
    ).fetchall()

def current_streak(conn: sqlite3.Connection, name: str) -> int:
    rows = conn.execute(
        """
        SELECT l.done_on
        FROM logs l
        JOIN habits h ON h.id = l.habit_id
        WHERE h.name = ?
        ORDER BY l.done_on DESC
        """,
        (name.strip(),),
    ).fetchall()
    days = [date.fromisoformat(row[0]) for row in rows]
    if not days:
        return 0

    today = date.today()
    expected = today if days[0] == today else today - timedelta(days=1)
    if days[0] != expected:
        return 0  # the latest log is older than yesterday, so the streak is broken

    streak = 0
    for day in days:
        if day == expected:
            streak += 1
            expected -= timedelta(days=1)
        else:
            break
    return streak
