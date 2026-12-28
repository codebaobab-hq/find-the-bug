"""One worked answer. Review the change before you read it."""


def notify(waitlist, seats, send):
    """Tell everyone whose party fits, in the order they joined."""
    for person in list(waitlist):  # a copy, so removing someone does not move the loop
        if person["party"] <= seats:
            send(person["email"])
            waitlist.remove(person)
