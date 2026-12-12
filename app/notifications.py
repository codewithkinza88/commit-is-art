"""In-app notifications for Habit Garden (pure logic, no Flet).

These are notifications *inside* the app itself: every time the app
draws, it rebuilds them from the current habits, logs and notes, so
they are always fresh — no server, no Play Store, no system push.

A notification is a plain dict:
    {"kind", "icon", "title", "text"} and "habit_id" when it names one
    habit. Kinds: "streak", "due", "goal", "evening", "morning",
    "badge", "backup". Most urgent first, capped at 10.
"""

from datetime import date, datetime, timedelta

from app.achievements import badges_for
from app.backup import should_auto_backup
from app.goals import weekly_goal_progress, weekly_goal_warning
from app.habits import active_habits
from app.schedule import is_due_today
from app.tracker import current_streak, done_count_today, is_done

MAX_NOTIFICATIONS = 10
STREAK_AT_RISK_MIN = 3


def notification_key(notification):
    """Stable session key for a notification (kind + habit or title)."""
    habit_id = notification.get("habit_id") or ""
    return f"{notification.get('kind', '')}:{habit_id or notification.get('title', '')}"


def unread_count(notifications):
    """How many notifications are unread (just the count, for now)."""
    return len(notifications or [])


def should_refresh(last_date_str, current_date_str):
    """True when the day rolled over since the last refresh."""
    return (last_date_str or "") != (current_date_str or "")


def _note(kind, icon, title, text, habit_id=None):
    note = {"kind": kind, "icon": icon, "title": title, "text": text}
    if habit_id:
        note["habit_id"] = habit_id
    return note


def build_notifications(habits, logs, notes, date_str, hour=None,
                        last_backup_date=None):
    """Notifications for one day, most urgent first, capped at 10.

    hour is the hour of day (0-23); when None it is read from the
    clock, so tests pass it in instead of depending on the real time.
    `notes` is accepted for future note-based reminders; the rules
    below only need habits and logs. `last_backup_date` (None, a date
    or an ISO string) adds a gentle backup nudge when the last backup
    was 7+ days ago.
    """
    if hour is None:
        hour = datetime.now().hour
    day = date.fromisoformat(date_str)
    weekday = day.weekday()
    habits = active_habits(habits)
    logs = logs or {}

    streak_notes = []
    due_notes = []
    for habit in habits:
        if is_done(logs, habit, date_str):
            continue
        if not is_due_today(habit, weekday):
            continue
        # The streak that is at risk is the one up to yesterday —
        # today is not done yet, so a streak ending today is 0.
        streak = current_streak(logs, habit,
                                end_date=day - timedelta(days=1))
        if streak >= STREAK_AT_RISK_MIN:
            streak_notes.append(_note(
                "streak", "🔥",
                f"{habit['name']} is on a {streak}-day streak",
                "Don't break it — tick it off today!",
                habit_id=habit["id"]))
        due_notes.append(_note(
            "due", "💧", f"Water {habit['name']}",
            "This habit is waiting for its water today 💧",
            habit_id=habit["id"]))

    goal_notes = []
    for habit in habits:
        target = int(habit.get("target_minutes") or 0)
        if not target:
            continue
        progress = weekly_goal_progress(logs, habit, target * 7,
                                        end_date=day)
        warning = weekly_goal_warning(progress)
        if warning:
            goal_notes.append(_note(
                "goal", "🎯", f"{habit['name']} weekly goal",
                warning, habit_id=habit["id"]))

    time_notes = []
    if habits:
        if hour >= 18:
            time_notes.append(_note(
                "evening", "🌙", "Tonight review ready",
                "See how much you achieved today 🌙"))
        elif hour < 12 and done_count_today(logs, habits, date_str) == 0:
            time_notes.append(_note(
                "morning", "🌞", "Good morning!",
                f"{len(habits)} habits waiting for water 🌞"))

    badge_notes = []
    if habits:
        yesterday = (day - timedelta(days=1)).isoformat()
        today_keys = {b["key"]
                      for b in badges_for(logs, habits, date_str)}
        yesterday_keys = {b["key"]
                          for b in badges_for(logs, habits, yesterday)}
        for badge in badges_for(logs, habits, date_str):
            if badge["key"] in today_keys - yesterday_keys:
                badge_notes.append(_note(
                    "badge", "🏅", f"New badge: {badge['label']}",
                    f"You earned the {badge['label']} badge!"))

    backup_notes = []
    if habits and should_auto_backup(last_backup_date, day):
        backup_notes.append(_note(
            "backup", "💾", "Backup your garden",
            "It's been a while since your last backup — save one "
            "from the Garden so your habits are safe 💾"))

    ordered = (streak_notes + due_notes + goal_notes + time_notes
               + badge_notes + backup_notes)
    return ordered[:MAX_NOTIFICATIONS]

