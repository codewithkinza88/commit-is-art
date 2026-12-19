"""Which habits are due on a given weekday (pure logic, no Flet).

A habit may carry an optional "days" list of weekday numbers
(Monday=0 .. Sunday=6). A habit without "days" is due every day.
"""

WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def habits_due_on(habits, weekday):
    """Habits due on weekday (0=Mon .. 6=Sun)."""
    due = []
    for h in habits:
        days = h.get("days")
        if not days:
            due.append(h)
        elif weekday in days:
            due.append(h)
    return due


def is_due_today(habit, weekday):
    """True when the habit is due on weekday (0=Mon .. 6=Sun).

    A habit without a "days" list is due every day.
    """
    days = (habit or {}).get("days")
    if not days:
        return True
    return weekday in days


def habits_not_due_today(habits, weekday):
    """Habits not due on weekday (0=Mon .. 6=Sun).

    Creation order is kept; [] when every habit is due that day
    (or there are no habits). The mirror of habits_due_on.
    """
    return [h for h in (habits or []) if not is_due_today(h, weekday)]


def due_today_names(habits, weekday):
    """Names of the habits due on weekday (0=Mon .. 6=Sun).

    Creation order is kept; [] when nothing is due that day
    (or there are no habits).
    """
    return [h.get("name", "") for h in habits_due_on(habits or [], weekday)]


def due_this_week(habits, weekday):
    """Habits due on any day from weekday through Sunday.

    The rest of this week (Mon=0 .. Sun=6): a habit counts when it is
    due on weekday itself or any later day of the week. A habit
    without "days" is due every day, so it always counts.
    """
    due = []
    for h in (habits or []):
        days = h.get("days")
        if not days:
            due.append(h)
        elif any(day >= weekday for day in days):
            due.append(h)
    return due



def habits_due_tomorrow(habits, weekday):
    """Habits due on the next weekday (wraps Sunday -> Monday)."""
    return habits_due_on(habits, (weekday + 1) % 7)


def count_due_today_undone(habits, logs, weekday, date_str):
    """How many habits due on weekday are still not done on date_str.

    Due habits come from habits_due_on; a habit counts as done when
    tracker.is_done says so (ticked, or minutes reached its target).
    0 when nothing is due or everything due is already done.
    """
    from app.tracker import is_done

    return sum(1 for habit in habits_due_on(habits or [], weekday)
               if not is_done(logs or {}, habit, date_str))


def count_due_today(habits, weekday):
    """How many habits are due on weekday (0 when none)."""
    return len(habits_due_on(habits or [], weekday))


def count_due_tomorrow(habits, weekday):
    """How many habits are due on the next weekday (0 when none).

    Count form of habits_due_tomorrow; wraps Sunday -> Monday.
    """
    return len(habits_due_tomorrow(habits or [], weekday))


def count_due_this_week(habits, weekday):
    """How many habits are due at least once from weekday to Sunday."""
    return len(due_this_week(habits or [], weekday))


def next_due_weekday(habit, weekday):
    """Next weekday number (0=Mon .. 6=Sun) the habit is due, starting
    from the given weekday (inclusive, wraps Sunday -> Monday).

    A habit without a "days" list is due every day, so it is due on
    the given weekday itself.
    """
    days = (habit or {}).get("days")
    if not days:
        return weekday % 7
    for offset in range(7):
        candidate = (weekday + offset) % 7
        if candidate in days:
            return candidate
    return weekday % 7


def count_due_on_weekday(habits, weekday):
    """How many habits are due on weekday (0=Mon .. 6=Sun).

    Mirror of count_due_today, but for any weekday instead of
    just today; 0 when nothing is due that day.
    """
    return len(habits_due_on(habits or [], weekday))


def next_due_weekday_name(habit, weekday):
    """Short name of the next weekday the habit is due.

    The weekday_name of next_due_weekday(habit, weekday), e.g.
    "Wed" for a Mon/Wed/Fri habit asked on a Tuesday.
    """
    return weekday_name(next_due_weekday(habit, weekday))


def weekday_of(date_str):
    """Weekday number (0=Mon .. 6=Sun) for an ISO date string.

    -1 when the text is not a valid date — handy before a date is
    used to look up due habits.
    """
    from datetime import date as _date

    if not isinstance(date_str, str):
        return -1
    try:
        return _date.fromisoformat(date_str.strip()).weekday()
    except ValueError:
        return -1


def habits_due_every_day(habits):
    """Habits with no "days" list, i.e. due every single day.

    Creation order is kept; [] when every habit has set days (or
    there are no habits).
    """
    return [h for h in (habits or []) if not h.get("days")]


