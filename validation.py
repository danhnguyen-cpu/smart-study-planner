
from datetime import datetime
import math


def validate_task(title, subject, deadline,
                  difficulty, estimated_time, priority):

    if not title.strip():
        return "Task title is required."

    if len(title) > 200:
        return "Task title is too long."

    if not subject.strip():
        return "Subject is required."

    if len(subject) > 100:
        return "Subject is too long."

    try:
        parsed_date = datetime.strptime(
            deadline, "%Y-%m-%d"
        )

        if parsed_date.date().isoformat() != deadline:
            return "Invalid deadline format."

    except ValueError:
        return "Invalid deadline."

    if difficulty not in ["Easy", "Medium", "Hard"]:
        return "Invalid difficulty level."

    if priority not in ["Low", "Medium", "High"]:
        return "Invalid priority level."

    try:
        estimated_time = float(estimated_time)

    except (ValueError, TypeError):
        return "Estimated time must be a number."

    if not math.isfinite(estimated_time):
        return "Invalid estimated time."

    if not 0.5 <= estimated_time <= 1000:
        return "Estimated time must be between 0.5 and 1000 hours."

    return None
