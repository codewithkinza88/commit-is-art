"""Category summaries (pure logic, no Flet).

How each habit category (Study, Books, Health, Mind, Daily Life)
is doing on a given day: how many habits, how many done, the
percent, and the minutes logged.
"""

from app.tracker import daily_summary, is_done, minutes_for


def category_summary(logs, habits, date_str):
    """One entry per category that has at least one habit."""
    summary = {}
    for habit in habits or []:
        category = habit.get("category", "Daily Life")
        entry = summary.setdefault(
            category, {"category": category, "total": 0, "done": 0,
                       "minutes": 0})
        entry["total"] += 1
        if is_done(logs, habit, date_str):
            entry["done"] += 1
        entry["minutes"] += minutes_for(logs, habit["id"], date_str)
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    return summary


def best_category(logs, habits, date_str):
    """The category with the highest % done today (None if no habits).

    Ties are broken by most minutes, then by category name.
    """
    summary = category_summary(logs, habits, date_str)
    if not summary:
        return None
    return max(summary.values(),
               key=lambda e: (e["percent"], e["minutes"], e["category"]))


def legend_categories(habits):
    """Categories present in the garden, in first-appearance order.

    Used for the garden's legend line, so every colour in the garden
    means something. [] when there are no habits.
    """
    seen = []
    for habit in (habits or []):
        category = habit.get("category") or "Daily Life"
        if category not in seen:
            seen.append(category)
    return seen


def total_minutes_by_category(logs, habits, date_str):
    """Minutes logged per category on a date (uses daily_summary data)."""
    summary = daily_summary(logs, habits, date_str)
    minutes = {}
    for habit in habits or []:
        category = habit.get("category", "Daily Life")
        minutes[category] = minutes.get(category, 0) + summary["minutes_per_habit"].get(habit["name"], 0)
    return minutes

def categories_used(habits):
    """Sorted unique categories present in the habits.

    The sorted form of legend_categories; [] when there are no
    habits.
    """
    return sorted({(habit.get("category") or "Daily Life")
                   for habit in (habits or [])})

def count_categories(habits):
    """How many distinct categories the habits use (0 when none).

    The count form of categories_used.
    """
    return len(categories_used(habits))

def best_category_minutes(logs, habits, date_str):
    """Minutes of the best category on a date (0 when no habits).

    The minutes of the entry best_category returns.
    """
    entry = best_category(logs, habits, date_str)
    return entry["minutes"] if entry else 0

def worst_category(logs, habits, date_str):
    """The category with the lowest % done today (None if no habits).

    Mirror of best_category with min instead of max over the same
    (percent, minutes, category) key, so ties break by fewest
    minutes then smallest category name.
    """
    summary = category_summary(logs, habits, date_str)
    if not summary:
        return None
    return min(summary.values(),
               key=lambda e: (e["percent"], e["minutes"], e["category"]))