def count_due_every_day(habits):
    """How many habits are due every single day (0 when none).

    Count form of habits_due_every_day.
    """
    return len(habits_due_every_day(habits or []))


def weekday_name(weekday):
    """Short name for a weekday number, e.g. 0 -> 'Mon'."""
    if 0 <= weekday <= 6:
        return WEEKDAYS[weekday]
    return "?"


def habits_due_on_weekday_name(habits, name):
    """Habits due on the weekday named by its short name.

    "Tue" means weekday 1; creation order is kept. [] when the
    name is unknown (or there are no habits).
    """
    if not isinstance(name, str):
        return []
    short = name.strip().title()[:3]
    if short not in WEEKDAYS:
        return []
    return habits_due_on(habits or [], WEEKDAYS.index(short))

def due_tomorrow_names(habits, weekday):
    """Names of the habits due tomorrow (0=Mon .. 6=Sun).

    Creation order is kept; [] when nothing is due tomorrow
    (or there are no habits). Mirror of due_today_names.
    """
    return [h.get("name", "")
            for h in habits_due_tomorrow(habits or [], weekday)]

def count_due_today_done(habits, logs, weekday, date_str):
    """How many habits due on weekday are already done on date_str.

    Due habits come from habits_due_on; a habit counts as done when
    tracker.is_done says so. 0 when nothing is due or nothing due
    is done yet. Mirror of count_due_today_undone.
    """
    from app.tracker import is_done

    return sum(1 for habit in habits_due_on(habits or [], weekday)
               if is_done(logs or {}, habit, date_str))

def habits_not_due_tomorrow(habits, weekday):
    """Habits not due tomorrow ((weekday + 1) % 7, 0=Mon .. 6=Sun).

    Creation order is kept; [] when every habit is due tomorrow
    (or there are no habits). Mirror of habits_not_due_today.
    """
    tomorrow = (weekday + 1) % 7
    return [h for h in (habits or []) if not is_due_today(h, tomorrow)]

def due_this_week_names(habits, weekday):
    """Names of the habits due this week, creation order.

    The names form of due_this_week; [] when nothing is due this
    week (or there are no habits). Mirror of due_today_names.
    """
    return [h.get("name", "")
            for h in due_this_week(habits or [], weekday)]

def due_next_week_names(habits, end_date=None):
    """Names of the habits due next week (next Mon..Sun).

    A habit counts when it is due on any day of next week; a
    habit without "days" is due every day, so it always counts.
    Creation order is kept; [] when nothing is due next week
    (or there are no habits).
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    next_monday = end - _timedelta(days=end.weekday()) + _timedelta(days=7)
    names = []
    for habit in (habits or []):
        if any(is_due_today(habit, (next_monday + _timedelta(days=i)).weekday())
               for i in range(7)):
            names.append(habit.get("name", ""))
    return names

def count_due_next_week(habits, end_date=None):
    """How many habits are due next week (0 when none).

    The count form of due_next_week_names.
    """
    return len(due_next_week_names(habits, end_date))

def due_tomorrow_habit_names(habits, end_date=None):
    """Names of the habits due tomorrow, from end_date.

    Tomorrow is the day after end_date; a habit without "days"
    is due every day, so it always counts. Creation order is
    kept; [] when nothing is due tomorrow (or there are no
    habits). The date-based form beside due_tomorrow_names.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    tomorrow = end + _timedelta(days=1)
    return [habit.get("name", "")
            for habit in habits_due_on(habits or [], tomorrow.weekday())]

def count_habits_due_tomorrow(habits, end_date=None):
    """How many habits are due tomorrow, from end_date (0 when none).

    The count form of due_tomorrow_habit_names.
    """
    return len(due_tomorrow_habit_names(habits, end_date))

def due_today_habit_names(habits, end_date=None):
    """Names of the habits due today, from end_date.

    Today is end_date itself; a habit without "days" is due
    every day, so it always counts. Creation order is kept;
    [] when nothing is due today (or there are no habits). The
    date-based form beside due_today_names.
    """
    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    return [habit.get("name", "")
            for habit in habits_due_on(habits or [], end.weekday())]

def count_habits_due_today(habits, end_date=None):
    """How many habits are due today, from end_date (0 when none).

    The count form of due_today_habit_names.
    """
    return len(due_today_habit_names(habits, end_date))

