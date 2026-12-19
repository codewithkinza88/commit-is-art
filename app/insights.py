"""Simple insights over recent days (pure logic, no Flet).

Different from monthly totals: this looks at consistency and which
habit needs the most attention right now.
"""

from app.tracker import (days_done_last_7_days, is_done, minutes_for,
                         minutes_for_habit_last_7_days,
                         minutes_for_habit_last_14_days,
                         minutes_for_habit_last_30_days,
                         done_count_this_month_for_habit,
                         minutes_this_month_for_habit,
                         minutes_this_week_for_habit,
                         total_minutes_last_7_days, current_streak)


def consistency_score(logs, habits, date_strs):
    """Share of habit-days done over the given dates, as a percent (0-100)."""
    if not habits or not date_strs:
        return 0
    done = 0
    total = 0
    for d in date_strs:
        for h in habits:
            total += 1
            if is_done(logs, h, d):
                done += 1
    return round(100 * done / total) if total else 0


def done_rate_overall(logs, habits, date_strs):
    """Share of habit-days done over the dates, as a percent (0-100).

    Total done ticks over habits x dates; 0 when there are no
    dates or no habits. The overall form of consistency_score.
    """
    return consistency_score(logs, habits, date_strs)


def needs_attention(logs, habits, date_strs):
    """The habit done least often over the dates, or None when no habits."""
    if not habits or not date_strs:
        return None
    worst = None
    worst_rate = None
    for h in habits:
        done = sum(1 for d in date_strs if is_done(logs, h, d))
        rate = done / len(date_strs)
        if worst_rate is None or rate < worst_rate:
            worst, worst_rate = h, rate
    return worst


def done_rate_for_habit(logs, habit, date_strs):
    """Done rate for one habit over the dates, as a fraction 0.0-1.0.

    Done days / window days; 0.0 when there is no habit or no
    dates. The per-habit rate behind least_consistent_habit.
    """
    if not habit or not date_strs:
        return 0.0
    done = sum(1 for d in date_strs if is_done(logs, habit, d))
    return done / len(date_strs)


def habit_with_most_minutes(logs, habits, end_date=None):
    """The habit with the most minutes over the last 7 days.

    None when there are no habits (or none logged minutes).
    First habit wins a tie (creation order).
    """
    habits = list(habits or [])
    if not habits:
        return None
    best = None
    best_minutes = 0
    for habit in habits:
        minutes = minutes_for_habit_last_7_days(logs, habit, end_date)
        if minutes > best_minutes:
            best, best_minutes = habit, minutes
    return best


def best_category_by_minutes(logs, habits, date_str):
    """The category with the most minutes logged on date_str.

    None when nothing was logged that day (or there are no
    habits). Ties go to the first category in habit order.
    """
    totals = {}
    order = []
    for habit in (habits or []):
        minutes = minutes_for(logs, habit.get("id"), date_str)
        if minutes <= 0:
            continue
        category = habit.get("category") or "Daily Life"
        if category not in totals:
            totals[category] = 0
            order.append(category)
        totals[category] += minutes
    if not totals:
        return None
    return max(order, key=lambda c: totals[c])


def most_consistent_habit(logs, habits, date_strs):
    """The habit done most often over the dates, or None when no habits.

    First habit wins a tie (creation order), mirroring needs_attention.
    """
    if not habits or not date_strs:
        return None
    best = None
    best_rate = None
    for h in habits:
        done = sum(1 for d in date_strs if is_done(logs, h, d))
        rate = done / len(date_strs)
        if best_rate is None or rate > best_rate:
            best, best_rate = h, rate
    return best


def least_consistent_habit(logs, habits, date_strs):
    """The habit done least often over the dates, or None when no habits.

    Mirror of most_consistent_habit: first habit wins a tie
    (creation order), mirroring needs_attention.
    """
    if not habits or not date_strs:
        return None
    worst = None
    worst_rate = None
    for h in habits:
        done = sum(1 for d in date_strs if is_done(logs, h, d))
        rate = done / len(date_strs)
        if worst_rate is None or rate < worst_rate:
            worst, worst_rate = h, rate
    return worst


