# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    days = set()

    for day, activity in checkins:
        if activity == resolution: 
            days.add(day)
    return len(days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    done_days = set()

    for day, activity in checkins:
        if activity == resolution:
            done_days.add(date.fromisoformat(day))

    today = date.fromisoformat(today)

    longest = 0
    streak = 0 
    previous = None 

    for day in sorted(done_days):
        if previous is not None and day == previous + timedelta(days=1):
            streak +=1
        else:
            streak = 1

        longest = max(longest, streak)
        previous = day 

    current = 0
    day = today 

    if day not in done_days:
        day -= timedelta(days=1)
    while day in done_days:
        current += 1
        day -= timedelta(days=1)

    return longest, current


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    done_days = set()

    for day, activity in checkins:
        if activity == resolution:
            if isinstance(day, str):
                day = date.fromisoformat(day)
            done_days.add(day)
    print(sorted(done_days))
    if not done_days:
            return 0,0

    today = date.fromisoformat(today)
    first_day = min(done_days)

    used_freezes = set()
    streak = 0
    longest = 0
    day = first_day
    while day <= today:
        if day in done_days:
            streak += 1
            longest = max (longest, streak)

        elif day == today:
            pass
        
        else:
            month = (day.year, day.month)

            if month not in used_freezes:
                    used_freezes.add(month)
            else:
                    streak = 0
        day += timedelta(days=1)
    return longest, streak


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    

# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
