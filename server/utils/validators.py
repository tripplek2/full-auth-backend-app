VALID_STATUSES = (
    "Pending",
    "In Progress",
    "Completed",
)

VALID_PRIORITIES = (
    "Low",
    "Medium",
    "High",
)


def validate_task(data, partial=False):
    """
    Validate task data.

    Args:
        data (dict): Request payload.
        partial (bool): Allow partial updates.

    Returns:
        str | None:
            Returns an error message if validation fails,
            otherwise returns None.
    """

    if not partial and not data.get("title"):
        return "Title is required."

    if not partial and not data.get("description"):
        return "Description is required."

    if "status" in data and data["status"] not in VALID_STATUSES:
        return "Invalid task status."

    if "priority" in data and data["priority"] not in VALID_PRIORITIES:
        return "Invalid task priority."

    return None