def weekly_done_rate(logs, habits, end_date=None):
    """Share of habit-days done over the last 7 days, as a percent.

    A thin wrapper over consistency_score with the 7 date strings
    ending on end_date (default today). 0-100, and 0 when there are
    no habits.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(7)]
    return consistency_score(logs, habits, date_strs)


def habits_below_rate(logs, habits, date_strs, threshold=50):
    """Habits done less than `threshold` percent over the dates.

    Creation order is kept; [] when every habit meets the rate
    (or there are no habits/dates). The strict less-than means a
    habit exactly at the threshold does not count.
    """
    if not habits or not date_strs:
        return []
    below = []
    for h in habits:
        done = sum(1 for d in date_strs if is_done(logs, h, d))
        rate = 100 * done / len(date_strs)
        if rate < threshold:
            below.append(h)
    return below


def habits_above_rate(logs, habits, date_strs, threshold=80):
    """Habits done at least `threshold` percent over the dates.

    Mirror of habits_below_rate, for the garden's stars instead
    of the ones needing attention. Creation order is kept; [] when
    no habit meets the rate (or there are no habits/dates). A habit
    exactly at the threshold counts — the rate is met, not beaten.
    """
    if not habits or not date_strs:
        return []
    above = []
    for h in habits:
        done = sum(1 for d in date_strs if is_done(logs, h, d))
        rate = 100 * done / len(date_strs)
        if rate >= threshold:
            above.append(h)
    return above


def average_consistency(logs, habits, date_strs):
    """Mean per-habit done-rate over the dates, as a percent (0-100).

    Different from consistency_score, which pools every habit-day
    together: this averages each habit's own rate, so a habit done
    every day and one never done average to 50. 0 when there are
    no habits or no dates.
    """
    if not habits or not date_strs:
        return 0
    rates = []
    for h in habits:
        done = sum(1 for d in date_strs if is_done(logs, h, d))
        rates.append(100 * done / len(date_strs))
    return round(sum(rates) / len(rates))


def consistency_message(score):
    """Warm one-liner for a consistency score (0-100)."""
    score = max(0, min(100, int(score or 0)))
    if score >= 90:
        return "Amazingly consistent! 🌸"
    if score >= 70:
        return "Really steady — keep it up! 🌷"
    if score >= 50:
        return "Halfway there — a little push! 🌱"
    if score >= 1:
        return "A slow week — tomorrow is fresh 💧"
    return "No ticks yet this week — plant one today 🌱"

def done_rate_for_category(logs, habits, date_strs, category):
    """Done rate for one category over the dates, as a percent 0-100.

    Done ticks for habits in that category over the dates; 0 when
    there are no dates or no habits in the category. The category
    form of done_rate_for_habit.
    """
    if not date_strs:
        return 0
    in_category = [h for h in (habits or [])
                   if (h.get("category") or "").lower()
                   == (category or "").lower()]
    if not in_category:
        return 0
    total = len(in_category) * len(date_strs)
    done = sum(1 for habit in in_category for d in date_strs
               if is_done(logs, habit, d))
    return round(100 * done / total)

def average_minutes_per_habit(logs, habits, end_date=None):
    """Mean minutes per habit over the last 7 days (0.0 when none).

    Total minutes over the last 7 days divided by the number of
    habits; 0.0 when there are no habits (or nothing was logged).
    """
    habits = list(habits or [])
    if not habits:
        return 0.0
    total = total_minutes_last_7_days(logs, habits, end_date)
    return round(total / len(habits), 1)

def habit_names_by_minutes(logs, habits, end_date=None):
    """Habit names sorted by minutes over the last 7 days, most first.

    Ties break by name, so the order is stable; [] when there are
    no habits. The names form of habit_with_most_minutes.
    """
    habits = list(habits or [])
    scored = [(habit.get("name", ""),
               minutes_for_habit_last_7_days(logs, habit, end_date))
              for habit in habits]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return [name for name, _minutes in scored]

def habit_with_longest_streak(logs, habits, end_date=None):
    """(name, streak) for the longest current streak.

    ("", 0) when there are no habits (or no habit has a live
    streak). First habit wins a tie (creation order). end_date
    may be a date or an ISO string (current_streak needs a date,
    so a string is parsed first).
    """
    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_value = "", 0
    for habit in habits:
        streak = current_streak(logs, habit, end_date=end)
        if streak > best_value:
            best_name, best_value = habit["name"], streak
    return best_name, best_value

def done_rate_this_week(logs, habits, end_date=None):
    """Done ticks / due ticks in the calendar week, as a percent.

    Due ticks count each habit due on each day Mon..end_date
    (via habits_due_on); 0.0 when nothing was due that week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    due = 0
    done = 0
    for i in range(end.weekday() + 1):
        day = monday + _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def habit_names_by_done_count(logs, habits, end_date=None):
    """Habit names sorted by done ticks over the last 7 days, most first.

    Ties break by name, so the order is stable; [] when there are
    no habits. The done-count form of habit_names_by_minutes.
    """
    habits = list(habits or [])
    scored = [(habit.get("name", ""),
               days_done_last_7_days(logs, habit, end_date))
              for habit in habits]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return [name for name, _count in scored]