def count_unread_for_habit(notifications, habit_id):
    """Unread notifications naming one habit (0 when none).

    The list holds unread notifications only (see unread_count),
    so this counts the ones carrying this habit's id.
    """
    return sum(1 for n in (notifications or [])
               if n.get("habit_id") == habit_id)

def count_unread_by_kind(notifications, kind):
    """Unread notifications of one kind (0 when none).

    Notifications carry "kind" and the list holds unread only
    (see unread_count), so this counts the ones of this kind.
    """
    return sum(1 for n in (notifications or [])
               if n.get("kind") == kind)

def count_unread_this_week(notifications, end_date=None):
    """Unread notifications dated in the week Mon..end_date.

    Notifications carry no date when they were built for today,
    so an undated one counts as this week's (it is today's).
    Dated ones count only inside the week. 0 when there are
    none. The week form of count_unread_by_kind.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = (end - _timedelta(days=end.weekday())).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif monday <= day <= end_str:
            count += 1
    return count

def count_unread_last_7_days(notifications, end_date=None):
    """Unread notifications dated in the last 7 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 7 days ending on end_date.
    0 when there are none. The rolling form of
    count_unread_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=6)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_30_days(notifications, end_date=None):
    """Unread notifications dated in the last 30 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 30 days ending on end_date.
    0 when there are none. The 30-day form of
    count_unread_last_7_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=29)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_this_week(notifications, end_date=None):
    """Read notifications dated in the week Mon..end_date.

    Only notifications carrying a truthy "read" flag count (the
    unread list holds no read flag, see unread_count); undated
    read ones count as this week's (they are today's). Dated
    ones count only inside the week. 0 when there are none. The
    read form of count_unread_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    monday = (end - _timedelta(days=end.weekday())).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif monday <= day <= end_str:
            count += 1
    return count


def count_unread_this_month(notifications, year, month):
    """Unread notifications dated in a calendar month.

    Notifications carry no date when they were built for today,
    so an undated one counts only when today falls in the month
    (it is today's). Dated ones count only inside the month.
    0 when there are none. The month form of
    count_unread_this_week.
    """
    from datetime import date as _date

    prefix = f"{year:04d}-{month:02d}-"
    today = _date.today()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            if today.year == year and today.month == month:
                count += 1
        elif day.startswith(prefix):
            count += 1
    return count


