
from datetime import date, datetime


def calculate_priority(deadline, difficulty, estimated_time):

    # 1. Calculate remaining days
    today = date.today()
    deadline_date = datetime.strptime(
        deadline, "%Y-%m-%d"
    ).date()

    days_left = (deadline_date - today).days

    # 2. Deadline score (maximum 60)
    if days_left <= 0:
        deadline_score = 60
    elif days_left == 1:
        deadline_score = 55
    elif days_left <= 3:
        deadline_score = 40
    elif days_left <= 7:
        deadline_score = 20
    else:
        deadline_score = 5

    # 3. Difficulty score (maximum 25)
    difficulty_scores = {
        "Easy": 5,
        "Medium": 15,
        "Hard": 25
    }

    difficulty_score = difficulty_scores.get(
        difficulty, 15
    )

    # 4. Estimated time score (maximum 15)
    if estimated_time >= 3:
        time_score = 15
    elif estimated_time >= 2:
        time_score = 9
    elif estimated_time >= 1:
        time_score = 5
    else:
        time_score = 2

    # 5. Calculate total score
    total_score = (
        deadline_score
        + difficulty_score
        + time_score
    )

    # 6. Determine automatic priority
    if total_score >= 75:
        auto_priority = "High"
    elif total_score >= 40:
        auto_priority = "Medium"
    else:
        auto_priority = "Low"

    return {
        "score": total_score,
        "auto_priority": auto_priority,
        "days_left": days_left
    }
