"""One worked answer. Review the change before you read it."""


def lesson_ratings(lessons):
    """The average rating of each lesson that has one."""
    return {name: sum(stars) / len(stars) for name, stars in lessons.items() if stars}


def course_rating(lessons):
    """The average of every rating in the course, or None if there are none."""
    stars = [star for lesson in lessons.values() for star in lesson]
    return round(sum(stars) / len(stars), 1) if stars else None
