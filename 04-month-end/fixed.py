"""One worked answer. Review the change before you read it."""

from calendar import monthrange
from datetime import date


def renewals(start, count):
    """The next renewal dates, for a plan that starts on any day."""
    dates = []
    year, month = start.year, start.month
    for _ in range(count):
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
        last_day = monthrange(year, month)[1]
        dates.append(date(year, month, min(start.day, last_day)))  # always from the original day
    return dates
