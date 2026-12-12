"""Plain-script tests for in-app notifications (app/notifications.py).

Kinza asked (17 Nov 2026, WhatsApp) for notifications inside the
app itself, and for the app to update itself automatically — no Play
Store, no system push. The notifications are rebuilt from the live
state every time the app draws, so these tests check the rules that
build them, with the hour passed in (never the real clock).

Run:  python3 tests/test_notifications.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.achievements import badges_for  # noqa: E402
from app.habits import new_habit  # noqa: E402
from app.notifications import (  # noqa: E402
    build_notifications, notification_key, should_refresh, unread_count,
    count_unread_for_habit, count_unread_by_kind,
    count_unread_this_week,
    count_unread_last_7_days,
    count_unread_last_30_days,
    count_read_this_week,
    count_unread_this_month,
    count_read_last_30_days,
    count_read_this_month,
    count_unread_last_14_days,
    count_read_last_60_days,
    count_read_last_90_days,
    count_read_last_180_days,
    count_read_last_365_days,
    count_unread_last_180_days,
    count_unread_this_year,
    count_read_today,
    count_read_yesterday,
    count_unread_yesterday,
    count_unread_last_120_days,
    count_read_last_21_days,
    count_read_last_45_days,
    count_unread_last_21_days,
    count_unread_last_45_days,
    count_read_last_75_days,
    count_read_last_120_days,
    count_unread_last_60_days,
    count_unread_last_90_days,
    count_unread_last_365_days,
    count_read_last_240_days,
    count_read_last_7_days,
    count_read_last_14_days,
    count_unread_last_75_days,
    count_unread_last_240_days,
    count_read_last_150_days,
    count_read_last_300_days,
    count_unread_last_150_days,
    count_unread_last_300_days)
from app.tracker import log_minutes, set_done  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def _habits():
    return [new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF",
                      "2026-11-17"),
            new_habit("Read a book", "Books", 30, "📖", "#F9A8D4",
                      "2026-11-17")]


def _plain_habits():
    # No daily targets, so no weekly-goal warnings muddy the counts.
    return [new_habit("Drink water", "Health", 0, "💧", "#BDE0FE",
                      "2026-11-17"),
            new_habit("Walk outside", "Health", 0, "🏃", "#B5EAD7",
                      "2026-11-17")]


def _kinds(notes):
    return [n["kind"] for n in notes]


def _of_kind(notes, kind):
    return [n for n in notes if n["kind"] == kind]


def test_notifications():
    check("no habits means no notifications",
          build_notifications([], {}, {}, "2026-11-17", hour=14) == [])
    check("unread count is just the count",
          unread_count(build_notifications(_plain_habits(), {}, {},
                                           "2026-11-17", hour=14,
                                           last_backup_date="2026-11-17")) == 2)
    check("unread count of nothing is 0", unread_count([]) == 0)

    habits = _plain_habits()
    notes = build_notifications(habits, {}, {}, "2026-11-17", hour=14)
    check("each undone habit gets a water reminder",
          len(_of_kind(notes, "due")) == 2)
    check("a due reminder names its habit",
          notes[0]["title"] == "Water Drink water"
          and notes[0]["habit_id"] == habits[0]["id"])
    check("a done habit gets no reminder",
          len(_of_kind(build_notifications(
              habits, {"2026-11-17": {
                  habits[0]["id"]: {"done": True, "minutes": 0}}},
              {}, "2026-11-17", hour=14), "due")) == 1)

    habits = _plain_habits()
    habits[0]["days"] = [0]  # Mondays only; 2026-11-17 is a Tuesday
    due = _of_kind(build_notifications(habits, {}, {}, "2026-11-17",
                                       hour=14), "due")
    check("a habit not due today gets no reminder",
          len(due) == 1 and due[0]["habit_id"] == habits[1]["id"])

    habits = _plain_habits()
    logs = {}
    for day in ("2026-11-14", "2026-11-15", "2026-11-16"):
        set_done(logs, habits[0]["id"], day, True)
    notes = build_notifications(habits, logs, {}, "2026-11-17", hour=14)
    check("a 3-day streak at risk comes first",
          _kinds(notes)[0] == "streak")
    check("the streak reminder names the streak",
          "3-day streak" in notes[0]["title"]
          and notes[0]["habit_id"] == habits[0]["id"])

    logs = {}
    for day in ("2026-11-15", "2026-11-16"):
        set_done(logs, habits[0]["id"], day, True)
    check("a 2-day streak is not at risk yet",
          "streak" not in _kinds(build_notifications(
              habits, logs, {}, "2026-11-17", hour=14)))

    check("evening prompt appears after 6 PM",
          "evening" in _kinds(build_notifications(
              _habits(), {}, {}, "2026-11-17", hour=19)))
    check("no evening prompt before 6 PM",
          "evening" not in _kinds(build_notifications(
              _habits(), {}, {}, "2026-11-17", hour=17)))
    check("morning prompt appears before noon with nothing done",
          "morning" in _kinds(build_notifications(
              _habits(), {}, {}, "2026-11-17", hour=9)))
    check("morning prompt counts the waiting habits",
          "2 habits waiting" in
          [n for n in build_notifications(
              _habits(), {}, {}, "2026-11-17", hour=9)
           if n["kind"] == "morning"][0]["text"])
    habits = _habits()
    logs = {"2026-11-17": {habits[0]["id"]: {"done": True, "minutes": 0}}}
    check("no morning prompt once something is done",
          "morning" not in _kinds(build_notifications(
              habits, logs, {}, "2026-11-17", hour=9)))
    check("no morning prompt after noon",
          "morning" not in _kinds(build_notifications(
              _habits(), {}, {}, "2026-11-17", hour=13)))

    habits = _habits()
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-16", 60)
    notes = build_notifications(habits, logs, {}, "2026-11-17", hour=14)
    check("a weekly goal behind schedule warns you",
          "goal" in _kinds(notes))
    check("the goal warning names the minutes left",
          any("min left" in n["text"] for n in notes
              if n["kind"] == "goal"))
    logs = {}
    for day in ("2026-11-11", "2026-11-12", "2026-11-13",
                "2026-11-14", "2026-11-15", "2026-11-16",
                "2026-11-17"):
        log_minutes(logs, habits[0]["id"], day, 60)
    check("a met weekly goal warns nobody",
          "goal" not in _kinds(build_notifications(
              [habits[0]], logs, {}, "2026-11-17", hour=14)))
    check("a habit with no target has no weekly goal",
          "goal" not in _kinds(build_notifications(
              [new_habit("Drink water", "Health", 0, "💧", "#BDE0FE",
                         "2026-11-17")], {}, {}, "2026-11-17", hour=14)))

    habits = _habits()
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-17", True)
    check("a badge is not earned before its first tick",
          "first_step" not in {b["key"] for b in badges_for(
              logs, habits, "2026-11-16")})
    notes = build_notifications(habits, logs, {}, "2026-11-17", hour=14)
    check("a badge earned today is announced",
          any(n["kind"] == "badge"
              and n["title"] == "New badge: First Step"
              for n in notes))
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-16", True)
    check("a badge earned yesterday is not new today",
          "badge" not in _kinds(build_notifications(
              habits, logs, {}, "2026-11-17", hour=14)))
    habits = _habits()
    logs = {"2026-11-17": {habits[0]["id"]: {"done": True, "minutes": 0}}}
    kinds = _kinds(build_notifications(habits, logs, {},
                                       "2026-11-17", hour=14))
    check("due reminders come before badges",
          kinds.index("due") < kinds.index("badge"))

    many = [new_habit(f"Habit {i}", "Study", 0, "🌱", "#BDE0FE",
                      "2026-11-17") for i in range(12)]
    check("the list caps at 10 notifications",
          len(build_notifications(many, {}, {}, "2026-11-17",
                                  hour=14)) == 10)

    note = build_notifications(_plain_habits(), {}, {}, "2026-11-17",
                               hour=14)[0]
    check("a notification key is stable",
          notification_key(note) == notification_key(note))
    plain = build_notifications(_plain_habits(), {}, {}, "2026-11-17",
                                hour=14)
    check("different habits get different keys",
          notification_key(plain[0]) != notification_key(plain[1]))

    backup_habits = _plain_habits()
    check("no backup ever nudges",
          any(n["kind"] == "backup" for n in build_notifications(
              backup_habits, {}, {}, "2026-11-17", hour=14)))
    check("recent backup does not nudge",
          not any(n["kind"] == "backup" for n in build_notifications(
              backup_habits, {}, {}, "2026-11-17", hour=14,
              last_backup_date="2026-11-16")))
    check("old backup nudges",
          any(n["kind"] == "backup" for n in build_notifications(
              backup_habits, {}, {}, "2026-11-17", hour=14,
              last_backup_date="2026-11-01")))

    check("same day needs no refresh",
          should_refresh("2026-11-17", "2026-11-17") is False)
    check("a new day needs a refresh",
          should_refresh("2026-11-17", "2026-11-18") is True)
    check("no last date needs a refresh",
          should_refresh("", "2026-11-18") is True)
    check("an empty current date needs no refresh",
          should_refresh("", "") is False)


def test_count_unread_for_habit():
    items = [
        {"kind": "due", "icon": "🌱", "title": "t", "text": "x",
         "habit_id": "h1"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "y",
         "habit_id": "h1"},
        {"kind": "due", "icon": "🌱", "title": "t", "text": "z",
         "habit_id": "h2"},
        {"kind": "badge", "icon": "🏅", "title": "t", "text": "w"},
    ]
    check("counts the unread notes naming one habit",
          count_unread_for_habit(items, "h1") == 2)
    check("another habit counts separately",
          count_unread_for_habit(items, "h2") == 1)
    check("an unknown habit has no unread notes",
          count_unread_for_habit(items, "h9") == 0)


def test_count_unread_by_kind():
    items = [
        {"kind": "due", "icon": "🌱", "title": "t", "text": "x",
         "habit_id": "h1"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "y",
         "habit_id": "h1"},
        {"kind": "due", "icon": "🌱", "title": "t", "text": "z",
         "habit_id": "h2"},
        {"kind": "badge", "icon": "🏅", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of one kind",
          count_unread_by_kind(items, "due") == 2)
    check("another kind counts separately",
          count_unread_by_kind(items, "badge") == 1)
    check("an unknown kind has no unread notes",
          count_unread_by_kind(items, "goal") == 0)


def test_count_unread_this_week():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-11-22"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of this week, undated included",
          count_unread_this_week(items, "2026-11-28") == 3)
    check("an earlier week end counts fewer notes",
          count_unread_this_week(items, "2026-11-25") == 2)
    check("no notifications count 0",
          count_unread_this_week([], "2026-11-28") == 0)


def test_count_unread_last_7_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-11-17"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 7 days, undated included",
          count_unread_last_7_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_unread_last_7_days(items, "2026-11-25") == 2)
    check("no notifications count 0",
          count_unread_last_7_days([], "2026-11-28") == 0)


def test_count_unread_last_30_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-30"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 30 days, undated included",
          count_unread_last_30_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_30_days(items, "2026-11-25") == 3)
    check("no notes means 0",
          count_unread_last_30_days([], "2026-11-28") == 0)


def test_count_read_this_week():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "z",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "w",
         "date": "2026-11-22", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "v",
         "read": True},
    ]
    check("counts the read notes of this week, undated included",
          count_read_this_week(items, "2026-11-28") == 3)
    check("an earlier week end counts fewer read notes",
          count_read_this_week(items, "2026-11-25") == 2)
    check("no notes means 0",
          count_read_this_week([], "2026-11-28") == 0)


def test_count_unread_this_month():
    from datetime import date as _date

    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-31"},
    ]
    check("counts the unread notes of November",
          count_unread_this_month(items, 2026, 11) == 2)
    check("October holds only its own note",
          count_unread_this_month(items, 2026, 10) == 1)
    check("no notes means 0",
          count_unread_this_month([], 2026, 11) == 0)
    today = _date.today()
    check("an undated note counts only in the current month",
          count_unread_this_month(
              [{"kind": "goal", "icon": "🎯", "title": "t", "text": "w"}],
              today.year, today.month) == 1)


def test_count_read_last_30_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-30", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-11-28"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
    ]
    check("counts the read notes of the last 30 days, undated included",
          count_read_last_30_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer read notes",
          count_read_last_30_days(items, "2026-11-25") == 3)
    check("no notes means 0",
          count_read_last_30_days([], "2026-11-28") == 0)


def test_count_read_this_month():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-31", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of November",
          count_read_this_month(items, 2026, 11) == 2)
    check("October holds only its own read note",
          count_read_this_month(items, 2026, 10) == 1)
    check("no notes means 0",
          count_read_this_month([], 2026, 11) == 0)


def test_count_unread_last_14_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-11-10"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 14 days, undated included",
          count_unread_last_14_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_unread_last_14_days(items, "2026-11-25") == 2)
    check("no notes means 0",
          count_unread_last_14_days([], "2026-11-28") == 0)


def test_count_read_last_60_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-05", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-09-20", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
    ]
    check("counts the read notes of the last 60 days, undated included",
          count_read_last_60_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer read notes",
          count_read_last_60_days(items, "2026-11-25") == 3)
    check("no notes means 0",
          count_read_last_60_days([], "2026-11-28") == 0)


def test_count_read_last_90_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-05", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-09-20", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
    ]
    check("counts the read notes of the last 90 days, undated included",
          count_read_last_90_days(items, "2026-11-28") == 5)
    check("an earlier window end counts fewer read notes",
          count_read_last_90_days(items, "2026-11-25") == 4)
    check("no notes means 0",
          count_read_last_90_days([], "2026-11-28") == 0)


def test_count_read_last_180_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-05", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-06-15", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-05-20", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "w",
         "date": "2026-11-28"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "q",
         "read": True},
    ]
    check("counts the read notes of the last 180 days, undated included",
          count_read_last_180_days(items, "2026-11-28") == 5)
    check("an earlier window end counts fewer read notes",
          count_read_last_180_days(items, "2026-11-25") == 4)
    check("no notes means 0",
          count_read_last_180_days([], "2026-11-28") == 0)


def test_count_read_last_365_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-05", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2025-12-15", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2025-11-20", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "w",
         "date": "2026-11-28"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "q",
         "read": True},
    ]
    check("counts the read notes of the last 365 days, undated included",
          count_read_last_365_days(items, "2026-11-28") == 5)
    check("an earlier window end counts fewer read notes",
          count_read_last_365_days(items, "2026-11-25") == 4)
    check("no notes means 0",
          count_read_last_365_days([], "2026-11-28") == 0)


def test_count_unread_last_180_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-06-15"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "date": "2026-05-20"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "q"},
    ]
    check("counts the unread notes of the last 180 days, undated included",
          count_unread_last_180_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_180_days(items, "2026-11-25") == 3)
    check("no notes means 0",
          count_unread_last_180_days([], "2026-11-28") == 0)


def test_count_unread_this_year():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-01-05"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2025-12-31"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of 2026, undated included",
          count_unread_this_year(items, 2026) == 3)
    check("only last year's note counts for 2025",
          count_unread_this_year(items, 2025) == 1)
    check("no notes means 0",
          count_unread_this_year([], 2026) == 0)


def test_count_read_today():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts today's read notes, undated included",
          count_read_today(items, "2026-11-28") == 2)
    check("an earlier day counts only its own read notes",
          count_read_today(items, "2026-11-27") == 2)
    check("no notes means 0",
          count_read_today([], "2026-11-28") == 0)


def test_count_read_yesterday():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-27", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-27"},
    ]
    check("counts yesterday's read notes only",
          count_read_yesterday(items, "2026-11-28") == 1)
    check("an earlier end moves yesterday back too",
          count_read_yesterday(items, "2026-11-27") == 0)
    check("no notes means 0",
          count_read_yesterday([], "2026-11-28") == 0)


def test_count_unread_yesterday():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-27"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "z",
         "date": "2026-11-28"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts yesterday's notes only, undated excluded",
          count_unread_yesterday(items, "2026-11-28") == 2)
    check("an earlier end moves yesterday back too",
          count_unread_yesterday(items, "2026-11-27") == 0)
    check("no notes means 0",
          count_unread_yesterday([], "2026-11-28") == 0)


def test_count_unread_last_120_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-08-05"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "date": "2026-06-15"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "q"},
    ]
    check("counts the unread notes of the last 120 days, undated included",
          count_unread_last_120_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_120_days(items, "2026-11-25") == 3)
    check("no notes means 0",
          count_unread_last_120_days([], "2026-11-28") == 0)


def test_count_read_last_21_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 21 days, undated included",
          count_read_last_21_days(items, "2026-11-28") == 3)
    check("an earlier window end counts only the undated note",
          count_read_last_21_days(items, "2026-11-10") == 1)
    check("no notes means 0",
          count_read_last_21_days([], "2026-11-28") == 0)


def test_count_read_last_45_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-10-20", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 45 days, undated included",
          count_read_last_45_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_read_last_45_days(items, "2026-11-05") == 2)
    check("no notes means 0",
          count_read_last_45_days([], "2026-11-28") == 0)


def test_count_unread_last_21_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-20"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 21 days, undated included",
          count_unread_last_21_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_unread_last_21_days(items, "2026-11-25") == 2)
    check("no notes means 0",
          count_unread_last_21_days([], "2026-11-28") == 0)


def test_count_unread_last_45_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-10-20"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-09-01"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 45 days, undated included",
          count_unread_last_45_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_unread_last_45_days(items, "2026-11-05") == 2)
    check("no notes means 0",
          count_unread_last_45_days([], "2026-11-28") == 0)


def test_count_read_last_75_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 75 days, undated included",
          count_read_last_75_days(items, "2026-11-28") == 3)
    check("an earlier window end counts only the undated note",
          count_read_last_75_days(items, "2026-11-10") == 1)
    check("no notes means 0",
          count_read_last_75_days([], "2026-11-28") == 0)


def test_count_read_last_120_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 120 days, undated included",
          count_read_last_120_days(items, "2026-11-28") == 3)
    check("an earlier window end counts only the undated note",
          count_read_last_120_days(items, "2026-11-10") == 1)
    check("no notes means 0",
          count_read_last_120_days([], "2026-11-28") == 0)


def test_count_unread_last_60_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-10-20"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 60 days, undated included",
          count_unread_last_60_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_60_days(items, "2026-11-25") == 3)
    check("no notes means 0",
          count_unread_last_60_days([], "2026-11-28") == 0)


def test_count_unread_last_90_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-10-20"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-09-01"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 90 days, undated included",
          count_unread_last_90_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_90_days(items, "2026-11-05") == 3)
    check("no notes means 0",
          count_unread_last_90_days([], "2026-11-28") == 0)


def test_count_unread_last_365_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-10-20"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2025-12-15"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 365 days, undated included",
          count_unread_last_365_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_365_days(items, "2026-11-05") == 3)
    check("no notes means 0",
          count_unread_last_365_days([], "2026-11-28") == 0)


def test_count_read_last_240_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 240 days, undated included",
          count_read_last_240_days(items, "2026-11-28") == 3)
    check("an earlier window end counts only the undated note",
          count_read_last_240_days(items, "2026-11-10") == 1)
    check("no notes means 0",
          count_read_last_240_days([], "2026-11-28") == 0)


def test_count_read_last_7_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 7 days, undated included",
          count_read_last_7_days(items, "2026-11-28") == 3)
    check("an earlier window end counts only the undated note",
          count_read_last_7_days(items, "2026-11-10") == 1)
    check("no notes means 0",
          count_read_last_7_days([], "2026-11-28") == 0)


def test_count_read_last_14_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-28", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-27", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "v",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 14 days, undated included",
          count_read_last_14_days(items, "2026-11-28") == 3)
    check("an earlier window end counts only the undated note",
          count_read_last_14_days(items, "2026-11-10") == 1)
    check("no notes means 0",
          count_read_last_14_days([], "2026-11-28") == 0)


def test_count_unread_last_75_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-09-01"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 75 days, undated included",
          count_unread_last_75_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_unread_last_75_days(items, "2026-11-25") == 2)
    check("no notes means 0",
          count_unread_last_75_days([], "2026-11-28") == 0)


def test_count_unread_last_240_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-04-15"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 240 days, undated included",
          count_unread_last_240_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_240_days(items, "2026-11-05") == 2)
    check("no notes means 0",
          count_unread_last_240_days([], "2026-11-28") == 0)


def test_count_read_last_150_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-04-15", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 150 days, undated included",
          count_read_last_150_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_read_last_150_days(items, "2026-11-05") == 1)
    check("no notes means 0",
          count_read_last_150_days([], "2026-11-28") == 0)


def test_count_read_last_300_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23", "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28", "read": True},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-04-15", "read": True},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w",
         "read": True},
        {"kind": "due", "icon": "💧", "title": "t", "text": "u",
         "date": "2026-11-28"},
    ]
    check("counts the read notes of the last 300 days, undated included",
          count_read_last_300_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_read_last_300_days(items, "2026-11-05") == 2)
    check("no notes means 0",
          count_read_last_300_days([], "2026-11-28") == 0)


def test_count_unread_last_150_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-04-15"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 150 days, undated included",
          count_unread_last_150_days(items, "2026-11-28") == 3)
    check("an earlier window end counts fewer notes",
          count_unread_last_150_days(items, "2026-11-05") == 1)
    check("no notes means 0",
          count_unread_last_150_days([], "2026-11-28") == 0)


def test_count_unread_last_300_days():
    items = [
        {"kind": "due", "icon": "💧", "title": "t", "text": "x",
         "date": "2026-11-23"},
        {"kind": "due", "icon": "💧", "title": "t", "text": "y",
         "date": "2026-11-28"},
        {"kind": "streak", "icon": "🔥", "title": "t", "text": "z",
         "date": "2026-04-15"},
        {"kind": "goal", "icon": "🎯", "title": "t", "text": "w"},
    ]
    check("counts the unread notes of the last 300 days, undated included",
          count_unread_last_300_days(items, "2026-11-28") == 4)
    check("an earlier window end counts fewer notes",
          count_unread_last_300_days(items, "2026-11-05") == 2)
    check("no notes means 0",
          count_unread_last_300_days([], "2026-11-28") == 0)


if __name__ == "__main__":
    test_notifications()
    test_count_unread_for_habit()
    test_count_unread_by_kind()
    test_count_unread_this_week()
    test_count_unread_last_7_days()
    test_count_unread_last_30_days()
    test_count_read_this_week()
    test_count_unread_this_month()
    test_count_read_last_30_days()
    test_count_read_this_month()
    test_count_unread_last_14_days()
    test_count_read_last_60_days()
    test_count_read_last_90_days()
    test_count_read_last_180_days()
    test_count_read_last_365_days()
    test_count_unread_last_180_days()
    test_count_unread_this_year()
    test_count_read_today()
    test_count_read_yesterday()
    test_count_unread_yesterday()
    test_count_unread_last_120_days()
    test_count_read_last_21_days()
    test_count_read_last_45_days()
    test_count_unread_last_21_days()
    test_count_unread_last_45_days()
    test_count_read_last_75_days()
    test_count_read_last_120_days()
    test_count_unread_last_60_days()
    test_count_unread_last_90_days()
    test_count_unread_last_365_days()
    test_count_read_last_240_days()
    test_count_read_last_7_days()
    test_count_read_last_14_days()
    test_count_unread_last_75_days()
    test_count_unread_last_240_days()
    test_count_read_last_150_days()
    test_count_read_last_300_days()
    test_count_unread_last_150_days()
    test_count_unread_last_300_days()
    print(f"{PASSED} tests passed")
