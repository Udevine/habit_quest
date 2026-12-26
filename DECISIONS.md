# Decisions

## Week 1
- **Shipped:** habitquest package with a Habit dataclass, JSON storage, and add/list commands.
- **Confused me:** a typo (`coleted_dates`) crashed the loader, and deleting that line made my equality test print False without any error.
- **Chose:** validate the habit name inside `__post_init__` and raise my own HabitError, so bad input gets a clean message while real bugs still show a traceback.

## Week 2
- **Shipped:** replaced the JSON storage with an SQLite database (habits and logs tables), added a `done` command, and listed habits with their log counts using LEFT JOIN + GROUP BY.
- **Confused me:** primary vs foreign keys. SQL Murder Mystery helped when I noticed one table's column referencing a column in another table. In my project, `logs.habit_id` is a foreign key pointing to `habits.id`.
- **Chose:** UNIQUE COLLATE NOCASE on the habit name, and UNIQUE (habit_id, done_on) on logs, so the database itself rejects duplicates instead of relying on a Python check I could forget to call.
