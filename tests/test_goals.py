"""Plain-script tests for app.goals (pytest is not installed here).

Run:  python3 tests/test_goals.py
"""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import new_habit  # noqa: E402
from app.tracker import log_minutes  # noqa: E402
from app.goals import (minutes_in_last_7_days, weekly_goal_progress,  # noqa: E402
                       weekly_goal_warning, weekly_goal_remaining,
                       weekly_goal_reached, weekly_goal_percent,
                       weekly_goal_minutes, weekly_goal_target,
                       weekly_goal_remaining_minutes,
                       weekly_goal_met_last_week,
                       monthly_goal_met_this_month)

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def test_minutes_in_last_7_days():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-06", 30)
    log_minutes(logs, habit["id"], "2026-11-07", 45)
    log_minutes(logs, habit["id"], "2026-10-30", 99)  # older than 7 days
    check("last 7 days minutes is 75",
          minutes_in_last_7_days(logs, habit, date(2026, 11, 7)) == 75)


def test_weekly_goal_progress():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 45)
    progress = weekly_goal_progress(logs, habit, 90, date(2026, 11, 7))
    check("goal percent is 50", progress["percent"] == 50)
    check("goal remaining is 45", progress["remaining"] == 45)
    check("goal is not met yet", progress["met"] is False)


def test_weekly_goal_met_and_no_goal():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 120)
    check("goal met at 120 of 90",
          weekly_goal_progress(logs, habit, 90, date(2026, 11, 7))["met"] is True)
    check("no goal is always met",
          weekly_goal_progress(logs, habit, 0, date(2026, 11, 7))["met"] is True)


def test_weekly_goal_warning():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 45)
    short = weekly_goal_progress(logs, habit, 90, date(2026, 11, 7))
    check("warning names the minutes left",
          weekly_goal_warning(short) == "⚠️ 45 min left to hit your weekly goal")
    met = weekly_goal_progress(logs, habit, 30, date(2026, 11, 7))
    check("no warning when goal is met", weekly_goal_warning(met) == "")
    check("no warning without a goal",
          weekly_goal_warning(weekly_goal_progress(
              logs, habit, 0, date(2026, 11, 7))) == "")


def test_weekly_goal_remaining():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 45)
    check("45 minutes left of a 90-minute goal",
          weekly_goal_remaining(logs, habit, 90, date(2026, 11, 7)) == 45)
    check("0 left when the goal is met",
          weekly_goal_remaining(logs, habit, 30, date(2026, 11, 7)) == 0)
    check("0 left when there is no goal",
          weekly_goal_remaining(logs, habit, 0, date(2026, 11, 7)) == 0)


def test_weekly_goal_reached():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 30)
    check("the goal is reached when the minutes cover it",
          weekly_goal_reached(logs, habit, 30, date(2026, 11, 7)) is True)
    check("the goal is not reached when minutes fall short",
          weekly_goal_reached(logs, habit, 60, date(2026, 11, 7)) is False)
    check("a target of 0 is always met",
          weekly_goal_reached(logs, habit, 0, date(2026, 11, 7)) is True)


def test_weekly_goal_percent():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 30)
    check("half the target is 50 percent",
          weekly_goal_percent(logs, habit, 60, date(2026, 11, 7)) == 50)
    check("the full target is 100 percent",
          weekly_goal_percent(logs, habit, 30, date(2026, 11, 7)) == 100)
    check("no target means 0 percent",
          weekly_goal_percent(logs, habit, 0, date(2026, 11, 7)) == 0)


def test_weekly_goal_minutes():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 30)
    check("the minutes towards the goal are read",
          weekly_goal_minutes(logs, habit, 60, date(2026, 11, 7)) == 30)
    check("no minutes logged means 0",
          weekly_goal_minutes({}, habit, 60, date(2026, 11, 7)) == 0)
    check("minutes still count when there is no goal",
          weekly_goal_minutes(logs, habit, 0, date(2026, 11, 7)) == 30)


def test_weekly_goal_target():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 30)
    check("the goal target is read",
          weekly_goal_target(logs, habit, 60, date(2026, 11, 7)) == 60)
    check("no goal means a target of 0",
          weekly_goal_target(logs, habit, 0, date(2026, 11, 7)) == 0)
    check("a negative target is read as 0",
          weekly_goal_target(logs, habit, -10, date(2026, 11, 7)) == 0)


def test_weekly_goal_remaining_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-07", 30)
    log_minutes(logs, h2["id"], "2026-11-07", 40)
    check("seventy minutes towards a hundred leaves thirty",
          weekly_goal_remaining_minutes(logs, [h1, h2], 100,
                                        date(2026, 11, 7)) == 30)
    check("a met goal leaves nothing remaining",
          weekly_goal_remaining_minutes(logs, [h1, h2], 60,
                                        date(2026, 11, 7)) == 0)
    check("no habits means the whole target remains",
          weekly_goal_remaining_minutes(logs, [], 50,
                                        date(2026, 11, 7)) == 50)


def test_weekly_goal_met_last_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-16", 30)
    log_minutes(logs, h1["id"], "2026-11-17", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 10)
    check("sixty minutes last week meets a sixty-minute goal",
          weekly_goal_met_last_week(logs, h1, 60, "2026-11-28") is True)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-16", 10)
    log_minutes(logs2, h1["id"], "2026-11-25", 90)
    check("this week's minutes do not count for last week",
          weekly_goal_met_last_week(logs2, h1, 60, "2026-11-28") is False)
    check("no goal is always met",
          weekly_goal_met_last_week({}, h1, 0, "2026-11-28") is True)


def test_monthly_goal_met_this_month():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-07", 30)
    log_minutes(logs, habit["id"], "2026-10-30", 99)
    check("thirty minutes this month meets a thirty-minute goal",
          monthly_goal_met_this_month(logs, habit, 30, 2026, 11) is True)
    check("last month's minutes do not count for this month",
          monthly_goal_met_this_month(logs, habit, 60, 2026, 11) is False)
    check("a target of 0 is always met",
          monthly_goal_met_this_month(logs, habit, 0, 2026, 11) is True)


if __name__ == "__main__":
    test_minutes_in_last_7_days()
    test_weekly_goal_progress()
    test_weekly_goal_met_and_no_goal()
    test_weekly_goal_warning()
    test_weekly_goal_remaining()
    test_weekly_goal_reached()
    test_weekly_goal_percent()
    test_weekly_goal_minutes()
    test_weekly_goal_target()
    test_weekly_goal_remaining_minutes()
    test_weekly_goal_met_last_week()
    test_monthly_goal_met_this_month()
    print(f"{PASSED} tests passed")