def count_habits_due_this_week(habits, end_date=None):
    """How many habits are due in the week Mon..end_date (0 when none).

    A habit counts when it is due on any day of the week; a habit
    without "days" is due every day, so it always counts. The
    count form of due_this_week, for the week ending on end_date.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    count = 0
    for habit in (habits or []):
        if any(habits_due_on([habit],
                             (monday + _timedelta(days=i)).weekday())
               for i in range(end.weekday() + 1)):
            count += 1
    return count

def count_habits_due_next_week(habits, end_date=None):
    """How many habits are due next week (next Mon..Sun, 0 when none).

    A habit counts when it is due on any day of next week; a habit
    without "days" is due every day, so it always counts. The
    count form of due_next_week_names, for the week after
    end_date's week.
    """
    return len(due_next_week_names(habits, end_date))


def count_habits_due_last_week(habits, end_date=None):
    """How many habits are due last week (last Mon..Sun, 0 when none).

    A habit counts when it is due on any day of the week before
    end_date's week; a habit without "days" is due every day, so
    it always counts. The last-week form of
    count_habits_due_this_week, for the week before end_date's
    week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    last_monday = (end - _timedelta(days=end.weekday())
                   - _timedelta(days=7))
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit,
                            (last_monday + _timedelta(days=i)).weekday())
               for i in range(7)):
            count += 1
    return count


def count_habits_due_this_month(habits, year, month):
    """How many habits are due in a calendar month (0 when none).

    A habit counts when it is due on any day of the month; a habit
    without "days" is due every day, so it always counts. The
    month form of count_habits_due_this_week, for the calendar
    month given by year and month.
    """
    import calendar as _calendar

    from datetime import date as _date

    days_in_month = _calendar.monthrange(year, month)[1]
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, _date(year, month, day).weekday())
               for day in range(1, days_in_month + 1)):
            count += 1
    return count


def count_habits_due_last_month(habits, end_date=None):
    """How many habits are due in the month before end_date (0 when none).

    A habit counts when it is due on any day of the previous
    month; a habit without "days" is due every day, so it always
    counts. The last-month form of count_habits_due_this_month,
    for the calendar month before end_date's month.
    """
    import calendar as _calendar

    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    if end.month == 1:
        year, month = end.year - 1, 12
    else:
        year, month = end.year, end.month - 1
    days_in_month = _calendar.monthrange(year, month)[1]
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, _date(year, month, day).weekday())
               for day in range(1, days_in_month + 1)):
            count += 1
    return count


def count_habits_due_last_year(habits, end_date=None):
    """How many habits are due in the year before end_date (0 when none).

    A habit counts when it is due on any day of the previous
    year; a habit without "days" is due every day, so it always
    counts. The last-year form of count_habits_due_last_month,
    for the calendar year before end_date's year.
    """
    import calendar as _calendar

    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    year = end.year - 1
    count = 0
    for habit in (habits or []):
        due = False
        for month in range(1, 13):
            days_in_month = _calendar.monthrange(year, month)[1]
            if any(is_due_today(habit, _date(year, month, day).weekday())
                   for day in range(1, days_in_month + 1)):
                due = True
                break
        if due:
            count += 1
    return count


def count_habits_due_yesterday(habits, end_date=None):
    """How many habits are due yesterday, from end_date (0 when none).

    The count form of due_today_habit_names for the day before
    end_date; a habit without "days" is due every day, so it
    always counts.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    yesterday = end - _timedelta(days=1)
    return len(habits_due_on(habits or [], yesterday.weekday()))


def count_habits_due_last_30_days(habits, end_date=None):
    """How many habits are due in the 30 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    30-day form of count_habits_due_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(30)):
            count += 1
    return count


def count_habits_due_last_90_days(habits, end_date=None):
    """How many habits are due in the 90 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    90-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(90)):
            count += 1
    return count


def count_habits_due_next_year(habits, end_date=None):
    """How many habits are due in the year after end_date (0 when none).

    A habit counts when it is due on any day of the next year; a
    habit without "days" is due every day, so it always counts.
    The next-year form of count_habits_due_last_year, for the
    calendar year after end_date's year.
    """
    import calendar as _calendar

    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    year = end.year + 1
    count = 0
    for habit in (habits or []):
        due = False
        for month in range(1, 13):
            days_in_month = _calendar.monthrange(year, month)[1]
            if any(is_due_today(habit, _date(year, month, day).weekday())
                   for day in range(1, days_in_month + 1)):
                due = True
                break
        if due:
            count += 1
    return count


def count_due_this_month(habits, year, month):
    """How many habits are due in a calendar month (0 when none).

    A habit counts when it is due on any day of the month; a habit
    without "days" is due every day, so it always counts. The
    short count form of count_habits_due_this_month.
    """
    import calendar as _calendar

    from datetime import date as _date

    days_in_month = _calendar.monthrange(year, month)[1]
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, _date(year, month, day).weekday())
               for day in range(1, days_in_month + 1)):
            count += 1
    return count


def count_due_last_week(habits, end_date=None):
    """How many habits are due last week (0 when none).

    The short count form of count_habits_due_last_week, for the
    week before end_date's week.
    """
    return count_habits_due_last_week(habits, end_date)


def count_habits_due_last_7_days(habits, end_date=None):
    """How many habits are due in the 7 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    7-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(7)):
            count += 1
    return count


