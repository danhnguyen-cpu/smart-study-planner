
def calculate_statistics(tasks):

    # Total number of tasks
    total_tasks = len(tasks)

    # Completed tasks
    completed_tasks = sum(
        1 for task in tasks
        if task["completed"] == 1
    )

    # Pending tasks
    pending_tasks = total_tasks - completed_tasks

    # Overdue tasks
    overdue_tasks = sum(
        1 for task in tasks
        if task["completed"] == 0
        and task["days_left"] < 0
    )

    # Completion rate
    if total_tasks > 0:
        completion_rate = round(
            completed_tasks / total_tasks * 100, 1
        )
    else:
        completion_rate = 0

    # Remaining study time
    remaining_time = sum(
        task["estimated_time"]
        for task in tasks
        if task["completed"] == 0
    )

    remaining_time = round(remaining_time, 1)

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "overdue_tasks": overdue_tasks,
        "completion_rate": completion_rate,
        "remaining_time": remaining_time
    }
