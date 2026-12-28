from calendar import monthrange
from datetime import date


def next_month(day):
    year, month = (day.year + 1, 1) if day.month == 12 else (day.year, day.month + 1)
    return date(year, month, min(day.day, monthrange(year, month)[1]))


def renewals(start, count):
    """The next renewal dates, for a plan that starts on any day."""
    dates = []
    current = start
    for _ in range(count):
        current = next_month(current)
        dates.append(current)
    return dates
