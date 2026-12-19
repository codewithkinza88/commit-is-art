"""Short daily notes for a habit (pure logic, no Flet).

Notes are stored as:
    notes = {"2026-11-10": {"<habit_id>": "Read chapter 3"}}
"""

MAX_NOTE_LEN = 200


def add_note(notes, habit_id, date_str, text):
    """Save a note (trimmed, capped at 200 chars). Returns the saved text."""
    text = (text or "").strip()[:MAX_NOTE_LEN]
    notes.setdefault(date_str, {})[habit_id] = text
    return text


def get_note(notes, habit_id, date_str):
    """The note for a habit on a date, or '' when there is none."""
    return notes.get(date_str, {}).get(habit_id, "")


def has_note(notes, habit_id, date_str):
    """True when a non-empty note exists for the habit on that date."""
    return bool(get_note(notes, habit_id, date_str).strip())


def latest_note(notes, habit_id):
    """(date, text) of the habit's most recent non-empty note.

    Returns ("", "") when the habit has no notes.
    """
    latest_date = ""
    latest_text = ""
    for date_str, day_notes in (notes or {}).items():
        if not isinstance(day_notes, dict):
            continue
        text = day_notes.get(habit_id, "")
        if isinstance(text, str) and text.strip() and date_str > latest_date:
            latest_date, latest_text = date_str, text
    return latest_date, latest_text


def notes_for_habit(notes, habit_id):
    """(date, text) pairs for one habit, oldest date first.

    Non-empty notes only; [] when the habit has no notes.
    """
    found = []
    for date_str in sorted((notes or {}).keys()):
        day_notes = notes.get(date_str) or {}
        if not isinstance(day_notes, dict):
            continue
        text = day_notes.get(habit_id, "")
        if isinstance(text, str) and text.strip():
            found.append((date_str, text))
    return found


def longest_note(notes, habit_id):
    """(date, text) of the habit's longest non-empty note.

    The most recent note wins a tie. Returns ("", "") when the habit
    has no notes.
    """
    best_date, best_text = "", ""
    for date_str, text in notes_for_habit(notes, habit_id):
        if len(text) > len(best_text) or (
                len(text) == len(best_text) and date_str > best_date):
            best_date, best_text = date_str, text
    return best_date, best_text


def longest_note_text(notes, habit_id):
    """Text of the habit's longest non-empty note.

    "" when the habit has no notes — the text-only mirror of
    longest_note, for places that only need the words.
    """
    _date, text = longest_note(notes or {}, habit_id)
    return text


def shortest_note_text(notes, habit_id):
    """Text of the habit's shortest non-empty note.

    "" when the habit has no notes — the text-only mirror of
    longest_note_text, for places that only need the words. The
    earliest note wins a tie.
    """
    found = notes_for_habit(notes or {}, habit_id)
    if not found:
        return ""
    return min((text for _date, text in found), key=len)


def notes_in_range(notes, start_date, end_date):
    """(date, habit_id, text) for non-empty notes in a date range, inclusive.

    Ordered by date, then habit id; [] when nothing was written in
    the range.
    """
    found = []
    for date_str in sorted((notes or {}).keys()):
        if date_str < start_date or date_str > end_date:
            continue
        day_notes = notes.get(date_str) or {}
        if not isinstance(day_notes, dict):
            continue
        for habit_id in sorted(day_notes.keys()):
            text = day_notes.get(habit_id) or ""
            if isinstance(text, str) and text.strip():
                found.append((date_str, habit_id, text))
    return found


def notes_for_habit_this_week(notes, habit_id, end_date=None):
    """(date, text) pairs for one habit in the 7 days to end_date.

    Non-empty notes only, oldest date first; [] when the habit
    wrote nothing that week. Mirror of notes_for_habit, but for
    the last 7 days instead of all time.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=6)).isoformat()
    return [(date_str, text)
            for date_str, text in notes_for_habit(notes or {}, habit_id)
            if start <= date_str <= end.isoformat()]


def notes_for_habit_last_7_days(notes, habit_id, end_date=None):
    """(date, text) pairs for one habit in the last 7 days.

    Non-empty notes only, oldest date first; [] when the habit
    wrote nothing in the window. The rolling-window name for
    notes_for_habit_this_week.
    """
    return notes_for_habit_this_week(notes, habit_id, end_date)


def notes_for_habit_last_14_days(notes, habit_id, end_date=None):
    """(date, text) pairs for one habit in the last 14 days.

    Non-empty notes only, oldest date first; [] when the habit
    wrote nothing in the window. The 14-day form of
    notes_for_habit_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=13)).isoformat()
    return [(date_str, text)
            for date_str, text in notes_for_habit(notes or {}, habit_id)
            if start <= date_str <= end.isoformat()]


