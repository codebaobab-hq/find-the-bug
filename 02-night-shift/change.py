def is_working(hour, start=9, end=17):
    """Whether a team that works from start to end is working at this hour."""
    return start <= hour < end
