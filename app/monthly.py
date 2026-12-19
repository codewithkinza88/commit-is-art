"""Monthly summary (pure logic, no Flet).

One summary for a whole calendar month: total minutes, average daily
% achieved, how many days were perfect (100%), and the best day.
"""

import calendar
from datetime import date, timedelta

from app.tracker import (daily_summary, done_count_today, is_done,
                         total_minutes_today)


def monthly_summary(logs, habits, year, month):
    """Summary for the given calendar month.

    Handles an empty habit list (0 minutes, 0% average) and months of
    any length, including February in a leap year.
    """
    days_in_month = calendar.monthrange(year, month)[1]
    days = []
    for day in range(1, days_in_month + 1):
        day_str = date(year, month, day).isoformat()
        days.append(daily_summary(logs, habits, day_str))
    total_minutes = sum(d["total_minutes"] for d in days)
    average_percent = round(sum(d["percent"] for d in days) / len(days)) if days else 0
    perfect_days = sum(1 for d in days if d["total"] and d["percent"] == 100)
    best_day = max(days, key=lambda d: (d["percent"], d["total_minutes"])) if days else None
    weekday_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    minutes_by_weekday = {name: 0 for name in weekday_names}
    for day in range(1, days_in_month + 1):
        weekday = date(year, month, day).weekday()
        minutes_by_weekday[weekday_names[weekday]] += days[day - 1]["total_minutes"]
    return {
        "year": year,
        "month": month,
        "days_in_month": days_in_month,
        "days": days,
        "total_minutes": total_minutes,
        "average_percent": average_percent,
        "perfect_days": perfect_days,
        "best_day": best_day,
        "best_day_date": best_day["date"] if best_day else None,
        "minutes_by_weekday": minutes_by_weekday,
    }


def quietest_weekday(summary):
    """Weekday name (Mon..Sun) with the fewest minutes in a monthly
    summary, or None when no minutes were logged at all.

    Ties go to the earliest weekday (Mon first). A weekday with no
    minutes at all still counts as the quietest when some other day
    has minutes.
    """
    minutes = (summary or {}).get("minutes_by_weekday") or {}
    if not minutes or max(minutes.values()) <= 0:
        return None
    return min(minutes, key=lambda name: minutes[name])


def busiest_weekday(summary):
    """Weekday name (Mon..Sun) with the most minutes in a monthly
    summary, or None when no minutes were logged at all.

    Ties go to the earliest weekday (Mon first).
    """
    minutes = (summary or {}).get("minutes_by_weekday") or {}
    if not minutes or max(minutes.values()) <= 0:
        return None
    return max(minutes, key=lambda name: minutes[name])


def days_logged_this_month(summary):
    """How many days in a monthly summary had minutes logged (> 0).

    Different from perfect_days, which needs 100%: any day with
    even a few minutes counts as logged. 0 when the summary is
    empty or nothing was logged.
    """
    days = (summary or {}).get("days") or []
    return sum(1 for day in days
               if int(day.get("total_minutes") or 0) > 0)


def days_with_no_minutes(summary):
    """How many days in a monthly summary logged 0 minutes.

    The other side of days_logged_this_month: days_in_month
    minus days logged. 0 for a fully logged month (or an empty
    summary, which has no days at all).
    """
    summary = summary or {}
    total = summary.get("days_in_month") or 0
    return total - days_logged_this_month(summary)


def perfect_day_dates(summary):
    """ISO dates in a monthly summary that were perfect (100%).

    Oldest first; [] when no day was perfect. A day only counts
    when at least one habit exists (an empty habit list can never
    be 100%).
    """
    days = (summary or {}).get("days") or []
    return [day["date"] for day in days
            if day.get("total") and day.get("percent") == 100]


def best_day_date_str(summary):
    """The best day's date as text from a monthly summary.

    summary["best_day_date"] or "" — the date-text form beside
    best_day_minutes, for places that only need the date.
    """
    return (summary or {}).get("best_day_date") or ""


