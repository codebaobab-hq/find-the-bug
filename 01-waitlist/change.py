def notify(waitlist, seats, send):
    """Tell everyone whose party fits, in the order they joined."""
    for person in waitlist:
        if person["party"] <= seats:
            send(person["email"])
            waitlist.remove(person)
