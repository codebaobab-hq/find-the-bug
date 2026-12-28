"""One worked answer. Review the change before you read it."""


def title(filename):
    """The file name without .csv at the end."""
    return filename.removesuffix(".csv")
