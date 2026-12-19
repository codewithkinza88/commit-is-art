"""Streak helpers (pure logic, no Flet).

Builds on app.tracker.current_streak: this module answers the
questions the garden view wants — what is the longest streak a habit
ever had, and how long ago was it last done?
"""

from datetime import date, timedelta

from app.tracker import current_streak, is_done


def _done_dates(logs, habit, end_date=None):
    """Sorted list of dates (as date objects) the habit was done, up to end."""
    end = end_date or date.today()
    done = []
    for date_str in logs or {}:
        try:
            day = date.fromisoformat(date_str)
        except ValueError:
            continue
        if day <= end and is_done(logs, habit, date_str):
            done.append(day)
    return sorted(done)


def best_streak(logs, habit, end_date=None):
    """Longest run of consecutive done days ever (up to end_date)."""
    done = _done_dates(logs, habit, end_date)
    best = 0
    run = 0
    previous = None
    for day in done:
        if previous is not None and day == previous + timedelta(days=1):
            run += 1
        else:
            run = 1
        best = max(best, run)
        previous = day
    return best


def longest_gap(logs, habit, end_date=None):
    """Longest run of missed days between two done days.

    E.g. done Mon and Thu means a 2-day gap (Tue, Wed missed).
    0 when the habit was done fewer than twice.
    """
    done = _done_dates(logs, habit, end_date)
    if len(done) < 2:
        return 0
    return max((done[i + 1] - done[i]).days - 1
               for i in range(len(done) - 1))


def longest_streak_overall(logs, habits, end_date=None):
    """Longest best streak across all habits (0 when there are none)."""
    return max(
        (best_streak(logs, habit, end_date=end_date)
         for habit in (habits or [])),
        default=0)


def shortest_best_streak(logs, habits, end_date=None):
    """Smallest best streak across all habits (0 when there are none).

    Mirror of longest_streak_overall: the shortest ever-run any
    habit managed, so the garden can cheer on its slowest grower.
    """
    return min(
        (best_streak(logs, habit, end_date=end_date)
         for habit in (habits or [])),
        default=0)

def average_streak(logs, habits, end_date=None):
    """Mean best streak across all habits (0.0 when there are none)."""
    habits = list(habits or [])
    if not habits:
        return 0.0
    total = sum(best_streak(logs, habit, end_date=end_date)
                for habit in habits)
    return round(total / len(habits), 1)


