"""One worked answer. Review the change before you read it."""


def parts(version):
    numbers = [int(part) for part in version.split(".")]
    while numbers and numbers[-1] == 0:  # 2.0 and 2 are the same version
        numbers.pop()
    return numbers


def needs_update(installed, minimum):
    """Whether the installed version is older than the minimum."""
    return parts(installed) < parts(minimum)