def notes_for_habit_this_month(notes, habit_id, year, month):
    """(date, text) pairs for one habit in a calendar month.

    Non-empty notes only, oldest date first; [] when the habit
    wrote nothing that month. Mirror of notes_for_habit_this_week,
    but for a whole month instead of 7 days.
    """
    import calendar as _calendar

    days_in_month = _calendar.monthrange(year, month)[1]
    start = f"{year:04d}-{month:02d}-01"
    end = f"{year:04d}-{month:02d}-{days_in_month:02d}"
    return [(date_str, text)
            for date_str, text in notes_for_habit(notes or {}, habit_id)
            if start <= date_str <= end]


def notes_in_month(notes, year, month):
    """(date, habit_id, text) for non-empty notes in a calendar month.

    Ordered by date, then habit id; [] when nothing was written
    that month. Mirror of notes_in_range, but for a whole month.
    """
    import calendar as _calendar

    days_in_month = _calendar.monthrange(year, month)[1]
    start = f"{year:04d}-{month:02d}-01"
    end = f"{year:04d}-{month:02d}-{days_in_month:02d}"
    return notes_in_range(notes or {}, start, end)


def latest_note_text(notes, habit_id):
    """Text of the habit's most recent non-empty note.

    "" when the habit has no notes — the text-only mirror of
    latest_note, for places that only need the words.
    """
    _date, text = latest_note(notes or {}, habit_id)
    return text


def total_notes_count(notes):
    """How many non-empty notes exist across all dates and habits.

    Blank notes (spaces only) do not count; 0 when there are no
    notes at all.
    """
    total = 0
    for day_notes in (notes or {}).values():
        if not isinstance(day_notes, dict):
            continue
        for text in day_notes.values():
            if isinstance(text, str) and text.strip():
                total += 1
    return total


def notes_count_this_week(notes, end_date=None):
    """How many non-empty notes were written in the 7 days to end_date.

    Counts notes_in_range over the 7 days ending on end_date
    (default today); 0 when nothing was written that week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=6)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_7_days(notes, end_date=None):
    """How many non-empty notes were written in the last 7 days.

    The rolling-window name for notes_count_this_week; 0 when
    nothing was written in the window.
    """
    return notes_count_this_week(notes, end_date)


def notes_count_last_14_days(notes, end_date=None):
    """How many non-empty notes were written in the last 14 days.

    Counts notes_in_range over the 14 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 14-day form of notes_count_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=13)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def count_notes(notes, habit_id):
    """How many non-empty notes a habit has across all dates."""
    total = 0
    for day_notes in (notes or {}).values():
        if isinstance(day_notes, dict):
            text = day_notes.get(habit_id, "")
            if isinstance(text, str) and text.strip():
                total += 1
    return total


def notes_for_day(notes, date_str):
    """Non-empty notes for one date, as (habit_id, text) pairs.

    In the order they were stored; [] when the date has no notes.
    """
    day_notes = (notes or {}).get(date_str, {})
    if not isinstance(day_notes, dict):
        return []
    return [(habit_id, text) for habit_id, text in day_notes.items()
            if isinstance(text, str) and text.strip()]


def notes_on_date(notes, date_str):
    """All non-empty notes written on one date, as (habit_id, text) pairs.

    In the order they were stored; [] when the date has no notes.
    The date form of notes_for_day.
    """
    return notes_for_day(notes or {}, date_str)


def count_notes_for_day(notes, date_str):
    """How many non-empty notes were written on one date (0 when none)."""
    return len(notes_for_day(notes, date_str))


def find_notes(notes, query):
    """(date, habit_id, text) for notes whose text contains the query,
    case-insensitive. [] for a blank query. Ordered by date, then
    habit id.
    """
    query = (query or "").strip().lower()
    if not query:
        return []
    found = []
    for date_str in sorted((notes or {}).keys()):
        day_notes = notes.get(date_str) or {}
        if not isinstance(day_notes, dict):
            continue
        for habit_id in sorted(day_notes.keys()):
            text = day_notes.get(habit_id) or ""
            if isinstance(text, str) and text.strip() and query in text.lower():
                found.append((date_str, habit_id, text))
    return found

