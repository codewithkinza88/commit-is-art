"""Validation for habit names and minutes (pure logic, no Flet)."""

from app.habits import ICONS

from app.habits import CATEGORIES, ICONS
from app.notes import MAX_NOTE_LEN

MAX_NAME_LEN = 60
MAX_MINUTES = 1440  # a whole day


def validate_habit_name(name):
    """(is_valid, clean_name, error) for a habit name."""
    clean = (name or "").strip()
    if not clean:
        return False, "", "Habit name cannot be empty"
    if len(clean) > MAX_NAME_LEN:
        return False, clean[:MAX_NAME_LEN], "Habit name is too long"
    return True, clean, ""


def validate_icon(icon):
    """The icon itself when it is one of the app icons, else a seedling."""
    return icon if icon in ICONS else "🌱"


def validate_category(category):
    """The category itself when it is one of the app categories,
    else "Daily Life"."""
    return category if category in CATEGORIES else "Daily Life"



def validate_target_minutes(value):
    """A daily target in minutes, cleaned to a whole number 0..1440.

    Blank or non-numeric input becomes 0; negatives become 0 and
    anything over a day is capped at 1440.
    """
    try:
        minutes = int(value or 0)
    except (TypeError, ValueError):
        return 0
    return max(0, min(MAX_MINUTES, minutes))


MAX_WEEKLY_MINUTES = 10080  # a whole week (7 x 1440)


def validate_weekly_target(value):
    """A weekly target in minutes, cleaned to a whole number 0..10080.

    Blank or non-numeric input becomes 0; negatives become 0 and
    anything over a week is capped at 10080.
    """
    try:
        minutes = int(value or 0)
    except (TypeError, ValueError):
        return 0
    return max(0, min(MAX_WEEKLY_MINUTES, minutes))


def validate_note_text(text):
    """A note cleaned for saving: stripped, capped at MAX_NOTE_LEN.

    Blank or non-text input becomes "".
    """
    if not isinstance(text, str):
        return ""
    return text.strip()[:MAX_NOTE_LEN]


def validate_search_query(text):
    """A search query cleaned for use: stripped, "" when blank or None.

    The clean-or-"" shape of validate_note_text, for the notes
    and habits search box.
    """
    if not isinstance(text, str):
        return ""
    return text.strip()


def validate_date_str(text):
    """A date cleaned to ISO YYYY-MM-DD, or "" when it is not a date.

    Whitespace is stripped; impossible dates like 2026-02-30 and
    non-date text are rejected. Handy before a date is saved anywhere.
    """
    from datetime import date as _date

    if not isinstance(text, str):
        return ""
    try:
        return _date.fromisoformat(text.strip()).isoformat()
    except ValueError:
        return ""


def validate_colour(colour):
    """The colour itself when it is one of the app colours,
    else the soft sky blue "#BDE0FE"."""
    from app.habits import COLOURS

    return colour if colour in COLOURS else "#BDE0FE"


def validate_habit_days(days):
    """A habit's weekday list, cleaned to sorted unique ints 0..6.

    Monday=0 .. Sunday=6; invalid entries (out of range, bools,
    floats, non-numeric text) are dropped; a non-list becomes [].
    Keeps the habit's due days safe before they are saved anywhere.
    """
    if not isinstance(days, list):
        return []
    clean = set()
    for day in days:
        if isinstance(day, bool):
            continue
        if isinstance(day, int):
            value = day
        elif isinstance(day, str) and day.strip().isdigit():
            value = int(day.strip())
        else:
            continue
        if 0 <= value <= 6:
            clean.add(value)
    return sorted(clean)


def validate_weekday(value):
    """A weekday number, cleaned to 0 (Mon) .. 6 (Sun).

    Accepts ints and numeric text ("3" -> 3); -1 when the value
    is out of range, a bool, a float, or unparseable — the same
    -1 that weekday_of returns for a bad date.
    """
    if isinstance(value, bool):
        return -1
    if isinstance(value, int):
        weekday = value
    elif isinstance(value, str) and value.strip().lstrip("-").isdigit():
        weekday = int(value.strip())
    else:
        return -1
    return weekday if 0 <= weekday <= 6 else -1


