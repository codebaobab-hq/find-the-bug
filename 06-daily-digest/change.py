from itertools import groupby


def digest(updates):
    """Updates for each project, in the order they arrived."""
    return {
        project: [update["text"] for update in group]
        for project, group in groupby(updates, key=lambda update: update["project"])
    }
