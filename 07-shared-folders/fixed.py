"""One worked answer. Review the change before you read it."""

from pathlib import PurePosixPath


def can_open(path, shared):
    """Whether this file, or a folder it is in, was shared."""
    file = PurePosixPath(path)
    if ".." in file.parts:  # "/team/../private" is not inside /team
        return False
    return any(file.is_relative_to(folder) for folder in shared)