def validate_minutes(value):
    """(is_valid, minutes, error) for a minutes value."""
    try:
        minutes = int(value)
    except (TypeError, ValueError):
        return False, 0, "Minutes must be a number"
    if minutes < 0:
        return False, 0, "Minutes cannot be negative"
    if minutes > MAX_MINUTES:
        return False, MAX_MINUTES, "Minutes cannot be more than a day"
    return True, minutes, ""


MAX_PERCENT = 100
MAX_MONTH = 12
MAX_DAY_OF_MONTH = 31
MAX_HOUR = 23
MAX_MINUTE = 59
MAX_SECOND = 59
MIN_YEAR = 2000
MAX_YEAR = 2100


def validate_percent(value):
    """(is_valid, percent, error) for a percent value 0..100.

    Mirror of validate_minutes, but for percents: non-numeric
    input and negatives are invalid, and anything over 100 is
    capped at 100.
    """
    try:
        percent = int(value)
    except (TypeError, ValueError):
        return False, 0, "Percent must be a number"
    if percent < 0:
        return False, 0, "Percent cannot be negative"
    if percent > MAX_PERCENT:
        return False, MAX_PERCENT, "Percent cannot be more than 100"
    return True, percent, ""


def validate_habit_id(value):
    """(is_valid, clean_id, error) for a habit id.

    Mirror of validate_habit_name without the length cap: a
    non-empty string, stripped; blank or non-text ids are invalid.
    """
    if not isinstance(value, str):
        return False, "", "Habit id must be text"
    clean = value.strip()
    if not clean:
        return False, "", "Habit id cannot be empty"
    return True, clean, ""

def validate_month(value):
    """(is_valid, month, error) for a month value 1..12.

    Mirror of validate_percent: non-numeric input and months
    below 1 are invalid, and anything over 12 is capped at 12.
    """
    try:
        month = int(value)
    except (TypeError, ValueError):
        return False, 0, "Month must be a number"
    if month < 1:
        return False, 0, "Month cannot be less than 1"
    if month > MAX_MONTH:
        return False, MAX_MONTH, "Month cannot be more than 12"
    return True, month, ""

def validate_day_of_month(value):
    """(is_valid, day, error) for a day-of-month value 1..31.

    Mirror of validate_month: non-numeric input and days below 1
    are invalid, and anything over 31 is capped at 31.
    """
    try:
        day = int(value)
    except (TypeError, ValueError):
        return False, 0, "Day must be a number"
    if day < 1:
        return False, 0, "Day cannot be less than 1"
    if day > MAX_DAY_OF_MONTH:
        return False, MAX_DAY_OF_MONTH, "Day cannot be more than 31"
    return True, day, ""

def validate_hour(value):
    """(is_valid, hour, error) for an hour value 0..23.

    Mirror of validate_percent: non-numeric input and hours
    below 0 are invalid, and anything over 23 is capped at 23.
    """
    try:
        hour = int(value)
    except (TypeError, ValueError):
        return False, 0, "Hour must be a number"
    if hour < 0:
        return False, 0, "Hour cannot be less than 0"
    if hour > MAX_HOUR:
        return False, MAX_HOUR, "Hour cannot be more than 23"
    return True, hour, ""

def validate_minute(value):
    """(is_valid, minute, error) for a minute value 0..59.

    Mirror of validate_percent: non-numeric input and minutes
    below 0 are invalid, and anything over 59 is capped at 59.
    """
    try:
        minute = int(value)
    except (TypeError, ValueError):
        return False, 0, "Minute must be a number"
    if minute < 0:
        return False, 0, "Minute cannot be less than 0"
    if minute > MAX_MINUTE:
        return False, MAX_MINUTE, "Minute cannot be more than 59"
    return True, minute, ""

def validate_second(value):
    """(is_valid, second, error) for a second value 0..59.

    Mirror of validate_minute: non-numeric input and seconds
    below 0 are invalid, and anything over 59 is capped at 59.
    """
    try:
        second = int(value)
    except (TypeError, ValueError):
        return False, 0, "Second must be a number"
    if second < 0:
        return False, 0, "Second cannot be less than 0"
    if second > MAX_SECOND:
        return False, MAX_SECOND, "Second cannot be more than 59"
    return True, second, ""

