def lesson_ratings(lessons):
    """The average rating of each lesson that has one."""
    return {name: sum(stars) / len(stars) for name, stars in lessons.items() if stars}


def course_rating(lessons):
    """The average of every rating in the course, or None if there are none."""
    ratings = lesson_ratings(lessons).values()
    return round(sum(ratings) / len(ratings), 1) if ratings else None
