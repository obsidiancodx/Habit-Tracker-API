from datetime import date, timedelta


def calculate_current_streak(completed_dates: list[date]) -> int:
    completed_dates = set(completed_dates)
    today = date.today()

    if today in completed_dates:
        start_date = today
    else:
        start_date = today - timedelta(days=1)

    streak = 0
    while start_date in completed_dates:
        streak += 1
        start_date -= timedelta(days=1)
        
    return streak

def calculate_longest_streak(completed_dates: list[date]) -> int:
    if not completed_dates:
        return 0
    
    completed_dates = set(completed_dates)
    max_streak = 0

    for current_date in completed_dates:
        if (current_date - timedelta(days=1)) not in completed_dates:
            streak_length = 1

            while (current_date + timedelta(days=streak_length)) in completed_dates:
                streak_length += 1

            if streak_length > max_streak:
                max_streak = streak_length

    return max_streak