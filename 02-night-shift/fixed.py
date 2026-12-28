"""One worked answer. Review the change before you read it."""


def is_working(hour, start=9, end=17):
    """Whether a team that works from start to end is working at this hour."""
    if start <= end:
        return start <= hour < end
    return hour >= start or hour < end  # the shift runs past midnight
