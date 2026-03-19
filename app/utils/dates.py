from datetime import timedelta

def get_weekdays(start, end):
    dates = []
    cur = start
    while cur <= end:
        if cur.weekday() < 5:
            dates.append(cur)
        cur += timedelta(days=1)
    return dates