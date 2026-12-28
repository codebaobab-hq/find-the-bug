def needs_update(installed, minimum):
    """Whether the installed version is older than the minimum."""
    return installed < minimum