def validate_year(value):
    """(is_valid, year, error) for a year value 2000..2100.

    Mirror of validate_month: non-numeric input and years below
    2000 are invalid, and anything over 2100 is capped at 2100.
    """
    try:
        year = int(value)
    except (TypeError, ValueError):
        return False, 0, "Year must be a number"
    if year < MIN_YEAR:
        return False, 0, "Year cannot be less than 2000"
    if year > MAX_YEAR:
        return False, MAX_YEAR, "Year cannot be more than 2100"
    return True, year, ""

def validate_day(value):
    """(is_valid, day, error) for a day value 1..31.

    Mirror of validate_day_of_month, but strict: a day over 31
    is invalid instead of capped at 31.
    """
    try:
        day = int(value)
    except (TypeError, ValueError):
        return False, 0, "Day must be a number"
    if day < 1:
        return False, 0, "Day cannot be less than 1"
    if day > MAX_DAY_OF_MONTH:
        return False, 0, "Day cannot be more than 31"
    return True, day, ""

def validate_count(value):
    """(is_valid, count, error) for a non-negative whole number.

    Mirror of validate_minutes without the daily cap: any
    non-negative count is valid, and anything below 0 (or
    non-numeric) is invalid.
    """
    try:
        count = int(value)
    except (TypeError, ValueError):
        return False, 0, "Count must be a number"
    if count < 0:
        return False, 0, "Count cannot be less than 0"
    return True, count, ""

def validate_date(value):
    """(is_valid, date_str, error) for a YYYY-MM-DD date value.

    The cleaned ISO date when the value parses as a real date
    (impossible dates like 2026-02-30 are rejected); the tuple
    form beside validate_date_str, mirroring validate_day.
    """
    from datetime import date as _date

    if not isinstance(value, str):
        return False, "", "Date must be text"
    try:
        cleaned = _date.fromisoformat(value.strip()).isoformat()
    except ValueError:
        return False, "", "Date must be YYYY-MM-DD"
    return True, cleaned, ""

def validate_time(value):
    """(is_valid, time_str, error) for an HH:MM time value.

    The cleaned "HH:MM" when the value parses as a real time
    (hours 0..23, minutes 0..59); the tuple form beside
    validate_hour and validate_minute, mirroring validate_day.
    """
    from datetime import time as _time

    if not isinstance(value, str):
        return False, "", "Time must be text"
    parts = value.strip().split(":")
    if len(parts) != 2:
        return False, "", "Time must be HH:MM"
    try:
        hour = int(parts[0])
        minute = int(parts[1])
        cleaned = _time(hour, minute).strftime("%H:%M")
    except ValueError:
        return False, "", "Time must be HH:MM"
    return True, cleaned, ""

def validate_positive_int(value):
    """(is_valid, int_value, error) for a whole number above 0.

    The int when value is a whole number above 0 — an int, a
    whole float like 3.0, or digits as text; error otherwise.
    Mirror of validate_count, but strict: 0 and below are invalid.
    """
    if isinstance(value, bool):
        return False, 0, "Count must be a number"
    if isinstance(value, float):
        if not value.is_integer():
            return False, 0, "Count must be a whole number"
        value = int(value)
    try:
        count = int(value)
    except (TypeError, ValueError):
        return False, 0, "Count must be a number"
    if count <= 0:
        return False, 0, "Count must be more than 0"
    return True, count, ""

def validate_non_empty_string(value):
    """(is_valid, value, error) for a non-empty string.

    The string itself when it is a non-empty string (blank or
    whitespace-only text is invalid, and so is non-text input);
    error otherwise. Mirror of validate_positive_int, for text
    instead of numbers.
    """
    if not isinstance(value, str):
        return False, "", "Text must be a string"
    if not value.strip():
        return False, "", "Text cannot be empty"
    return True, value, ""

def validate_positive_float(value):
    """(is_valid, float_value, error) for a number above 0.

    The float when value is a number above 0 — an int, a float,
    or digits as text; error otherwise. Mirror of
    validate_positive_int, but fractional values are allowed.
    """
    if isinstance(value, bool):
        return False, 0.0, "Count must be a number"
    try:
        number = float(value)
    except (TypeError, ValueError):
        return False, 0.0, "Count must be a number"
    if number <= 0:
        return False, 0.0, "Count must be more than 0"
    return True, number, ""