def count_read_last_30_days(notifications, end_date=None):
    """Read notifications dated in the last 30 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 30 days ending on end_date.
    0 when there are none. The 30-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=29)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_this_month(notifications, year, month):
    """Read notifications dated in a calendar month.

    Only notifications carrying a truthy "read" flag count; an
    undated read one counts only when today falls in the month
    (it is today's). Dated ones count only inside the month.
    0 when there are none. The read month form of
    count_unread_this_month.
    """
    from datetime import date as _date

    prefix = f"{year:04d}-{month:02d}-"
    today = _date.today()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            if today.year == year and today.month == month:
                count += 1
        elif day.startswith(prefix):
            count += 1
    return count


def count_unread_last_14_days(notifications, end_date=None):
    """Unread notifications dated in the last 14 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 14 days ending on end_date.
    0 when there are none. The 14-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=13)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_60_days(notifications, end_date=None):
    """Read notifications dated in the last 60 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 60 days ending on end_date.
    0 when there are none. The 60-day read form of
    count_read_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=59)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_90_days(notifications, end_date=None):
    """Read notifications dated in the last 90 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 90 days ending on end_date.
    0 when there are none. The 90-day read form of
    count_read_last_60_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=89)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_180_days(notifications, end_date=None):
    """Read notifications dated in the last 180 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 180 days ending on end_date.
    0 when there are none. The 180-day read form of
    count_read_last_90_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=179)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_365_days(notifications, end_date=None):
    """Read notifications dated in the last 365 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 365 days ending on end_date.
    0 when there are none. The 365-day read form of
    count_read_last_180_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=364)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_180_days(notifications, end_date=None):
    """Unread notifications dated in the last 180 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 180 days ending on end_date.
    0 when there are none. The 180-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=179)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_this_year(notifications, year):
    """Unread notifications dated in a calendar year.

    Notifications carry no date when they were built for today,
    so an undated one counts only when today falls in the year
    (it is today's). Dated ones count only inside the year.
    0 when there are none. The year form of
    count_unread_this_month.
    """
    from datetime import date as _date

    prefix = f"{year:04d}-"
    today = _date.today()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            if today.year == year:
                count += 1
        elif day.startswith(prefix):
            count += 1
    return count


def count_read_today(notifications, end_date=None):
    """Read notifications dated today (end_date), 0 when none.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only when dated on end_date itself. The
    today form of count_read_last_30_days.
    """
    from datetime import date as _date

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif day == end_str:
            count += 1
    return count


def count_read_yesterday(notifications, end_date=None):
    """Read notifications dated yesterday (the day before end_date).

    Only notifications carrying a truthy "read" flag count, and
    only when dated on the day before end_date; undated ones are
    today's, so they do not count. 0 when there are none. The
    yesterday form of count_read_today.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    yesterday = (end - _timedelta(days=1)).isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        if (note or {}).get("date") == yesterday:
            count += 1
    return count


def count_unread_yesterday(notifications, end_date=None):
    """Unread notifications dated yesterday (the day before end_date).

    Notifications carry no date when they were built for today,
    so an undated one is today's and does not count here. Dated
    ones count only when dated on the day before end_date. 0 when
    there are none. The yesterday form of count_unread_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    yesterday = (end - _timedelta(days=1)).isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if day and day == yesterday:
            count += 1
    return count


def count_unread_last_120_days(notifications, end_date=None):
    """Unread notifications dated in the last 120 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 120 days ending on end_date.
    0 when there are none. The 120-day form of
    count_unread_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=119)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_21_days(notifications, end_date=None):
    """Read notifications dated in the last 21 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 21 days ending on end_date.
    0 when there are none. The 21-day read form of
    count_read_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=20)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_45_days(notifications, end_date=None):
    """Read notifications dated in the last 45 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 45 days ending on end_date.
    0 when there are none. The 45-day read form of
    count_read_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=44)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_21_days(notifications, end_date=None):
    """Unread notifications dated in the last 21 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 21 days ending on end_date.
    0 when there are none. The 21-day form of
    count_unread_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=20)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_45_days(notifications, end_date=None):
    """Unread notifications dated in the last 45 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 45 days ending on end_date.
    0 when there are none. The 45-day form of
    count_unread_last_14_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=44)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_75_days(notifications, end_date=None):
    """Read notifications dated in the last 75 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 75 days ending on end_date.
    0 when there are none. The 75-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=74)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_120_days(notifications, end_date=None):
    """Read notifications dated in the last 120 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 120 days ending on end_date.
    0 when there are none. The 120-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=119)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_60_days(notifications, end_date=None):
    """Unread notifications dated in the last 60 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 60 days ending on end_date.
    0 when there are none. The 60-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=59)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_90_days(notifications, end_date=None):
    """Unread notifications dated in the last 90 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 90 days ending on end_date.
    0 when there are none. The 90-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=89)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_365_days(notifications, end_date=None):
    """Unread notifications dated in the last 365 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 365 days ending on end_date.
    0 when there are none. The 365-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=364)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_240_days(notifications, end_date=None):
    """Read notifications dated in the last 240 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 240 days ending on end_date.
    0 when there are none. The 240-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=239)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_7_days(notifications, end_date=None):
    """Read notifications dated in the last 7 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 7 days ending on end_date.
    0 when there are none. The 7-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=6)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_14_days(notifications, end_date=None):
    """Read notifications dated in the last 14 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 14 days ending on end_date.
    0 when there are none. The 14-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=13)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_75_days(notifications, end_date=None):
    """Unread notifications dated in the last 75 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 75 days ending on end_date.
    0 when there are none. The 75-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=74)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_240_days(notifications, end_date=None):
    """Unread notifications dated in the last 240 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 240 days ending on end_date.
    0 when there are none. The 240-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=239)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_150_days(notifications, end_date=None):
    """Read notifications dated in the last 150 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 150 days ending on end_date.
    0 when there are none. The 150-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=149)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_read_last_300_days(notifications, end_date=None):
    """Read notifications dated in the last 300 days.

    Only notifications carrying a truthy "read" flag count;
    undated read ones count as in the window (they are today's).
    Dated ones count only inside the 300 days ending on end_date.
    0 when there are none. The 300-day read form of
    count_read_this_week.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=299)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        if not (note or {}).get("read"):
            continue
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_150_days(notifications, end_date=None):
    """Unread notifications dated in the last 150 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 150 days ending on end_date.
    0 when there are none. The 150-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=149)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count


def count_unread_last_300_days(notifications, end_date=None):
    """Unread notifications dated in the last 300 days.

    Notifications carry no date when they were built for today,
    so an undated one counts as in the window (it is today's).
    Dated ones count only inside the 300 days ending on end_date.
    0 when there are none. The 300-day form of
    count_unread_last_30_days.
    """
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    if isinstance(end_date, str):
        end = _date.fromisoformat(end_date)
    else:
        end = end_date or _date.today()
    start = (end - _timedelta(days=299)).isoformat()
    end_str = end.isoformat()
    count = 0
    for note in (notifications or []):
        day = (note or {}).get("date")
        if not day:
            count += 1
        elif start <= day <= end_str:
            count += 1
    return count