def habit_with_most_minutes_this_week(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes this week.

    Minutes over the calendar week Mon..end_date via
    minutes_this_week_for_habit; ("", 0) when there are no
    habits (or nothing was logged that week). First habit wins
    a tie (creation order), mirroring habit_with_most_minutes.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_this_week_for_habit(logs, habit, end_date)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes

def done_rate_last_7_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 7 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The rolling-window form of done_rate_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(7):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def average_done_rate(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 7 days.

    Each habit's rate is its done days / 7 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The rate form of
    average_minutes_per_habit.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(7)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)

def habit_with_most_minutes_last_7_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 7 days.

    Minutes over the 7 days ending on end_date via
    minutes_for_habit_last_7_days; ("", 0) when there are no
    habits (or nothing was logged in the window). First habit wins
    a tie (creation order), mirroring habit_with_most_minutes.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_for_habit_last_7_days(logs, habit, end_date)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes

def done_rate_last_30_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 30 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 30-day form of done_rate_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(30):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def habit_with_most_done_this_week(logs, habits, end_date=None):
    """(name, count) for the habit done most often this week.

    Done ticks over the calendar week Mon..end_date; ("", 0)
    when there are no habits (or nothing was done that week).
    First habit wins a tie (creation order), mirroring
    habit_with_most_minutes_this_week. Note: days_done_this_week
    counts a rolling 7 days, so the week is counted here
    directly from Monday, like done_rate_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    monday = end - _timedelta(days=end.weekday())
    week_days = [(monday + _timedelta(days=i)).isoformat()
                 for i in range(end.weekday() + 1)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in week_days if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count

def average_done_rate_this_week(logs, habits, end_date=None):
    """Mean done rate across all habits this week.

    Each habit's rate is its done days / days elapsed in the
    calendar week Mon..end_date (via done_rate_for_habit),
    averaged and shown as a percent; 0.0 when there are no
    habits. The calendar-week form of average_done_rate.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    monday = end - _timedelta(days=end.weekday())
    date_strs = [(monday + _timedelta(days=i)).isoformat()
                 for i in range(end.weekday() + 1)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)

def habit_with_most_minutes_last_30_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 30 days.

    Minutes over the 30 days ending on end_date via
    minutes_for_habit_last_30_days; ("", 0) when there are no
    habits (or nothing was logged in the window). First habit wins
    a tie (creation order), mirroring
    habit_with_most_minutes_last_7_days.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_for_habit_last_30_days(logs, habit, end_date)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes

def habit_with_most_done_last_7_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 7 days.

    Done ticks over the 7 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_this_week for a rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    week_days = [(end - _timedelta(days=i)).isoformat() for i in range(7)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in week_days if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count

def done_rate_last_14_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 14 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 14-day form of done_rate_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(14):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def average_done_rate_last_30_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 30 days.

    Each habit's rate is its done days / 30 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 30-day form of
    average_done_rate.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(30)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)

def habit_with_most_done_this_month(logs, habits, year, month):
    """(name, count) for the habit done most often in a month.

    Done ticks in the calendar month via
    done_count_this_month_for_habit; ("", 0) when there are no
    habits (or nothing was done that month). First habit wins a
    tie (creation order), mirroring habit_with_most_done_this_week.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_count = "", 0
    for habit in habits:
        count = done_count_this_month_for_habit(logs, habit, year, month)
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count

def habit_with_most_done_last_30_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in 30 days.

    Done ticks over the 30 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_7_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(30)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count

def done_rate_last_60_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 60 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 60-day form of done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(60):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def habit_with_most_done_last_14_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 14 days.

    Done ticks over the 14 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_7_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(14)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count

def habit_with_most_minutes_last_14_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 14 days.

    Minutes over the 14 days ending on end_date via
    minutes_for_habit_last_14_days; ("", 0) when there are no
    habits (or nothing was logged in the window). First habit wins
    a tie (creation order), mirroring
    habit_with_most_minutes_last_30_days.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_for_habit_last_14_days(logs, habit, end_date)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes

def done_rate_last_90_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 90 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 90-day form of done_rate_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(90):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)

def average_done_rate_last_14_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 14 days.

    Each habit's rate is its done days / 14 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 14-day form of
    average_done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(14)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)

def habit_with_most_minutes_this_month(logs, habits, year, month):
    """(name, minutes) for the habit with the most minutes in a month.

    Minutes in the calendar month via
    minutes_this_month_for_habit; ("", 0) when there are no
    habits (or nothing was logged that month). First habit wins a
    tie (creation order), mirroring habit_with_most_done_this_month.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_this_month_for_habit(logs, habit, year, month)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes

def average_done_rate_last_7_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 7 days.

    Each habit's rate is its done days / 7 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 7-day form of
    average_done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(7)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)