def total_minutes_this_month(summary):
    """Total minutes in a monthly summary, as an int.

    int of summary["total_minutes"], 0 when missing — the
    accessor form of the monthly total.
    """
    return int((summary or {}).get("total_minutes") or 0)


def average_minutes_on_logged_days(summary):
    """Average minutes per day that actually had minutes logged.

    Different from average_minutes_per_day, which divides by the
    whole month: this divides only by the days with minutes, so a
    month with a few big days reads honestly. 0 when no day was
    logged (or the summary is empty).
    """
    summary = summary or {}
    logged = days_logged_this_month(summary)
    if not logged:
        return 0
    return round((summary.get("total_minutes") or 0) / logged)


def minutes_for_weekday(summary, weekday_name):
    """Minutes logged on one weekday in a monthly summary.

    Looks up minutes_by_weekday by name ("Mon".."Sun"); 0 for an
    unknown name or a summary with no minutes that day.
    """
    minutes = (summary or {}).get("minutes_by_weekday") or {}
    return int(minutes.get(weekday_name) or 0)


def longest_day_minutes(summary):
    """Most minutes logged on any single day in a monthly summary.

    0 when the summary has no days (or nothing was logged).
    """
    days = (summary or {}).get("days") or []
    return max((int(day.get("total_minutes") or 0) for day in days),
               default=0)


def best_day_minutes(summary):
    """Minutes logged on the best day of a monthly summary.

    The best day is the summary's best_day (highest percent, then
    most minutes); 0 when the summary has no best day.
    """
    best = (summary or {}).get("best_day") or {}
    return int(best.get("total_minutes") or 0)


def average_minutes_per_day(summary):
    """Average minutes per day across a monthly summary (0 when empty).

    Uses the month's real length, so February counts fewer days than
    January.
    """
    summary = summary or {}
    days = summary.get("days_in_month") or 0
    if not days:
        return 0
    return round((summary.get("total_minutes") or 0) / days)

def average_percent_this_month(summary):
    """Average percent from a monthly summary, 0 when missing.

    The accessor form beside total_minutes_this_month.
    """
    return int((summary or {}).get("average_percent") or 0)

def perfect_days_this_month(summary):
    """Perfect days from a monthly summary, 0 when missing.

    The accessor form beside average_percent_this_month.
    """
    return int((summary or {}).get("perfect_days") or 0)