def median_best_streak(logs, habits, end_date=None):
    """Median best streak across all habits (0.0 when there are none)."""
    values = sorted(best_streak(logs, habit, end_date=end_date)
                    for habit in (habits or []))
    if not values:
        return 0.0
    n = len(values)
    if n % 2:
        return float(values[n // 2])
    return round((values[n // 2 - 1] + values[n // 2]) / 2, 1)


def median_current_streak(logs, habits, end_date=None):
    """Median current streak across all habits (0.0 when there are none).

    Different from median_best_streak: this is about streaks alive
    right now, so a habit whose streak broke yesterday counts as 0.
    """
    values = sorted(current_streak(logs, habit, end_date=end_date)
                    for habit in (habits or []))
    if not values:
        return 0.0
    n = len(values)
    if n % 2:
        return float(values[n // 2])
    return round((values[n // 2 - 1] + values[n // 2]) / 2, 1)


def average_best_streak(logs, habits, end_date=None):
    """Mean best streak across all habits (0.0 when there are none)."""
    values = [best_streak(logs, habit, end_date=end_date)
              for habit in (habits or [])]
    if not values:
        return 0.0
    return round(sum(values) / len(values), 1)


def habits_on_streak(logs, habits, end_date=None):
    """How many habits have a live streak right now (current >= 1).

    A habit whose streak broke yesterday counts as 0, so this is
    the number of plants still growing today. 0 when there are
    no habits (or none on a streak).
    """
    return sum(1 for habit in (habits or [])
               if current_streak(logs, habit, end_date=end_date) >= 1)


def habits_with_no_streak(logs, habits, end_date=None):
    """Names of habits with no live streak right now (current == 0).

    Creation order is kept; [] when every habit is on a streak
    (or there are no habits). The mirror of habits_on_streak, for
    the plants that need a fresh start today.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) == 0]


def longest_current_streak(logs, habits, end_date=None):
    """Longest live streak across all habits (0 when there are none).

    Different from longest_streak_overall, which is about the best
    streak ever: this is the longest streak still alive right now.
    """
    return max(
        (current_streak(logs, habit, end_date=end_date)
         for habit in (habits or [])),
        default=0)


def habits_with_streak_at_least(logs, habits, minimum, end_date=None):
    """Names of habits whose current streak is at least `minimum`.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). A minimum of 0 or less lists every
    habit, since every current streak is >= 0.
    """
    minimum = max(0, int(minimum or 0))
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) >= minimum]


def habits_with_best_streak(logs, habits, end_date=None):
    """Names of the habits sharing the longest best streak ever.

    [] when there are no habits, or when no habit has any streak
    yet (a best streak of 0 is not a streak to share). Ties list
    every habit at the top, in creation order.
    """
    habits = list(habits or [])
    if not habits:
        return []
    bests = [best_streak(logs, habit, end_date=end_date)
             for habit in habits]
    top = max(bests)
    if top <= 0:
        return []
    return [habit["name"] for habit, best in zip(habits, bests)
            if best == top]


def streaks_by_habit(logs, habits, end_date=None):
    """Current streak per habit, keyed by habit id.

    {} when there are no habits. A habit whose streak broke
    counts as 0, so every habit is always in the map.
    """
    return {habit["id"]: current_streak(logs, habit, end_date=end_date)
            for habit in (habits or [])}


def streaks_sorted(logs, habits, end_date=None):
    """(name, current streak) pairs, longest streak first.

    Creation order breaks ties (the sort is stable); [] when
    there are no habits.
    """
    pairs = [(habit["name"],
              current_streak(logs, habit, end_date=end_date))
             for habit in (habits or [])]
    return sorted(pairs, key=lambda pair: pair[1], reverse=True)


def best_streaks_sorted(logs, habits, end_date=None):
    """(name, best streak) pairs, longest best streak first.

    Creation order breaks ties (the sort is stable); [] when
    there are no habits. The best-streak form of streaks_sorted.
    """
    pairs = [(habit["name"],
              best_streak(logs, habit, end_date=end_date))
             for habit in (habits or [])]
    return sorted(pairs, key=lambda pair: pair[1], reverse=True)


def count_habits_on_streak(logs, habits, end_date=None):
    """How many habits have a live streak right now (current >= 1).

    The count form of habits_on_streak; 0 when there are no
    habits (or none on a streak).
    """
    return habits_on_streak(logs, habits, end_date=end_date)


def total_streak_days(logs, habits, end_date=None):
    """Total live streak days across all habits.

    The sum of every habit's current streak — how many
    streak-days the whole garden holds right now. 0 when there
    are no habits (or none on a streak).
    """
    return sum(current_streak(logs, habit, end_date=end_date)
               for habit in (habits or []))


def days_since_last_done(logs, habit, end_date=None):
    """Days since the habit was last done (0 = done on end_date).

    Returns None when the habit was never done.
    """
    done = _done_dates(logs, habit, end_date)
    if not done:
        return None
    end = end_date or date.today()
    return (end - done[-1]).days


def streak_summary(logs, habit, end_date=None):
    """Current streak, best streak, and days since last done, in one dict."""
    end = end_date or date.today()
    return {
        "habit_id": habit["id"],
        "name": habit["name"],
        "current": current_streak(logs, habit, end_date=end),
        "best": best_streak(logs, habit, end_date=end),
        "days_since_last_done": days_since_last_done(logs, habit, end_date=end),
    }


def streak_summaries(logs, habits, end_date=None):
    """One streak_summary per habit, in creation order.

    [] when there are no habits.
    """
    end = end_date or date.today()
    return [streak_summary(logs, habit, end_date=end)
            for habit in (habits or [])]


def streak_leaderboard(logs, habits, end_date=None):
    """Habits ranked by current streak, longest first.

    Each entry is {"habit_id", "name", "current"}. Ties keep creation
    order (stable sort); [] when there are no habits.
    """
    end = end_date or date.today()
    board = [{
        "habit_id": habit["id"],
        "name": habit["name"],
        "current": current_streak(logs, habit, end_date=end),
    } for habit in (habits or [])]
    board.sort(key=lambda entry: -entry["current"])
    return board


def last_done_label(logs, habit, end_date=None):
    """Short label for when a habit was last done.

    "Done today 🌸" / "Last done yesterday" / "Last done N days ago"
    / "Not done yet 🌱" when it was never done.
    """
    days = days_since_last_done(logs, habit, end_date=end_date)
    if days is None:
        return "Not done yet 🌱"
    if days == 0:
        return "Done today 🌸"
    if days == 1:
        return "Last done yesterday"
    return f"Last done {days} days ago"

def habits_with_best_streak_at_least(logs, habits, minimum, end_date=None):
    """Names of habits whose best streak is at least `minimum`.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The best-streak form of
    habits_with_streak_at_least.
    """
    minimum = max(0, int(minimum or 0))
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) >= minimum]

def average_current_streak(logs, habits, end_date=None):
    """Mean current streak across all habits (0.0 when none).

    average_streak is the mean BEST streak, so this is genuinely
    new: it uses current_streak from tracker.py.
    """
    habits = list(habits or [])
    if not habits:
        return 0.0
    total = sum(current_streak(logs, habit, end_date=end_date)
                for habit in habits)
    return round(total / len(habits), 1)

def shortest_current_streak(logs, habits, end_date=None):
    """Smallest current streak across all habits (0 when none).

    Mirror of shortest_best_streak, but over current_streak
    from tracker.py.
    """
    return min(
        (current_streak(logs, habit, end_date=end_date)
         for habit in (habits or [])),
        default=0)

def longest_current_streak_name(logs, habits, end_date=None):
    """Name of the habit with the longest current streak.

    "" when there are no habits (or no habit has a live streak).
    First habit wins a tie (creation order), mirroring
    longest_current_streak.
    """
    habits = list(habits or [])
    if not habits:
        return ""
    best_name, best_value = "", 0
    for habit in habits:
        streak = current_streak(logs, habit, end_date=end_date)
        if streak > best_value:
            best_name, best_value = habit["name"], streak
    return best_name

def shortest_best_streak_name(logs, habits, end_date=None):
    """Name of the habit with the shortest best streak ever.

    "" when there are no habits. First habit wins a tie
    (creation order), mirroring shortest_best_streak — a habit
    never done has a best streak of 0 and still counts.
    """
    habits = list(habits or [])
    if not habits:
        return ""
    best_name, best_value = None, None
    for habit in habits:
        streak = best_streak(logs, habit, end_date=end_date)
        if best_value is None or streak < best_value:
            best_name, best_value = habit["name"], streak
    return best_name or ""

def longest_best_streak_name(logs, habits, end_date=None):
    """Name of the habit with the longest best streak ever.

    "" when there are no habits (or no habit ever had a streak).
    First habit wins a tie (creation order), mirroring
    longest_current_streak_name.
    """
    habits = list(habits or [])
    if not habits:
        return ""
    best_name, best_value = "", 0
    for habit in habits:
        streak = best_streak(logs, habit, end_date=end_date)
        if streak > best_value:
            best_name, best_value = habit["name"], streak
    return best_name

def average_best_streak_value(logs, habits, end_date=None):
    """Mean best streak across all habits, as an exact number.

    The unrounded numeric form beside average_best_streak
    (which rounds to 1 decimal); 0.0 when there are no habits.
    """
    values = [best_streak(logs, habit, end_date=end_date)
              for habit in (habits or [])]
    if not values:
        return 0.0
    return sum(values) / len(values)

def current_streaks_sorted(logs, habits, end_date=None):
    """(name, current streak) pairs, longest current streak first.

    Ties break by name, so the order is stable; [] when there are
    no habits. The current-streak form of best_streaks_sorted.
    """
    pairs = [(habit["name"],
              current_streak(logs, habit, end_date=end_date))
             for habit in (habits or [])]
    return sorted(pairs, key=lambda pair: (-pair[1], pair[0]))

def total_best_streak_days(logs, habits, end_date=None):
    """Sum of every habit's best streak (0 when no habits).

    The total form beside average_best_streak_value; 0 when
    there are no habits.
    """
    return sum(best_streak(logs, habit, end_date=end_date)
               for habit in (habits or []))

def habits_with_current_streak_at_least(logs, habits, minimum,
                                        end_date=None):
    """Names of habits whose current streak is at least `minimum`.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The current-streak form of
    habits_with_best_streak_at_least.
    """
    minimum = max(0, int(minimum or 0))
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) >= minimum]

def habits_with_current_streak_zero(logs, habits, end_date=None):
    """Names of habits whose current streak is 0.

    Creation order is kept; [] when every habit has a streak
    (or there are no habits). The zero form beside
    habits_with_no_streak, for the streak itself rather than
    the done history.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) == 0]

def total_current_streak_days(logs, habits, end_date=None):
    """Sum of every habit's current streak (0 when no habits).

    The total form beside total_best_streak_days, for the
    streaks that are alive right now instead of the best ever.
    """
    return sum(current_streak(logs, habit, end_date=end_date)
               for habit in (habits or []))

def count_habits_with_streak(logs, habits, end_date=None):
    """How many habits have a current streak above 0 (0 when none).

    The count form of total_current_streak_days; 0 when no habit
    is on a streak (or there are no habits).
    """
    return sum(1 for habit in (habits or [])
               if current_streak(logs, habit, end_date=end_date) > 0)

def longest_best_streak_days(logs, habits, end_date=None):
    """Longest best streak in days across all habits (0 when no habits).

    The value form beside longest_best_streak_name, mirroring its
    loop and returning the max value instead of the name.
    """
    habits = list(habits or [])
    if not habits:
        return 0
    best_value = 0
    for habit in habits:
        streak = best_streak(logs, habit, end_date=end_date)
        if streak > best_value:
            best_value = streak
    return best_value

def count_habits_with_best_streak(logs, habits, end_date=None):
    """How many habits have a best streak above 0 (0 when none).

    The best-streak form of count_habits_with_streak; 0 when no
    habit ever had a streak (or there are no habits).
    """
    return sum(1 for habit in (habits or [])
               if best_streak(logs, habit, end_date=end_date) > 0)

def habits_with_current_streak_above_7(logs, habits, end_date=None):
    """Names of habits whose current streak is above 7.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-7 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 7]

def count_habits_with_current_streak(logs, habits, end_date=None):
    """How many habits have a current streak above 0 (0 when none).

    The named count form beside count_habits_with_streak, which
    it mirrors; 0 when no habit is on a streak (or there are
    no habits).
    """
    return sum(1 for habit in (habits or [])
               if current_streak(logs, habit, end_date=end_date) > 0)


def longest_current_streak_days(logs, habits, end_date=None):
    """Longest current streak in days across all habits (0 when no habits).

    The value form beside longest_current_streak_name, mirroring
    longest_best_streak_days and returning the max current
    streak instead of the best one.
    """
    habits = list(habits or [])
    if not habits:
        return 0
    best_value = 0
    for habit in habits:
        streak = current_streak(logs, habit, end_date=end_date)
        if streak > best_value:
            best_value = streak
    return best_value


def habits_with_best_streak_above_7(logs, habits, end_date=None):
    """Names of habits whose best streak is above 7.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-7 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 7]


def habits_with_current_streak_above_14(logs, habits, end_date=None):
    """Names of habits whose current streak is above 14.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-14 form of
    habits_with_current_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 14]


def habits_with_best_streak_above_14(logs, habits, end_date=None):
    """Names of habits whose best streak is above 14.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-14 form of
    habits_with_best_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 14]


def habits_with_best_streak_above_30(logs, habits, end_date=None):
    """Names of habits whose best streak is above 30.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-30 form of
    habits_with_best_streak_above_14, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 30]


def habits_with_best_streak_above_60(logs, habits, end_date=None):
    """Names of habits whose best streak is above 60.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-60 form of
    habits_with_best_streak_above_30, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 60]


def habits_with_best_streak_above_90(logs, habits, end_date=None):
    """Names of habits whose best streak is above 90.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-90 form of
    habits_with_best_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 90]


def habits_with_best_streak_above_120(logs, habits, end_date=None):
    """Names of habits whose best streak is above 120.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-120 form of
    habits_with_best_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 120]


def habits_with_current_streak_above_60(logs, habits, end_date=None):
    """Names of habits whose current streak is above 60.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-60 form of
    habits_with_current_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 60]


def habits_with_best_streak_above_21(logs, habits, end_date=None):
    """Names of habits whose best streak is above 21.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-21 form of
    habits_with_best_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 21]


def habits_with_current_streak_above_90(logs, habits, end_date=None):
    """Names of habits whose current streak is above 90.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-90 form of
    habits_with_current_streak_above_7, with a stricter threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 90]


def habits_with_best_streak_above_45(logs, habits, end_date=None):
    """Names of habits whose best streak is above 45.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-45 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 45]


def habits_with_current_streak_above_21(logs, habits, end_date=None):
    """Names of habits whose current streak is above 21.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-21 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 21]


def habits_with_best_streak_above_75(logs, habits, end_date=None):
    """Names of habits whose best streak is above 75.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-75 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 75]