def count_habits_due_last_14_days(habits, end_date=None):
    """How many habits are due in the 14 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    14-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(14)):
            count += 1
    return count


def count_habits_due_last_180_days(habits, end_date=None):
    """How many habits are due in the 180 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    180-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(180)):
            count += 1
    return count


def count_habits_due_last_365_days(habits, end_date=None):
    """How many habits are due in the 365 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    365-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(365)):
            count += 1
    return count


def count_due_last_month(habits, year, month):
    """How many habits are due in the month before year/month (0 when none).

    A habit counts when it is due on any day of the previous
    month; a habit without "days" is due every day, so it always
    counts. The short count form of count_habits_due_last_month,
    for the calendar month before the given month.
    """
    if month == 1:
        prev_year, prev_month = year - 1, 12
    else:
        prev_year, prev_month = year, month - 1
    return count_habits_due_this_month(habits, prev_year, prev_month)


def count_due_next_year(habits, end_date=None):
    """How many habits are due next year (0 when none).

    The short count form of count_habits_due_next_year, for the
    calendar year after end_date's year.
    """
    return count_habits_due_next_year(habits, end_date)


def count_habits_due_last_21_days(habits, end_date=None):
    """How many habits are due in the 21 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    21-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(21)):
            count += 1
    return count


def count_habits_due_last_45_days(habits, end_date=None):
    """How many habits are due in the 45 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    45-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(45)):
            count += 1
    return count


def count_habits_due_last_75_days(habits, end_date=None):
    """How many habits are due in the 75 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    75-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(75)):
            count += 1
    return count


def count_habits_due_last_150_days(habits, end_date=None):
    """How many habits are due in the 150 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    150-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(150)):
            count += 1
    return count


def count_due_this_year(habits, end_date=None):
    """How many habits are due this year (0 when none).

    A habit counts when it is due on any day of end_date's
    calendar year; a habit without "days" is due every day, so
    it always counts. The this-year form of count_due_next_year.
    """
    import calendar as _calendar

    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    year = end.year
    count = 0
    for habit in (habits or []):
        due = False
        for month in range(1, 13):
            days_in_month = _calendar.monthrange(year, month)[1]
            if any(is_due_today(habit, _date(year, month, day).weekday())
                   for day in range(1, days_in_month + 1)):
                due = True
                break
        if due:
            count += 1
    return count


def count_due_last_year(habits, end_date=None):
    """How many habits are due last year (0 when none).

    The short count form of count_habits_due_last_year, for the
    calendar year before end_date's year.
    """
    return count_habits_due_last_year(habits, end_date)


def count_habits_due_last_240_days(habits, end_date=None):
    """How many habits are due in the 240 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    240-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(240)):
            count += 1
    return count


def count_habits_due_last_60_days(habits, end_date=None):
    """How many habits are due in the 60 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    60-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(60)):
            count += 1
    return count


def count_habits_due_last_120_days(habits, end_date=None):
    """How many habits are due in the 120 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    120-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(120)):
            count += 1
    return count


def count_due_last_21_days(habits, end_date=None):
    """How many habits are due in the last 21 days (0 when none).

    The short count form of count_habits_due_last_21_days, for the 21 days
    ending on end_date.
    """
    return count_habits_due_last_21_days(habits, end_date)


def count_due_last_45_days(habits, end_date=None):
    """How many habits are due in the last 45 days (0 when none).

    The short count form of count_habits_due_last_45_days, for the 45 days
    ending on end_date.
    """
    return count_habits_due_last_45_days(habits, end_date)