def notes_for_habit_last_30_days(notes, habit_id, end_date=None):
    """(date, text) pairs for one habit in the last 30 days.

    Non-empty notes only, oldest date first; [] when the habit
    wrote nothing in the window. The 30-day form of
    notes_for_habit_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=29)).isoformat()
    return [(date_str, text)
            for date_str, text in notes_for_habit(notes or {}, habit_id)
            if start <= date_str <= end.isoformat()]

def notes_count_last_30_days(notes, end_date=None):
    """How many non-empty notes were written in the last 30 days.

    Counts notes_in_range over the 30 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 30-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=29)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))

def earliest_note_text(notes, habit_id):
    """Text of the habit's earliest non-empty note.

    "" when the habit has no notes — the text-only mirror of
    latest_note_text, for the first words instead of the last.
    """
    pairs = notes_for_habit(notes or {}, habit_id)
    return pairs[0][1] if pairs else ""

def earliest_note(notes, habit_id):
    """(date, text) of the habit's earliest non-empty note.

    Returns ("", "") when the habit has no notes — the earliest
    form of latest_note.
    """
    pairs = notes_for_habit(notes or {}, habit_id)
    return pairs[0] if pairs else ("", "")

def latest_note_date(notes, habit_id):
    """Date of the habit's most recent non-empty note.

    The date part of latest_note; "" when the habit has no notes.
    """
    return latest_note(notes, habit_id)[0]

def notes_this_week(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the calendar week.

    Notes dated Mon..end_date, ordered by date then habit id;
    [] when nothing was written that week. The calendar-week
    form of notes_in_range.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = (end - _timedelta(days=end.weekday())).isoformat()
    return notes_in_range(notes or {}, monday, end.isoformat())

def notes_this_week_count(notes, end_date=None):
    """How many non-empty notes were written in the calendar week.

    The count form of notes_this_week; 0 when nothing was
    written that week.
    """
    return len(notes_this_week(notes, end_date))

def longest_note_for_habit(notes, habit_id):
    """Text of the habit's longest non-empty note.

    "" when the habit has no notes — the text-only form of
    longest_note, mirroring longest_note_text.
    """
    _date, text = longest_note(notes or {}, habit_id)
    return text

def notes_for_habit_today(notes, habit_id, date_str):
    """(date, text) pairs for one habit on one date.

    Non-empty notes only; [] when the habit wrote nothing that
    day. The one-day form of notes_for_habit.
    """
    return [(day, text)
            for day, text in notes_for_habit(notes or {}, habit_id)
            if day == date_str]

def notes_this_month(notes, year, month):
    """(date, habit_id, text) for non-empty notes in a calendar month.

    The list form beside notes_in_month, ordered by date then
    habit id; [] when nothing was written that month.
    """
    return notes_in_month(notes or {}, year, month)

def notes_this_month_count(notes, year, month):
    """How many non-empty notes were written in a calendar month.

    The count form of notes_this_month; 0 when nothing was
    written that month.
    """
    return len(notes_this_month(notes, year, month))

def shortest_note_for_habit(notes, habit_id):
    """Text of the habit's shortest non-empty note.

    "" when the habit has no notes — the text-only mirror of
    longest_note_for_habit, for the shortest words instead of
    the longest.
    """
    return shortest_note_text(notes or {}, habit_id)

def first_note_for_habit(notes, habit_id):
    """Text of the habit's earliest non-empty note.

    "" when the habit has no notes — the text-only mirror of
    longest_note_for_habit, for the first words instead of the
    longest.
    """
    return earliest_note_text(notes or {}, habit_id)

def notes_last_7_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 7 days.

    Notes dated in the 7 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The rolling-window form of notes_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=6)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())

def notes_last_7_days_count(notes, end_date=None):
    """How many non-empty notes were written in the last 7 days.

    The count form of notes_last_7_days; 0 when nothing was
    written in the window.
    """
    return len(notes_last_7_days(notes, end_date))

def last_note_for_habit(notes, habit_id):
    """Text of the habit's latest non-empty note.

    "" when the habit has no notes — the text-only mirror of
    first_note_for_habit, for the last words instead of the
    first.
    """
    return latest_note_text(notes or {}, habit_id)

def notes_last_30_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 30 days.

    Notes dated in the 30 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 30-day form of notes_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=29)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())

def notes_last_30_days_count(notes, end_date=None):
    """How many non-empty notes were written in the last 30 days.

    The count form of notes_last_30_days; 0 when nothing was
    written in the window.
    """
    return len(notes_last_30_days(notes, end_date))

def last_note_date_for_habit(notes, habit_id):
    """Date of the habit's most recent non-empty note.

    "" when the habit has no notes — the date-only mirror of
    last_note_for_habit, for when the day matters, not the text.
    """
    return latest_note_date(notes or {}, habit_id)