def habit_with_least_minutes_last_30_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 30 days.

    Minutes over the 30 days ending on end_date via
    minutes_for_habit_last_30_days; ("", 0) when there are no
    habits (or nothing was logged in the window). Only habits
    with minutes above 0 count, so a habit with no minutes in
    the window is never the "least". First habit wins a tie
    (creation order), mirroring
    habit_with_most_minutes_last_30_days.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_for_habit_last_30_days(logs, habit, end_date)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes

def habit_with_least_done_last_30_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 30 days.

    Done ticks over the 30 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_most_done_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(30)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_done_last_60_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 60 days.

    Done ticks over the 60 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(60)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_60_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 60 days.

    Minutes over the 60 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_14_days for the
    longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(60)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_120_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 120 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 120-day form of done_rate_last_90_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(120):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_60_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 60 days.

    Each habit's rate is its done days / 60 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 60-day form of
    average_done_rate_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(60)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_least_minutes_last_14_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 14 days.

    Minutes over the 14 days ending on end_date via
    minutes_for_habit_last_14_days; ("", 0) when there are no
    habits (or nothing was logged in the window). Only habits
    with minutes above 0 count, so a habit with no minutes in
    the window is never the "least". First habit wins a tie
    (creation order), mirroring
    habit_with_most_minutes_last_14_days.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_for_habit_last_14_days(logs, habit, end_date)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_14_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 14 days.

    Done ticks over the 14 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_most_done_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(14)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_minutes_last_7_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 7 days.

    Minutes over the 7 days ending on end_date via
    minutes_for_habit_last_7_days; ("", 0) when there are no
    habits (or nothing was logged in the window). Only habits
    with minutes above 0 count, so a habit with no minutes in
    the window is never the "least". First habit wins a tie
    (creation order), mirroring
    habit_with_most_minutes_last_7_days.
    """
    habits = list(habits or [])
    if not habits:
        return "", 0
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = minutes_for_habit_last_7_days(logs, habit, end_date)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_7_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 7 days.

    Done ticks over the 7 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_most_done_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(7)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_done_last_90_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 90 days.

    Done ticks over the 90 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(90)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_90_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 90 days.

    Minutes over the 90 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_60_days for the
    longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(90)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_180_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 180 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 180-day form of done_rate_last_120_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(180):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_90_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 90 days.

    Each habit's rate is its done days / 90 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 90-day form of
    average_done_rate_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(90)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_least_minutes_last_60_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 60 days.

    Minutes over the 60 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(60)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_60_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 60 days.

    Done ticks over the 60 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(60)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_done_last_180_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 180 days.

    Done ticks over the 180 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_90_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(180)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_180_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 180 days.

    Minutes over the 180 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_90_days for the
    longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(180)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_365_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 365 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 365-day form of done_rate_last_180_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(365):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def habit_with_least_minutes_last_90_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 90 days.

    Minutes over the 90 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(90)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_90_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 90 days.

    Done ticks over the 90 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(90)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_done_last_120_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 120 days.

    Done ticks over the 120 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_90_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(120)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_120_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 120 days.

    Minutes over the 120 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_90_days for the
    longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(120)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_most_done_last_365_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 365 days.

    Done ticks over the 365 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_180_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(365)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_365_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 365 days.

    Minutes over the 365 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_180_days for the
    longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(365)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def average_done_rate_last_180_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 180 days.

    Each habit's rate is its done days / 180 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 180-day form of
    average_done_rate_last_90_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(180)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def average_done_rate_last_365_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 365 days.

    Each habit's rate is its done days / 365 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 365-day form of
    average_done_rate_last_180_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(365)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_least_minutes_last_180_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 180 days.

    Minutes over the 180 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_90_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(180)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_180_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 180 days.

    Done ticks over the 180 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_90_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(180)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_minutes_last_120_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 120 days.

    Minutes over the 120 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(120)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_120_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 120 days.

    Done ticks over the 120 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(120)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_minutes_last_365_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 365 days.

    Minutes over the 365 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(365)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_most_done_last_21_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 21 days.

    Done ticks over the 21 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_90_days for the shorter window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(21)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_21_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 21 days.

    Minutes over the 21 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_90_days for the
    shorter window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(21)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_minutes_last_45_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 45 days.

    Minutes over the 45 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_60_days for the shorter window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(45)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_done_last_45_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 45 days.

    Done ticks over the 45 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_60_days for the shorter window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(45)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def done_rate_last_21_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 21 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 21-day form of done_rate_last_180_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(21):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_21_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 21 days.

    Each habit's rate is its done days / 21 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 21-day form of
    average_done_rate_last_90_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(21)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_least_done_last_75_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 75 days.

    Done ticks over the 75 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(75)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_minutes_last_75_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 75 days.

    Minutes over the 75 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(75)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_most_done_last_75_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 75 days.

    Done ticks over the 75 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(75)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_75_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 75 days.

    Minutes over the 75 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(75)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_75_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 75 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 75-day form of done_rate_last_120_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(75):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_75_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 75 days.

    Each habit's rate is its done days / 75 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 75-day form of
    average_done_rate_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(75)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_least_done_last_240_days(logs, habits, end_date=None):
    """(name, count) for the habit done least often in 240 days.

    Done ticks over the 240 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    Only habits with a count above 0 count, so a habit with no
    done ticks in the window is never the "least". First habit
    wins a tie (creation order), mirroring
    habit_with_least_done_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(240)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_done_last_45_days(logs, habits, end_date=None):
    """(name, count) for the habit done most often in the last 45 days.

    Done ticks over the 45 days ending on end_date; ("", 0) when
    there are no habits (or nothing was done in the window).
    First habit wins a tie (creation order), mirroring
    habit_with_most_done_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(45)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_45_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 45 days.

    Minutes over the 45 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). First habit wins a tie (creation order),
    mirroring habit_with_most_minutes_last_60_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(45)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_minutes_last_240_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 240 days.

    Minutes over the 240 days ending on end_date via minutes_for;
    ("", 0) when there are no habits (or nothing was logged in
    the window). Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    First habit wins a tie (creation order), mirroring
    habit_with_least_minutes_last_14_days for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(240)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_45_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 45 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 45-day form of done_rate_last_120_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(45):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_150_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 150 days.

    Each habit's rate is its done days / 150 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 150-day form of
    average_done_rate_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(150)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_most_done_last_150_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 150 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(150)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_done_last_150_days(logs, habits, end_date=None):
    """(name, count) for the habit with the least done in 150 days.

    Only habits with count above 0 count, so a
    habit with no count in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(150)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_150_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 150 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(150)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_minutes_last_150_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 150 days.

    Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(150)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_150_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 150 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 150-day form of done_rate_last_120_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(150):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_300_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 300 days.

    Each habit's rate is its done days / 300 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 300-day form of
    average_done_rate_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(300)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_most_done_last_240_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 240 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(240)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_240_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 240 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(240)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_most_done_last_300_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 300 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(300)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_done_last_300_days(logs, habits, end_date=None):
    """(name, count) for the habit with the least done in 300 days.

    Only habits with count above 0 count, so a
    habit with no count in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(300)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_300_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 300 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(300)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_minutes_last_300_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 300 days.

    Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(300)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_240_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 240 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 240-day form of done_rate_last_150_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(240):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def done_rate_last_300_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 300 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 300-day form of done_rate_last_150_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(300):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_120_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 120 days.

    Each habit's rate is its done days / 120 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 120-day form of
    average_done_rate_last_150_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(120)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def average_done_rate_last_240_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 240 days.

    Each habit's rate is its done days / 240 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 240-day form of
    average_done_rate_last_150_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(240)]
    rates = [done_rate_for_habit(logs, habit, date_strs)
             for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_least_done_last_365_days(logs, habits, end_date=None):
    """(name, count) for the habit with the least done in 365 days.

    Only habits with count above 0 count, so a
    habit with no count in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(365)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_done_last_28_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 28 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(28)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_done_last_28_days(logs, habits, end_date=None):
    """(name, count) for the habit with the least done in 28 days.

    Only habits with count above 0 count, so a
    habit with no count in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(28)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_28_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 28 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(28)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_minutes_last_28_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 28 days.

    Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(28)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_28_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 28 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 28-day form of done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(28):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_28_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 28 days.

    Each habit's rate is its done days / 28 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 28-day form of
    average_done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(28)]
    rates = [done_rate_for_habit(logs, habit, date_strs) for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_most_done_last_100_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 100 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(100)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_minutes_last_100_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 100 days.

    Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(100)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_most_done_last_35_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 35 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(35)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_done_last_35_days(logs, habits, end_date=None):
    """(name, count) for the habit with the least done in 35 days.

    Only habits with count above 0 count, so a
    habit with no count in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(35)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > 0 and (best_count == 0 or count < best_count):
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_most_minutes_last_35_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the most minutes in 35 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(35)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > best_minutes:
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def habit_with_least_minutes_last_35_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 35 days.

    Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(35)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes


