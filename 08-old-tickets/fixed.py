"""One worked answer. Review the change before you read it."""

LIMIT_HOURS = 4


def waiting_hours(opened, now):
    return round((now - opened).total_seconds() / 3600, 1)


def is_late(opened, now):
    """Whether a ticket has waited more than four hours."""
    return (now - opened).total_seconds() > LIMIT_HOURS * 3600