def notes_last_60_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 60 days.

    Notes dated in the 60 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 60-day form of notes_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=59)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())

def notes_last_60_days_count(notes, end_date=None):
    """How many non-empty notes were written in the last 60 days.

    The count form of notes_last_60_days; 0 when nothing was
    written in the window.
    """
    return len(notes_last_60_days(notes, end_date))

def notes_this_year_count(notes, year):
    """How many non-empty notes were written in a calendar year.

    The year form of notes_this_month_count — notes dated in
    the year; 0 when nothing was written that year.
    """
    return len(notes_in_range(notes or {}, f"{year:04d}-01-01",
                              f"{year:04d}-12-31"))


def notes_last_90_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 90 days.

    Notes dated in the 90 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 90-day form of notes_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=89)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())


def notes_last_90_days_count(notes, end_date=None):
    """How many non-empty notes were written in the last 90 days.

    The count form of notes_last_90_days; 0 when nothing was
    written in the window.
    """
    return len(notes_last_90_days(notes, end_date))


def notes_last_120_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 120 days.

    Notes dated in the 120 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 120-day form of notes_last_90_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=119)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())


def notes_last_180_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 180 days.

    Notes dated in the 180 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 180-day form of notes_last_120_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=179)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())


def notes_last_180_days_count(notes, end_date=None):
    """How many non-empty notes were written in the last 180 days.

    The count form of notes_last_180_days; 0 when nothing was
    written in the window.
    """
    return len(notes_last_180_days(notes, end_date))


def notes_last_365_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 365 days.

    Notes dated in the 365 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 365-day form of notes_last_180_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=364)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())


def notes_last_14_days(notes, end_date=None):
    """(date, habit_id, text) for non-empty notes in the last 14 days.

    Notes dated in the 14 days ending on end_date, ordered by
    date then habit id; [] when nothing was written in the
    window. The 14-day form of notes_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=13)).isoformat()
    return notes_in_range(notes or {}, start, end.isoformat())


def notes_count_last_120_days(notes, end_date=None):
    """How many non-empty notes were written in the last 120 days.

    Counts notes_in_range over the 120 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 120-day form of notes_count_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=119)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_180_days(notes, end_date=None):
    """How many non-empty notes were written in the last 180 days.

    Counts notes_in_range over the 180 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 180-day form of notes_count_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=179)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_60_days(notes, end_date=None):
    """How many non-empty notes were written in the last 60 days.

    Counts notes_in_range over the 60 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 60-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=59)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_90_days(notes, end_date=None):
    """How many non-empty notes were written in the last 90 days.

    Counts notes_in_range over the 90 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 90-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=89)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_150_days(notes, end_date=None):
    """How many non-empty notes were written in the last 150 days.

    Counts notes_in_range over the 150 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 150-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=149)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_240_days(notes, end_date=None):
    """How many non-empty notes were written in the last 240 days.

    Counts notes_in_range over the 240 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 240-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=239)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_300_days(notes, end_date=None):
    """How many non-empty notes were written in the last 300 days.

    Counts notes_in_range over the 300 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 300-day form of notes_count_last_240_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=299)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_365_days(notes, end_date=None):
    """How many non-empty notes were written in the last 365 days.

    Counts notes_in_range over the 365 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 365-day form of notes_count_last_240_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=364)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_21_days(notes, end_date=None):
    """How many non-empty notes were written in the last 21 days.

    Counts notes_in_range over the 21 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 21-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=20)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_45_days(notes, end_date=None):
    """How many non-empty notes were written in the last 45 days.

    Counts notes_in_range over the 45 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 45-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=44)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_75_days(notes, end_date=None):
    """How many non-empty notes were written in the last 75 days.

    Counts notes_in_range over the 75 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 75-day form of notes_count_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=74)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_28_days(notes, end_date=None):
    """How many non-empty notes were written in the last 28 days.

    Counts notes_in_range over the 28 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 28-day form of notes_count_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=27)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_100_days(notes, end_date=None):
    """How many non-empty notes were written in the last 100 days.

    Counts notes_in_range over the 100 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 100-day form of notes_count_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=99)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_35_days(notes, end_date=None):
    """How many non-empty notes were written in the last 35 days.

    Counts notes_in_range over the 35 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 35-day form of notes_count_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=34)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))


def notes_count_last_200_days(notes, end_date=None):
    """How many non-empty notes were written in the last 200 days.

    Counts notes_in_range over the 200 days ending on end_date
    (default today); 0 when nothing was written in the window.
    The 200-day form of notes_count_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=199)).isoformat()
    return len(notes_in_range(notes or {}, start, end.isoformat()))