def month_done_rate(logs, habits, year, month):
    """Done ticks / due ticks in a calendar month, as a percent.

    Due ticks count each habit due on each day of the month (via
    habits_due_on); 0.0 when nothing was due that month.
    """
    from app.schedule import habits_due_on

    days_in_month = calendar.monthrange(year, month)[1]
    due = 0
    done = 0
    for day in range(1, days_in_month + 1):
        day_date = date(year, month, day)
        for habit in habits_due_on(habits or [], day_date.weekday()):
            due += 1
            if is_done(logs, habit, day_date.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def average_minutes_this_month(logs, habits, year, month):
    """Average minutes per elapsed day in a calendar month.

    Total minutes in the month divided by the days elapsed (all
    the month's days for a past month, up to today for the current
    month); 0.0 when nothing was logged (or the month has not
    started yet).
    """
    days_in_month = calendar.monthrange(year, month)[1]
    today = date.today()
    if (year, month) > (today.year, today.month):
        return 0.0
    if (year, month) == (today.year, today.month):
        elapsed = today.day
    else:
        elapsed = days_in_month
    if not elapsed:
        return 0.0
    total = sum(total_minutes_today(logs, habits,
                                    date(year, month, day).isoformat())
                for day in range(1, days_in_month + 1))
    if total <= 0:
        return 0.0
    return round(total / elapsed, 1)

def total_done_this_month(logs, habits, year, month):
    """Count of done ticks in a calendar month (0 when none).

    Sums done_count_today over every day of the month.
    """
    days_in_month = calendar.monthrange(year, month)[1]
    return sum(done_count_today(logs, habits,
                                date(year, month, day).isoformat())
               for day in range(1, days_in_month + 1))

def best_day_in_month(logs, habits, year, month):
    """(date, minutes) with the most minutes logged in a month.

    ("", 0) when nothing was logged that month. Ties go to the
    most recent day. The monthly form of best_day_this_month
    in the tracker.
    """
    days_in_month = calendar.monthrange(year, month)[1]
    best_date, best_minutes = "", 0
    for day in range(1, days_in_month + 1):
        day_str = date(year, month, day).isoformat()
        minutes = total_minutes_today(logs, habits, day_str)
        if minutes > 0 and minutes >= best_minutes:
            best_date, best_minutes = day_str, minutes
    return best_date, best_minutes

def total_minutes_in_month(logs, habits, year, month):
    """Total minutes logged in a calendar month (0 when none).

    Sums total_minutes_today over every day of the month; the
    log-based form beside the summary accessor
    total_minutes_this_month.
    """
    days_in_month = calendar.monthrange(year, month)[1]
    return sum(total_minutes_today(logs, habits,
                                   date(year, month, day).isoformat())
               for day in range(1, days_in_month + 1))

def total_done_this_year(logs, habits, year):
    """Count of done ticks in a calendar year (0 when none).

    Sums total_done_this_month over all twelve months.
    """
    return sum(total_done_this_month(logs, habits, year, month)
               for month in range(1, 13))

def best_day_this_year(logs, habits, year):
    """(date, minutes) with the most minutes logged in a year.

    ("", 0) when nothing was logged that year. Ties go to the
    most recent day. The yearly form of best_day_in_month.
    """
    best_date, best_minutes = "", 0
    for month in range(1, 13):
        days_in_month = calendar.monthrange(year, month)[1]
        for day in range(1, days_in_month + 1):
            day_str = date(year, month, day).isoformat()
            minutes = total_minutes_today(logs, habits, day_str)
            if minutes > 0 and minutes >= best_minutes:
                best_date, best_minutes = day_str, minutes
    return best_date, best_minutes

def total_done_in_month(logs, habits, year, month):
    """Count of done ticks in a calendar month (0 when none).

    The (year, month) form beside total_done_this_month, for
    callers that think in month pairs.
    """
    return total_done_this_month(logs, habits, year, month)

def total_minutes_this_year(logs, habits, year):
    """Total minutes logged in a calendar year (0 when none).

    Sums total_minutes_today over every day of the year; the
    yearly form of total_minutes_in_month.
    """
    total = 0
    for month in range(1, 13):
        days_in_month = calendar.monthrange(year, month)[1]
        for day in range(1, days_in_month + 1):
            total += total_minutes_today(
                logs, habits, date(year, month, day).isoformat())
    return total

def average_minutes_per_day_this_month(logs, habits, year, month):
    """Total minutes in a month / days in the month (0.0 when none).

    The per-day average beside average_minutes_this_month, for
    callers that think in calendar days rather than logged days.
    """
    days_in_month = calendar.monthrange(year, month)[1]
    total = total_minutes_in_month(logs, habits, year, month)
    if not total:
        return 0.0
    return round(total / days_in_month, 1)

def average_minutes_per_day_last_30_days(logs, habits, end_date=None):
    """Total minutes in the 30-day window / 30 (0.0 when none).

    The 30-day rolling-window form beside
    average_minutes_per_day_this_month, dividing by the 30
    window days instead of the month's length.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(30))
    if not total:
        return 0.0
    return round(total / 30, 1)

def total_done_last_30_days(logs, habits, end_date=None):
    """Done ticks in the 30 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_this_month.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(30))


def average_minutes_per_day_last_7_days(logs, habits, end_date=None):
    """Total minutes in the 7-day window / 7 (0.0 when none).

    The 7-day rolling-window form beside
    average_minutes_per_day_last_30_days, dividing by the 7
    window days instead of 30.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(7))
    if not total:
        return 0.0
    return round(total / 7, 1)


def average_minutes_per_day_last_14_days(logs, habits, end_date=None):
    """Total minutes in the 14-day window / 14 (0.0 when none).

    The 14-day rolling-window form beside
    average_minutes_per_day_last_30_days, dividing by the 14
    window days instead of 30.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(14))
    if not total:
        return 0.0
    return round(total / 14, 1)


