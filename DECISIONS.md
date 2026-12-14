# Decisions

## Week 1
- **Shipped:** habitquest package with a Habit dataclass, JSON storage, and add/list commands.
- **Confused me:** a typo (`coleted_dates`) crashed the loader, and deleting that line made my equality test print False without any error.
- **Chose:** validate the habit name inside `__post_init__` and raise my own HabitError, so bad input gets a clean message while real bugs still show a traceback.
