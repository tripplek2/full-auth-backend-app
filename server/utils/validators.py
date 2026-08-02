VALID_STATUS = [
    "Pending",
    "In Progress",
    "Completed",
]

VALID_PRIORITIES = [
    "Low",
    "Medium",
    "High",
]


def validate_task(data):
    """Validate task data."""

    if not data.get("title"):
        return "Title is required."

    if not data.get("description"):
        return "Description is required."

    if data.get("status") and data["status"] not in VALID_STATUS:
        return "Invalid task status."

    if data.get("priority") and data["priority"] not in VALID_PRIORITIES:
        return "Invalid task priority."

    return None