def habits_with_current_streak_above_30(logs, habits, end_date=None):
    """Names of habits whose current streak is above 30.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-30 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 30]


def habits_with_best_streak_above_100(logs, habits, end_date=None):
    """Names of habits whose best streak is above 100.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-100 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 100]


def habits_with_current_streak_above_45(logs, habits, end_date=None):
    """Names of habits whose current streak is above 45.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-45 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 45]


def habits_with_best_streak_above_150(logs, habits, end_date=None):
    """Names of habits whose best streak is above 150.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-150 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 150]


def habits_with_current_streak_above_75(logs, habits, end_date=None):
    """Names of habits whose current streak is above 75.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-75 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 75]


def habits_with_current_streak_above_120(logs, habits, end_date=None):
    """Names of habits whose current streak is above 120.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-120 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 120]


def habits_with_best_streak_above_180(logs, habits, end_date=None):
    """Names of habits whose best streak is above 180.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-180 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if best_streak(logs, habit, end_date=end_date) > 180]


def habits_with_current_streak_above_100(logs, habits, end_date=None):
    """Names of habits whose current streak is above 100.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-100 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 100]


def habits_with_current_streak_above_150(logs, habits, end_date=None):
    """Names of habits whose current streak is above 150.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-150 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 150]


def habits_with_current_streak_above_180(logs, habits, end_date=None):
    """Names of habits whose current streak is above 180.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-180 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or [])
            if current_streak(logs, habit, end_date=end_date) > 180]


def habits_with_best_streak_above_28(logs, habits, end_date=None):
    """Names of habits whose best streak is above 28.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-28 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or []) if best_streak(logs, habit, end_date=end_date) > 28]


def habits_with_current_streak_above_28(logs, habits, end_date=None):
    """Names of habits whose current streak is above 28.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-28 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or []) if current_streak(logs, habit, end_date=end_date) > 28]


def habits_with_best_streak_above_35(logs, habits, end_date=None):
    """Names of habits whose best streak is above 35.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-35 form of
    habits_with_best_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or []) if best_streak(logs, habit, end_date=end_date) > 35]


def habits_with_current_streak_above_35(logs, habits, end_date=None):
    """Names of habits whose current streak is above 35.

    Creation order is kept; [] when no habit reaches the level
    (or there are no habits). The above-35 form of
    habits_with_current_streak_at_least, with a strict threshold.
    """
    return [habit["name"] for habit in (habits or []) if current_streak(logs, habit, end_date=end_date) > 35]
