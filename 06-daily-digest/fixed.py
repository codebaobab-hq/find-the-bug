"""One worked answer. Review the change before you read it."""


def digest(updates):
    """Updates for each project, in the order they arrived."""
    projects = {}
    for update in updates:
        projects.setdefault(update["project"], []).append(update["text"])
    return projects
