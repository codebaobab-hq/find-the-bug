def can_open(path, shared):
    """Whether this file, or a folder it is in, was shared."""
    return any(path.startswith(folder) for folder in shared)