def count_habits_due_last_300_days(habits, end_date=None):
    """How many habits are due in the 300 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    300-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(300)):
            count += 1
    return count


def count_due_last_7_days(habits, end_date=None):
    """How many habits are due in the last 7 days (0 when none).

    The short count form of count_habits_due_last_7_days, for the 7 days
    ending on end_date.
    """
    return count_habits_due_last_7_days(habits, end_date)


def count_due_last_14_days(habits, end_date=None):
    """How many habits are due in the last 14 days (0 when none).

    The short count form of count_habits_due_last_14_days, for the 14 days
    ending on end_date.
    """
    return count_habits_due_last_14_days(habits, end_date)


def count_due_last_30_days(habits, end_date=None):
    """How many habits are due in the last 30 days (0 when none).

    The short count form of count_habits_due_last_30_days, for the 30 days
    ending on end_date.
    """
    return count_habits_due_last_30_days(habits, end_date)


def count_due_last_90_days(habits, end_date=None):
    """How many habits are due in the last 90 days (0 when none).

    The short count form of count_habits_due_last_90_days, for the 90 days
    ending on end_date.
    """
    return count_habits_due_last_90_days(habits, end_date)


def count_due_last_60_days(habits, end_date=None):
    """How many habits are due in the last 60 days (0 when none).

    The short count form of count_habits_due_last_60_days, for the
    60 days ending on end_date.
    """
    return count_habits_due_last_60_days(habits, end_date)


def count_due_last_75_days(habits, end_date=None):
    """How many habits are due in the last 75 days (0 when none).

    The short count form of count_habits_due_last_75_days, for the
    75 days ending on end_date.
    """
    return count_habits_due_last_75_days(habits, end_date)


def count_due_last_120_days(habits, end_date=None):
    """How many habits are due in the last 120 days (0 when none).

    The short count form of count_habits_due_last_120_days, for the
    120 days ending on end_date.
    """
    return count_habits_due_last_120_days(habits, end_date)


def count_due_last_180_days(habits, end_date=None):
    """How many habits are due in the last 180 days (0 when none).

    The short count form of count_habits_due_last_180_days, for the
    180 days ending on end_date.
    """
    return count_habits_due_last_180_days(habits, end_date)


def count_due_last_240_days(habits, end_date=None):
    """How many habits are due in the last 240 days (0 when none).

    The short count form of count_habits_due_last_240_days, for the
    240 days ending on end_date.
    """
    return count_habits_due_last_240_days(habits, end_date)


def count_due_last_365_days(habits, end_date=None):
    """How many habits are due in the last 365 days (0 when none).

    The short count form of count_habits_due_last_365_days, for the
    365 days ending on end_date.
    """
    return count_habits_due_last_365_days(habits, end_date)


def count_due_last_150_days(habits, end_date=None):
    """How many habits are due in the last 150 days (0 when none).

    The short count form of count_habits_due_last_150_days, for the
    150 days ending on end_date.
    """
    return count_habits_due_last_150_days(habits, end_date)


def count_due_last_300_days(habits, end_date=None):
    """How many habits are due in the last 300 days (0 when none).

    The short count form of count_habits_due_last_300_days, for the
    300 days ending on end_date.
    """
    return count_habits_due_last_300_days(habits, end_date)


def count_habits_due_last_28_days(habits, end_date=None):
    """How many habits are due in the 28 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    28-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(28)):
            count += 1
    return count


def count_due_last_28_days(habits, end_date=None):
    """How many habits are due in the last 28 days (0 when none).

    The short count form of count_habits_due_last_28_days, for the
    28 days ending on end_date.
    """
    return count_habits_due_last_28_days(habits, end_date)


def count_habits_due_last_100_days(habits, end_date=None):
    """How many habits are due in the 100 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    100-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(100)):
            count += 1
    return count


def count_due_last_100_days(habits, end_date=None):
    """How many habits are due in the last 100 days (0 when none).

    The short count form of count_habits_due_last_100_days, for the
    100 days ending on end_date.
    """
    return count_habits_due_last_100_days(habits, end_date)


def count_habits_due_last_35_days(habits, end_date=None):
    """How many habits are due in the 35 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    35-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(35)):
            count += 1
    return count


def count_due_last_35_days(habits, end_date=None):
    """How many habits are due in the last 35 days (0 when none).

    The short count form of count_habits_due_last_35_days, for the
    35 days ending on end_date.
    """
    return count_habits_due_last_35_days(habits, end_date)


def count_habits_due_last_200_days(habits, end_date=None):
    """How many habits are due in the 200 days to end_date (0 when none).

    A habit counts when it is due on any day of the window; a habit
    without "days" is due every day, so it always counts. The
    200-day form of count_habits_due_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    count = 0
    for habit in (habits or []):
        if any(is_due_today(habit, (end - _timedelta(days=i)).weekday())
               for i in range(200)):
            count += 1
    return count


def count_due_last_200_days(habits, end_date=None):
    """How many habits are due in the last 200 days (0 when none).

    The short count form of count_habits_due_last_200_days, for the
    200 days ending on end_date.
    """
    return count_habits_due_last_200_days(habits, end_date)
