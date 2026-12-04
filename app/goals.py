"""Weekly minutes goals (pure logic, no Flet).

A habit can have a weekly minutes goal (e.g. study 300 minutes a
week). This module measures progress over the last 7 days ending on
a given date.
"""

from datetime import date, timedelta

from app.tracker import minutes_for, minutes_this_month_for_habit


def minutes_in_last_7_days(logs, habit, end_date=None):
    """Total minutes logged for a habit over the last 7 days."""
    end = end_date or date.today()
    if isinstance(end, str):
        end = date.fromisoformat(end)
    total = 0
    for i in range(7):
        day = end - timedelta(days=i)
        total += minutes_for(logs, habit["id"], day.isoformat())
    return total


def weekly_goal_progress(logs, habit, weekly_target_minutes, end_date=None):
    """Progress towards a weekly minutes goal.

    Returns {"minutes", "target", "percent", "remaining", "met"}.
    A target of 0 or less means no goal, so it is always met.
    """
    target = max(0, int(weekly_target_minutes or 0))
    minutes = minutes_in_last_7_days(logs, habit, end_date)
    if target == 0:
        return {"minutes": minutes, "target": 0, "percent": 100,
                "remaining": 0, "met": True}
    percent = min(100, round(100 * minutes / target))
    return {
        "minutes": minutes,
        "target": target,
        "percent": percent,
        "remaining": max(0, target - minutes),
        "met": minutes >= target,
    }


def weekly_goal_remaining(logs, habit, weekly_target_minutes, end_date=None):
    """Minutes left to reach a weekly minutes goal, 0 when met.

    The "remaining" of weekly_goal_progress — 0 when there is no
    goal, or when the goal is already met.
    """
    return weekly_goal_progress(logs, habit, weekly_target_minutes,
                                end_date)["remaining"]


def weekly_goal_warning(progress):
    """Warning line when a weekly goal is not met yet, else ''.

    Takes the dict returned by weekly_goal_progress.
    """
    progress = progress or {}
    if not progress.get("target") or progress.get("met"):
        return ""
    remaining = progress.get("remaining", 0)
    return f"⚠️ {remaining} min left to hit your weekly goal"

def weekly_goal_reached(logs, habit, weekly_target_minutes, end_date=None):
    """True when the weekly minutes goal is met.

    The bool form of weekly_goal_progress's "met" — a target of 0
    or less is always met, matching weekly_goal_progress.
    """
    return weekly_goal_progress(logs, habit, weekly_target_minutes,
                                end_date)["met"]

def weekly_goal_percent(logs, habit, weekly_target_minutes, end_date=None):
    """Percent of the weekly minutes goal reached, capped at 100.

    0 when the target is 0 (there is no goal to measure against).
    """
    target = max(0, int(weekly_target_minutes or 0))
    if target == 0:
        return 0
    minutes = minutes_in_last_7_days(logs, habit, end_date)
    return min(100, round(100 * minutes / target))

def weekly_goal_minutes(logs, habit, weekly_target_minutes, end_date=None):
    """Minutes logged towards the weekly goal (int).

    The "minutes" of weekly_goal_progress — the accessor form
    beside weekly_goal_remaining.
    """
    return int(weekly_goal_progress(logs, habit, weekly_target_minutes,
                                    end_date)["minutes"])

def weekly_goal_target(logs, habit, weekly_target_minutes, end_date=None):
    """The weekly minutes goal itself (int, 0 when there is no goal).

    The "target" of weekly_goal_progress — the accessor form
    beside weekly_goal_minutes.
    """
    return int(weekly_goal_progress(logs, habit, weekly_target_minutes,
                                    end_date)["target"])

def weekly_goal_remaining_minutes(logs, habits, target, end_date=None):
    """Minutes left to reach a weekly minutes goal across all habits.

    max(0, target - minutes this week), where the minutes are the
    last-7-days totals from weekly_goal_progress summed over the
    habits; 0 when there is no goal or it is already met.
    """
    target = max(0, int(target or 0))
    minutes = sum(weekly_goal_progress(logs, habit, target, end_date)["minutes"]
                  for habit in (habits or []))
    return max(0, target - minutes)

def weekly_goal_met_last_week(logs, habit, weekly_target_minutes,
                              end_date=None):
    """True when last week's minutes met the weekly target.

    Last week is the 7 days ending 7 days before end_date, so
    this week's minutes never count. Mirror of weekly_goal_reached
    for the previous week.
    """
    end = end_date or date.today()
    if isinstance(end, str):
        end = date.fromisoformat(end)
    last_week_end = end - timedelta(days=7)
    return weekly_goal_progress(logs, habit, weekly_target_minutes,
                                end_date=last_week_end)["met"]

def monthly_goal_met_this_month(logs, habit, monthly_target_minutes,
                                year, month):
    """True when this month's minutes met the monthly target.

    The month form of weekly_goal_reached — this month's
    minutes (via minutes_this_month_for_habit) against the
    target; a target of 0 or less is always met, matching
    weekly_goal_progress.
    """
    target = max(0, int(monthly_target_minutes or 0))
    if target == 0:
        return True
    return minutes_this_month_for_habit(logs, habit, year, month) >= target