def total_minutes_last_60_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 60 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_done_last_60_days. 0 when there are no logs
    or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(60):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_done_last_60_days(logs, habits, end_date=None):
    """Done ticks in the 60 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(60))


def total_done_last_90_days(logs, habits, end_date=None):
    """Done ticks in the 90 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_60_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(90))


def average_minutes_per_day_last_60_days(logs, habits, end_date=None):
    """Total minutes in the 60-day window / 60 (0.0 when none).

    The 60-day rolling-window form beside
    average_minutes_per_day_last_30_days, dividing by the 60
    window days instead of 30.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(60))
    if not total:
        return 0.0
    return round(total / 60, 1)


def total_minutes_last_90_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 90 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_minutes_last_60_days. 0 when there are no
    logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(90):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_done_last_120_days(logs, habits, end_date=None):
    """Done ticks in the 120 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_90_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(120))


def total_minutes_last_120_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 120 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_minutes_last_90_days. 0 when there are no
    logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(120):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_done_last_180_days(logs, habits, end_date=None):
    """Done ticks in the 180 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_120_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(180))


def total_minutes_last_365_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 365 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_done_last_365_days. 0 when there are no logs
    or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(365):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_done_last_365_days(logs, habits, end_date=None):
    """Done ticks in the 365 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_minutes_last_365_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(365))


def average_minutes_per_day_last_120_days(logs, habits, end_date=None):
    """Total minutes in the 120-day window / 120 (0.0 when none).

    The 120-day rolling-window form beside
    average_minutes_per_day_last_30_days, dividing by the 120
    window days instead of 30.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(120))
    if not total:
        return 0.0
    return round(total / 120, 1)


def average_minutes_per_day_last_365_days(logs, habits, end_date=None):
    """Total minutes in the 365-day window / 365 (0.0 when none).

    The 365-day rolling-window form beside
    average_minutes_per_day_last_30_days, dividing by the 365
    window days instead of 30.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(365))
    if not total:
        return 0.0
    return round(total / 365, 1)


def total_done_last_14_days(logs, habits, end_date=None):
    """Done ticks in the 14 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(14))


def total_done_last_21_days(logs, habits, end_date=None):
    """Done ticks in the 21 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(21))


def total_done_last_45_days(logs, habits, end_date=None):
    """Done ticks in the 45 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_this_month.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(45))



def total_minutes_last_21_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 21 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_done_last_21_days. 0 when there are no logs
    or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(21):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_minutes_last_45_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 45 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_done_last_45_days. 0 when there are no logs
    or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(45):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_done_last_75_days(logs, habits, end_date=None):
    """Done ticks in the 75 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_this_month.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(75))


def total_minutes_last_75_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 75 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_minutes_last_60_days. 0 when there are no
    logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(75):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_minutes_last_150_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 150 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_minutes_last_60_days. 0 when there are no
    logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(150):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_done_last_150_days(logs, habits, end_date=None):
    """Done ticks in the 150 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_120_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(150))


def average_minutes_per_day_last_90_days(logs, habits, end_date=None):
    """Total minutes in the 90-day window / 90 (0.0 when none).

    The 90-day rolling-window form beside
    average_minutes_per_day_last_60_days, dividing by the 90
    window days instead of 60.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(90))
    if not total:
        return 0.0
    return round(total / 90, 1)


def total_done_last_240_days(logs, habits, end_date=None):
    """Done ticks in the 240 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_150_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(240))


def total_done_last_300_days(logs, habits, end_date=None):
    """Done ticks in the 300 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_150_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits,
                                (end - timedelta(days=i)).isoformat())
               for i in range(300))