def done_rate_last_35_days(logs, habits, end_date=None):
    """Done ticks / due ticks over the last 35 days, as a percent.

    Due ticks count each habit due on each day of the window
    (via habits_due_on); 0.0 when nothing was due in the window.
    The 35-day form of done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    due = 0
    done = 0
    for i in range(35):
        day = end - _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            due += 1
            if is_done(logs, habit, day.isoformat()):
                done += 1
    if not due:
        return 0.0
    return round(100 * done / due, 1)


def average_done_rate_last_35_days(logs, habits, end_date=None):
    """Mean done rate across all habits over the last 35 days.

    Each habit's rate is its done days / 35 (via
    done_rate_for_habit), averaged and shown as a percent;
    0.0 when there are no habits. The 35-day form of
    average_done_rate_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return 0.0
    date_strs = [(end - _timedelta(days=i)).isoformat() for i in range(35)]
    rates = [done_rate_for_habit(logs, habit, date_strs) for habit in habits]
    return round(100 * sum(rates) / len(rates), 1)


def habit_with_most_done_last_200_days(logs, habits, end_date=None):
    """(name, count) for the habit with the most done in 200 days.

    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(200)]
    best_name, best_count = "", 0
    for habit in habits:
        count = sum(1 for day in window if is_done(logs, habit, day))
        if count > best_count:
            best_name, best_count = habit["name"], count
    return best_name, best_count


def habit_with_least_minutes_last_200_days(logs, habits, end_date=None):
    """(name, minutes) for the habit with the least minutes in 200 days.

    Only habits with minutes above 0 count, so a
    habit with no minutes in the window is never the "least".
    ("", 0) when there are no habits (or nothing in the window).
    First habit wins a tie (creation order), mirroring the
    60-day form for the longer window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    habits = list(habits or [])
    if not habits:
        return "", 0
    window = [(end - _timedelta(days=i)).isoformat() for i in range(200)]
    best_name, best_minutes = "", 0
    for habit in habits:
        minutes = sum(minutes_for(logs, habit.get("id"), day)
                      for day in window)
        if minutes > 0 and (best_minutes == 0 or minutes < best_minutes):
            best_name, best_minutes = habit["name"], minutes
    return best_name, best_minutes