def best_category_by_done_rate(logs, habits, end_date=None):
    """The category with the highest done rate this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date
    (total = due habit-days, done = done ticks, minutes logged
    that week); None when there are no categories. Ties break by
    most minutes, then category name, mirroring best_category.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(
                category, {"category": category, "total": 0, "done": 0,
                           "minutes": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    if not summary:
        return None
    return max(summary.values(),
               key=lambda e: (e["percent"], e["minutes"], e["category"]))

def category_with_lowest_done_rate(logs, habits, end_date=None):
    """The category with the lowest done rate this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date
    (total = due habit-days, done = done ticks, minutes logged
    that week); None when there are no categories. Mirror of
    best_category_by_done_rate with min instead of max, so ties
    break by fewest minutes, then category name.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(
                category, {"category": category, "total": 0, "done": 0,
                           "minutes": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    if not summary:
        return None
    return min(summary.values(),
               key=lambda e: (e["percent"], e["minutes"], e["category"]))

def count_categories_with_done(logs, habits, end_date=None):
    """How many categories have at least one done tick this week.

    0 when no category has a done tick (or there are no habits).
    The count form beside category_with_lowest_done_rate.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    done_categories = set()
    for i in range(end.weekday() + 1):
        day = monday + _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            if is_done(logs, habit, day.isoformat()):
                done_categories.add(habit.get("category") or "Daily Life")
    return len(done_categories)

def category_with_highest_done_rate(logs, habits, end_date=None):
    """The category with the highest done rate this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date;
    None when there are no categories. The highest-rate form
    beside best_category_by_done_rate, which it mirrors.
    """
    return best_category_by_done_rate(logs, habits, end_date)

def count_categories_with_minutes(logs, habits, end_date=None):
    """How many categories have at least one logged minute this week.

    0 when no category logged a minute (or there are no habits).
    The minutes form beside count_categories_with_done.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    minute_categories = set()
    for i in range(end.weekday() + 1):
        day = monday + _timedelta(days=i)
        for habit in habits_due_on(habits or [], day.weekday()):
            if minutes_for(logs, habit.get("id"), day.isoformat()):
                minute_categories.add(habit.get("category") or "Daily Life")
    return len(minute_categories)

def category_names_by_minutes(logs, habits, date_str):
    """Category names sorted by minutes logged on a date, most first.

    Ties break by name, so the order is stable; [] when there are
    no habits. The minutes form of best_category, for a single
    date instead of one winner.
    """
    summary = category_summary(logs, habits, date_str)
    scored = [(entry["category"], entry["minutes"])
              for entry in summary.values()]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return [name for name, _minutes in scored]

def category_with_most_minutes(logs, habits, end_date=None):
    """The category with the most minutes logged this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date;
    None when there are no categories. Ties break by done rate,
    then category name, mirroring best_category_by_done_rate.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(
                category, {"category": category, "total": 0, "done": 0,
                           "minutes": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    if not summary:
        return None
    return max(summary.values(),
               key=lambda e: (e["minutes"], e["percent"], e["category"]))

def category_with_most_done(logs, habits, end_date=None):
    """The category with the most done ticks this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date;
    None when there are no categories. Ties break by most
    minutes, then category name, mirroring
    best_category_by_done_rate.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(
                category, {"category": category, "total": 0, "done": 0,
                           "minutes": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    if not summary:
        return None
    return max(summary.values(),
               key=lambda e: (e["done"], e["minutes"], e["category"]))

def category_names_by_done_rate(logs, habits, end_date=None):
    """Category names sorted by done rate this week, best first.

    The done rate is each category's done ticks / due ticks over
    the calendar week Mon..end_date; ties break by name, so the
    order is stable; [] when there are no habits. The rate form
    of category_names_by_minutes.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"total": 0, "done": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
    scored = [(name, round(100 * entry["done"] / entry["total"])
               if entry["total"] else 0)
              for name, entry in summary.items()]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return [name for name, _percent in scored]

def category_with_lowest_minutes(logs, habits, end_date=None):
    """The category with the fewest minutes logged this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date;
    None when there are no categories. Mirror of
    category_with_most_minutes with min instead of max, so ties
    break by done rate, then category name.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(
                category, {"category": category, "total": 0, "done": 0,
                           "minutes": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    if not summary:
        return None
    return min(summary.values(),
               key=lambda e: (e["minutes"], e["percent"], e["category"]))

def category_with_lowest_done(logs, habits, end_date=None):
    """The category with the fewest done ticks this week.

    A category entry dict {"category", "total", "done",
    "minutes", "percent"} over the calendar week Mon..end_date;
    None when there are no categories. Mirror of
    category_with_most_done with min instead of max, so ties
    break by fewest minutes, then category name.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = end - _timedelta(days=end.weekday())
    week_days = [monday + _timedelta(days=i)
                 for i in range(end.weekday() + 1)]
    summary = {}
    for day in week_days:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(
                category, {"category": category, "total": 0, "done": 0,
                           "minutes": 0})
            entry["total"] += 1
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    for entry in summary.values():
        total = entry["total"]
        entry["percent"] = round(100 * entry["done"] / total) if total else 0
    if not summary:
        return None
    return min(summary.values(),
               key=lambda e: (e["done"], e["minutes"], e["category"]))


def category_with_most_done_last_30_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done ticks
    in the last 30 days.

    Done ticks over the 30 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no done ticks in the window. Ties break by most
    minutes, then category name, mirroring category_with_most_done
    for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(29, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_30_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 30 days.

    Minutes over the 30 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no minutes in the window. Ties break by most
    done ticks, then category name, mirroring
    category_with_most_minutes for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(29, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_most_done_last_60_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done ticks
    in the last 60 days.

    Done ticks over the 60 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no done ticks in the window. Ties break by most
    minutes, then category name, mirroring category_with_most_done
    for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(59, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_60_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 60 days.

    Minutes over the 60 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no minutes in the window. Ties break by most
    done ticks, then category name, mirroring
    category_with_most_minutes for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(59, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_30_days(logs, habits, end_date=None):
    """(category, done) for the category with the fewest done ticks
    in the last 30 days.

    Done ticks over the 30 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no done ticks in the window. Only categories
    with done ticks above 0 count, so a category with none is
    never the "lowest". Ties break by fewest minutes, then
    category name, mirroring category_with_lowest_done for the
    rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(29, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_30_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the fewest minutes
    in the last 30 days.

    Minutes over the 30 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no minutes in the window. Only categories
    with minutes above 0 count, so a category with none is
    never the "lowest". Ties break by fewest done ticks, then
    category name, mirroring category_with_lowest_minutes for the
    rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(29, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_90_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done ticks
    in the last 90 days.

    Done ticks over the 90 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no done ticks in the window. Ties break by most
    minutes, then category name, mirroring category_with_most_done
    for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(89, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_90_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 90 days.

    Minutes over the 90 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no minutes in the window. Ties break by most
    done ticks, then category name, mirroring
    category_with_most_minutes for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(89, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_60_days(logs, habits, end_date=None):
    """(category, done) for the category with the fewest done ticks
    in the last 60 days.

    Done ticks over the 60 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no done ticks in the window. Only categories
    with done ticks above 0 count, so a category with none is
    never the "lowest". Ties break by fewest minutes, then
    category name, mirroring category_with_lowest_done for the
    rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(59, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_most_done_last_120_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done ticks
    in the last 120 days.

    Done ticks over the 120 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no done ticks in the window. Ties break by most
    minutes, then category name, mirroring category_with_most_done
    for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(119, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_120_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 120 days.

    Minutes over the 120 days ending on end_date, counted per
    category from the habits due each day; ("", 0) when there are
    no habits or no minutes in the window. Ties break by most
    done ticks, then category name, mirroring
    category_with_most_minutes for the rolling window.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(119, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_minutes_last_60_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 60 days.

    Counted per category from the habits due each day over the
    60 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(59, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_150_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 150 days.

    Counted per category from the habits due each day over the
    150 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(149, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_150_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 150 days.

    Counted per category from the habits due each day over the
    150 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(149, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_most_done_last_180_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 180 days.

    Counted per category from the habits due each day over the
    180 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(179, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_180_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 180 days.

    Counted per category from the habits due each day over the
    180 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(179, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_90_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 90 days.

    Counted per category from the habits due each day over the
    90 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(89, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_90_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 90 days.

    Counted per category from the habits due each day over the
    90 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(89, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_120_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 120 days.

    Counted per category from the habits due each day over the
    120 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(119, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_120_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 120 days.

    Counted per category from the habits due each day over the
    120 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(119, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_240_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 240 days.

    Counted per category from the habits due each day over the
    240 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(239, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_240_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 240 days.

    Counted per category from the habits due each day over the
    240 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(239, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_most_done_last_300_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 300 days.

    Counted per category from the habits due each day over the
    300 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(299, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_300_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 300 days.

    Counted per category from the habits due each day over the
    300 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(299, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_most_done_last_365_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 365 days.

    Counted per category from the habits due each day over the
    365 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(364, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_365_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 365 days.

    Counted per category from the habits due each day over the
    365 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(364, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_150_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 150 days.

    Counted per category from the habits due each day over the
    150 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(149, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_150_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 150 days.

    Counted per category from the habits due each day over the
    150 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(149, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_180_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 180 days.

    Counted per category from the habits due each day over the
    180 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(179, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_180_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 180 days.

    Counted per category from the habits due each day over the
    180 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(179, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_240_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 240 days.

    Counted per category from the habits due each day over the
    240 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(239, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_240_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 240 days.

    Counted per category from the habits due each day over the
    240 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(239, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_300_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 300 days.

    Counted per category from the habits due each day over the
    300 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(299, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_300_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 300 days.

    Counted per category from the habits due each day over the
    300 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(299, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_28_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 28 days.

    Counted per category from the habits due each day over the
    28 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(27, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_28_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 28 days.

    Counted per category from the habits due each day over the
    28 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(27, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_28_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 28 days.

    Counted per category from the habits due each day over the
    28 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(27, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_28_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 28 days.

    Counted per category from the habits due each day over the
    28 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(27, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_100_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 100 days.

    Counted per category from the habits due each day over the
    100 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(99, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_100_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 100 days.

    Counted per category from the habits due each day over the
    100 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(99, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_35_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 35 days.

    Counted per category from the habits due each day over the
    35 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(34, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_most_minutes_last_35_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the most minutes
    in the last 35 days.

    Counted per category from the habits due each day over the
    35 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(34, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    if best[1]["minutes"] == 0:
        return "", 0
    return best[0], best[1]["minutes"]


def category_with_lowest_done_last_35_days(logs, habits, end_date=None):
    """(category, done) for the category with the lowest done
    in the last 35 days.

    Counted per category from the habits due each day over the
    35 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(34, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["done"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_35_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 35 days.

    Counted per category from the habits due each day over the
    35 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(34, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]


def category_with_most_done_last_200_days(logs, habits, end_date=None):
    """(category, done) for the category with the most done
    in the last 200 days.

    Counted per category from the habits due each day over the
    200 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by minutes, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(199, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    if not summary:
        return "", 0
    best = max(summary.items(),
               key=lambda kv: (kv[1]["done"], kv[1]["minutes"], kv[0]))
    if best[1]["done"] == 0:
        return "", 0
    return best[0], best[1]["done"]


def category_with_lowest_minutes_last_200_days(logs, habits, end_date=None):
    """(category, minutes) for the category with the lowest minutes
    in the last 200 days.

    Counted per category from the habits due each day over the
    200 days ending on end_date; ("", 0) when there are no habits
    or nothing in the window. Ties break by done, then category
    name, mirroring the rolling-window category helpers.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    from app.schedule import habits_due_on

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    window = [end - _timedelta(days=i) for i in range(199, -1, -1)]
    summary = {}
    for day in window:
        for habit in habits_due_on(habits or [], day.weekday()):
            category = habit.get("category") or "Daily Life"
            entry = summary.setdefault(category, {"done": 0, "minutes": 0})
            if is_done(logs, habit, day.isoformat()):
                entry["done"] += 1
            entry["minutes"] += minutes_for(logs, habit.get("id"),
                                            day.isoformat())
    done = {k: v for k, v in summary.items() if v["minutes"] > 0}
    if not done:
        return "", 0
    best = min(done.items(),
               key=lambda kv: (kv[1]["minutes"], kv[1]["done"], kv[0]))
    return best[0], best[1]["minutes"]