def total_minutes_last_240_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 240 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_minutes_last_150_days. 0 when there are no
    logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(240):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def total_minutes_last_300_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 300 days to end_date.

    Sums total_minutes_today over the window; the rolling-window
    form beside total_minutes_last_150_days. 0 when there are no
    logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(300):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def average_minutes_per_day_last_150_days(logs, habits, end_date=None):
    """Total minutes in the 150-day window / 150 (0.0 when none).

    The 150-day rolling-window form beside
    average_minutes_per_day_last_90_days, dividing by the 150
    window days instead of 90.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(150))
    if not total:
        return 0.0
    return round(total / 150, 1)


def average_minutes_per_day_last_180_days(logs, habits, end_date=None):
    """Total minutes in the 180-day window / 180 (0.0 when none).

    The 180-day rolling-window form beside
    average_minutes_per_day_last_90_days, dividing by the 180
    window days instead of 90.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(180))
    if not total:
        return 0.0
    return round(total / 180, 1)


def average_minutes_per_day_last_240_days(logs, habits, end_date=None):
    """Total minutes in the 240-day window / 240 (0.0 when none).

    The 240-day rolling-window form beside
    average_minutes_per_day_last_90_days, dividing by the 240
    window days instead of 90.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(240))
    if not total:
        return 0.0
    return round(total / 240, 1)


def average_minutes_per_day_last_300_days(logs, habits, end_date=None):
    """Total minutes in the 300-day window / 300 (0.0 when none).

    The 300-day rolling-window form beside
    average_minutes_per_day_last_90_days, dividing by the 300
    window days instead of 90.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits,
                                    (end - timedelta(days=i)).isoformat())
                for i in range(300))
    if not total:
        return 0.0
    return round(total / 300, 1)


def total_done_last_28_days(logs, habits, end_date=None):
    """Done ticks in the 28 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(28))


def total_minutes_last_28_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 28 days to end_date.

    Sums total_minutes_today over the window; 0 when there are
    no logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(28):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def average_minutes_per_day_last_28_days(logs, habits, end_date=None):
    """Total minutes in the 28-day window / 28 (0.0 when none).

    The 28-day rolling-window form beside
    average_minutes_per_day_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(28))
    if not total:
        return 0.0
    return round(total / 28, 1)


def total_done_last_100_days(logs, habits, end_date=None):
    """Done ticks in the 100 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(100))


def total_minutes_last_100_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 100 days to end_date.

    Sums total_minutes_today over the window; 0 when there are
    no logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(100):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def average_minutes_per_day_last_100_days(logs, habits, end_date=None):
    """Total minutes in the 100-day window / 100 (0.0 when none).

    The 100-day rolling-window form beside
    average_minutes_per_day_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(100))
    if not total:
        return 0.0
    return round(total / 100, 1)


def total_done_last_35_days(logs, habits, end_date=None):
    """Done ticks in the 35 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(35))


def total_minutes_last_35_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 35 days to end_date.

    Sums total_minutes_today over the window; 0 when there are
    no logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(35):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def average_minutes_per_day_last_35_days(logs, habits, end_date=None):
    """Total minutes in the 35-day window / 35 (0.0 when none).

    The 35-day rolling-window form beside
    average_minutes_per_day_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(35))
    if not total:
        return 0.0
    return round(total / 35, 1)


def total_done_last_200_days(logs, habits, end_date=None):
    """Done ticks in the 200 days ending on end_date (0 when none).

    Sums done_count_today over the window; the rolling-window
    form beside total_done_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    return sum(done_count_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(200))


def total_minutes_last_200_days(logs, habits, end_date=None):
    """Total minutes logged across all habits in the 200 days to end_date.

    Sums total_minutes_today over the window; 0 when there are
    no logs or no habits.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = 0
    for i in range(200):
        day = (end - timedelta(days=i)).isoformat()
        total += total_minutes_today(logs, habits, day)
    return total


def average_minutes_per_day_last_200_days(logs, habits, end_date=None):
    """Total minutes in the 200-day window / 200 (0.0 when none).

    The 200-day rolling-window form beside
    average_minutes_per_day_last_30_days.
    """
    if isinstance(end_date, str):
        end = date.fromisoformat(end_date)
    else:
        end = end_date or date.today()
    total = sum(total_minutes_today(logs, habits, (end - timedelta(days=i)).isoformat()) for i in range(200))
    if not total:
        return 0.0
    return round(total / 200, 1)
