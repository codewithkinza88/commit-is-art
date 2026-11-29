"""Plain-script tests for app.celebration.

Run:  python3 tests/test_celebration.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import date, timedelta

from app.celebration import (celebration_for,  # noqa: E402
                             celebration_message,
                             days_to_next_milestone,
                             is_milestone,
                             milestone_message, milestones_reached, milestones_count,
                             next_milestone_streak,
                             next_milestone_message, streak_milestones_reached)

from app.habits import new_habit  # noqa: E402
from app.tracker import set_done  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def main():
    check("week milestone", milestone_message(7) == "One whole week! 🌸")
    check("month milestone", "month" in milestone_message(30))
    check("hundred milestone", is_milestone(100) is True)
    check("ordinary day", milestone_message(5) == "")
    check("ordinary not milestone", is_milestone(5) is False)
    check("zero is not milestone", milestone_message(0) == "")


def test_days_to_next_milestone():
    check("5 days in, the 7-day milestone is 2 away",
          days_to_next_milestone(5) == (7, 2))
    check("a milestone day points at the next one",
          days_to_next_milestone(7) == (14, 7))
    check("past the last milestone there is no next one",
          days_to_next_milestone(100) is None)


def test_celebration_for():
    check("a 7-day streak celebrates its milestone",
          celebration_for(7) == {"emoji": "🌷",
                                 "message": "One whole week! 🌸"})
    check("a 3-day streak is growing, with a growing emoji",
          celebration_for(3) == {"emoji": "🪴",
                                 "message": "3 days and growing!"})
    check("a fresh streak sprouts",
          celebration_for(0) == {"emoji": "🌱",
                                 "message": "0 days and growing!"})


def test_celebration_message():
    check("a milestone day celebrates its milestone",
          celebration_message(7) == "One whole week! 🌸")
    check("an ordinary streak is growing",
          celebration_message(5) == "5 days and growing!")
    check("one day is singular",
          celebration_message(1) == "1 day and growing!")


def test_next_milestone_message():
    check("5 days in, 2 to go to a 7-day streak",
          next_milestone_message(5) == "🎯 2 more day(s) to a 7-day streak!")
    check("a milestone day looks ahead to the next one",
          next_milestone_message(7) == "🎯 7 more day(s) to a 14-day streak!")
    check("past the last milestone there is no next message",
          next_milestone_message(100) == "")


def test_milestones_reached():
    check("a 14-day streak reached 7 and 14",
          milestones_reached(14) == [7, 14])
    check("a 6-day streak reached nothing yet",
          milestones_reached(6) == [])
    check("a 100-day streak reached every milestone",
          milestones_reached(100) == [7, 14, 30, 100])


def test_next_milestone_streak():
    check("a fresh streak aims for 7", next_milestone_streak(0) == 7)
    check("a milestone day aims at the next one",
          next_milestone_streak(7) == 14)
    check("past the last milestone there is no next one",
          next_milestone_streak(100) is None)


def test_milestones_count():
    check("one week reaches one milestone",
          milestones_count(7) == 1)
    check("thirty days reach three milestones",
          milestones_count(30) == 3)
    check("three days reach no milestone yet",
          milestones_count(3) == 0)


def test_streak_milestones_reached():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    day = date(2026, 10, 11)
    while day <= date(2026, 11, 9):
        set_done(logs, h2["id"], day.isoformat(), True)
        day += timedelta(days=1)
    check("a 7-day and a 30-day streak reach their milestones",
          streak_milestones_reached(logs, [h1, h2], date(2026, 11, 9))
          == [("Study", 7), ("Read", 7), ("Read", 30)])
    check("no habits means no milestones",
          streak_milestones_reached(logs, [], date(2026, 11, 9)) == [])
    check("short streaks reach no milestones",
          streak_milestones_reached({}, [h1, h2], date(2026, 11, 9)) == [])


if __name__ == "__main__":
    main()
    test_days_to_next_milestone()
    test_milestones_reached()
    test_next_milestone_message()
    test_celebration_for()
    test_celebration_message()
    test_next_milestone_streak()
    test_milestones_count()
    test_streak_milestones_reached()
    print(f"{PASSED} tests passed")
