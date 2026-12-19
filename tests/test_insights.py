"""Plain-script tests for app.insights.

Run:  python3 tests/test_insights.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import new_habit  # noqa: E402
from app.insights import (average_consistency, consistency_message,  # noqa: E402
                          consistency_score,                       habits_above_rate, habits_below_rate,
                                                least_consistent_habit, most_consistent_habit,
                          needs_attention, weekly_done_rate, done_rate_for_habit,
                          average_minutes_per_habit,
                          habit_names_by_minutes,
                          habit_names_by_done_count,
                          habit_with_most_minutes_this_week,
                          done_rate_last_7_days,
                          average_done_rate,
                          habit_with_most_minutes_last_7_days,
                          done_rate_last_30_days,
                          habit_with_most_done_this_week,
                          average_done_rate_this_week,
                          habit_with_most_minutes_last_30_days,
                          habit_with_most_done_last_14_days,
                          habit_with_most_done_last_14_days,
                          habit_with_most_done_last_60_days,
                          habit_with_most_done_last_90_days,
                          habit_with_most_done_last_180_days,
                          habit_with_most_minutes_last_14_days,
                          habit_with_most_minutes_last_14_days,
                          habit_with_most_minutes_last_60_days,
                          habit_with_most_minutes_last_90_days,
                          habit_with_most_minutes_last_180_days,
                          done_rate_last_90_days,
                          done_rate_last_90_days,
                          done_rate_last_120_days,
                          done_rate_last_180_days,
                          done_rate_last_365_days,
                          average_done_rate_last_14_days,
                          average_done_rate_last_14_days,
                          average_done_rate_last_60_days,
                          average_done_rate_last_90_days,
                          habit_with_most_minutes_this_month,
                          average_done_rate_last_7_days,
                          habit_with_least_minutes_last_30_days,
                          habit_with_least_minutes_last_30_days,
                          habit_with_least_minutes_last_14_days,
                          habit_with_least_minutes_last_60_days,
                          habit_with_least_minutes_last_90_days,
                          habit_with_least_minutes_last_14_days,
                          habit_with_least_minutes_last_7_days,
                          habit_with_least_done_last_30_days,
                          habit_with_least_done_last_30_days,
                          habit_with_least_done_last_14_days,
                          habit_with_least_done_last_60_days,
                          habit_with_least_done_last_90_days,
                          habit_with_least_done_last_14_days,
                          habit_with_least_done_last_7_days,
                          habit_with_most_done_last_7_days,
                          done_rate_last_14_days,
                          average_done_rate_last_30_days,
                          habit_with_most_done_this_month,
                          habit_with_most_done_last_30_days,
                          done_rate_last_60_days,
                          habit_with_longest_streak,
                          done_rate_this_week,
                          done_rate_for_category,
                          done_rate_overall, habit_with_most_minutes,
                          best_category_by_minutes,
    habit_with_most_done_last_120_days,
    habit_with_most_minutes_last_120_days,
    habit_with_most_done_last_365_days,
    habit_with_most_minutes_last_365_days,
    average_done_rate_last_180_days,
    average_done_rate_last_365_days,
    habit_with_least_minutes_last_180_days,
    habit_with_least_done_last_180_days,
    habit_with_least_minutes_last_120_days,
    habit_with_least_done_last_120_days,
    habit_with_least_minutes_last_365_days,
    habit_with_most_done_last_21_days,
    habit_with_most_minutes_last_21_days,
    habit_with_least_minutes_last_45_days,
    habit_with_least_done_last_45_days,
    done_rate_last_21_days,
    average_done_rate_last_21_days,
    habit_with_least_done_last_75_days,
    habit_with_least_minutes_last_75_days,
    habit_with_most_done_last_75_days,
    habit_with_most_minutes_last_75_days,
    done_rate_last_75_days,
    average_done_rate_last_75_days,
    habit_with_least_done_last_240_days,
    habit_with_most_done_last_45_days,
    habit_with_most_minutes_last_45_days,
    habit_with_least_minutes_last_240_days,
    done_rate_last_45_days,
    average_done_rate_last_150_days,
    habit_with_most_done_last_150_days,
    habit_with_least_done_last_150_days,
    habit_with_most_minutes_last_150_days,
    habit_with_least_minutes_last_150_days,
    done_rate_last_150_days,
    average_done_rate_last_300_days,
    habit_with_most_done_last_240_days,
    habit_with_most_minutes_last_240_days,
    habit_with_most_done_last_300_days,
    habit_with_least_done_last_300_days,
    habit_with_most_minutes_last_300_days,
    habit_with_least_minutes_last_300_days,
    done_rate_last_240_days,
    done_rate_last_300_days,
    average_done_rate_last_120_days,
    average_done_rate_last_240_days,
    habit_with_least_done_last_365_days,
    habit_with_most_done_last_28_days,
    habit_with_least_done_last_28_days,
    habit_with_most_minutes_last_28_days,
    habit_with_least_minutes_last_28_days,
    done_rate_last_28_days,
    average_done_rate_last_28_days,
    habit_with_most_done_last_100_days,
    habit_with_least_minutes_last_100_days,
    habit_with_most_done_last_35_days,
    habit_with_least_done_last_35_days,
    habit_with_most_minutes_last_35_days,
    habit_with_least_minutes_last_35_days,
    done_rate_last_35_days,
    average_done_rate_last_35_days,
    habit_with_most_done_last_200_days,
    habit_with_least_minutes_last_200_days)
from app.tracker import set_done, log_minutes  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def main():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    logs = {}
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    check("consistency 4 of 6", consistency_score(logs, habits, days) == 67)
    check("perfect score", consistency_score(logs, [a], days) == 100)
    check("empty habits", consistency_score(logs, [], days) == 0)
    check("empty days", consistency_score(logs, habits, []) == 0)
    check("needs attention is water", needs_attention(logs, habits, days) is b)
    check("no habits is None", needs_attention(logs, [], days) is None)
    check("most consistent habit is study",
          most_consistent_habit(logs, habits, days) is a)
    check("most consistent with no habits is None",
          most_consistent_habit(logs, [], days) is None)
    check("most consistent with no days is None",
          most_consistent_habit(logs, habits, []) is None)
    check("perfect consistency message", "Amazingly" in consistency_message(100))
    check("steady consistency message", "steady" in consistency_message(75))
    check("no ticks message", "No ticks" in consistency_message(0))


def test_weekly_done_rate():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    logs = {}
    # 7 days ending 2026-11-10: a done all 7, b done 3 -> 10/14 = 71%.
    for day in ("2026-11-04", "2026-11-05", "2026-11-06", "2026-11-07",
                "2026-11-08", "2026-11-09", "2026-11-10"):
        set_done(logs, a["id"], day, True)
    for day in ("2026-11-08", "2026-11-09", "2026-11-10"):
        set_done(logs, b["id"], day, True)
    check("done rate this week is 71%",
          weekly_done_rate(logs, habits, "2026-11-10") == 71)
    check("done rate with no habits is 0",
          weekly_done_rate(logs, [], "2026-11-10") == 0)
    check("done rate with no logs is 0",
          weekly_done_rate({}, habits, "2026-11-10") == 0)


def test_habits_above_rate():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    logs = {}
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    # a done 3/3 (100%), b done 1/3 (33%).
    check("only the 100% habit is above 80%",
          habits_above_rate(logs, habits, days) == [a])
    check("a habit exactly at the threshold counts",
          habits_above_rate(logs, habits, days, 100) == [a])
    check("no habits means nobody above the rate",
          habits_above_rate(logs, [], days) == [])


def test_average_consistency():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    logs = {}
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    # a 100%, b 33% -> mean 67 (rounded).
    check("average consistency means the per-habit rates",
          average_consistency(logs, habits, days) == 67)
    check("no habits means 0 consistency",
          average_consistency(logs, [], days) == 0)
    check("no dates means 0 consistency",
          average_consistency(logs, habits, []) == 0)


def test_habits_below_rate():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    logs = {}
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    # a done 3/3 (100%), b done 1/3 (33%).
    check("only the 33% habit is below 50%",
          habits_below_rate(logs, habits, days) == [b])
    check("nobody is below 30%",
          habits_below_rate(logs, habits, days, 30) == [])
    check("no habits means nobody below the rate",
          habits_below_rate(logs, [], days) == [])


def test_least_consistent_habit():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    logs = {}
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    # a done 3/3, b done 1/3 — b is the least consistent.
    check("least consistent habit is walk",
          least_consistent_habit(logs, habits, days) is b)
    check("least consistent with no habits is None",
          least_consistent_habit(logs, [], days) is None)
    check("least consistent with no days is None",
          least_consistent_habit(logs, habits, []) is None)


def test_done_rate_for_habit():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    # a done 3/3, b done 1/3.
    check("a habit done every day has rate 1.0",
          done_rate_for_habit(logs, a, days) == 1.0)
    check("a habit done one day in three has rate 1/3",
          done_rate_for_habit(logs, b, days) == 1 / 3)
    check("no dates means rate 0.0",
          done_rate_for_habit(logs, a, []) == 0.0)


def test_done_rate_overall():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    habits = [a, b]
    days = ["2026-11-08", "2026-11-09", "2026-11-10"]
    logs = {}
    for d in days:
        set_done(logs, a["id"], d, True)
    set_done(logs, b["id"], "2026-11-08", True)
    check("overall done rate is 67",
          done_rate_overall(logs, habits, days) == 67)
    check("empty habits give 0", done_rate_overall(logs, [], days) == 0)
    check("empty days give 0", done_rate_overall(logs, habits, []) == 0)


def test_habit_with_most_minutes():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    log_minutes(logs, a["id"], "2026-11-09", 30)
    log_minutes(logs, b["id"], "2026-11-09", 45)
    check("most minutes wins",
          habit_with_most_minutes(logs, [a, b], "2026-11-10")["name"] == "Read")
    tied = {}
    log_minutes(tied, a["id"], "2026-11-09", 30)
    log_minutes(tied, b["id"], "2026-11-09", 30)
    check("a tie keeps the first habit",
          habit_with_most_minutes(tied, [b, a], "2026-11-10")["name"] == "Read")
    check("no habits give None",
          habit_with_most_minutes(logs, [], "2026-11-10") is None)


def test_best_category_by_minutes():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    log_minutes(logs, a["id"], "2026-11-09", 30)
    log_minutes(logs, b["id"], "2026-11-09", 45)
    check("most minutes win",
          best_category_by_minutes(logs, [a, b], "2026-11-09") == "Books")
    tied = {}
    log_minutes(tied, a["id"], "2026-11-09", 30)
    log_minutes(tied, b["id"], "2026-11-09", 30)
    check("a tie keeps the first category",
          best_category_by_minutes(tied, [a, b], "2026-11-09") == "Study")
    check("nothing logged gives None",
          best_category_by_minutes(logs, [a, b], "2026-11-10") is None)


def test_done_rate_for_category():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-08", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    dates = ["2026-11-08", "2026-11-09"]
    check("half the Study days done is 50 percent",
          done_rate_for_category(logs, [h1, h2], dates, "Study") == 50)
    check("all the Books days done is 100 percent",
          done_rate_for_category(logs, [h1, h2], dates, "Books") == 100)
    check("a category with no habits is 0",
          done_rate_for_category(logs, [h1, h2], dates, "Mind") == 0)


def test_average_minutes_per_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 40)
    check("seventy minutes over two habits averages 35",
          average_minutes_per_habit(logs, [h1, h2], "2026-11-09") == 35.0)
    check("no habits means 0.0",
          average_minutes_per_habit(logs, [], "2026-11-09") == 0.0)
    check("no minutes means 0.0",
          average_minutes_per_habit({}, [h1, h2], "2026-11-09") == 0.0)


def test_habit_names_by_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 40)
    log_minutes(logs, h3["id"], "2026-11-09", 40)
    check("names sort by minutes, most first",
          habit_names_by_minutes(logs, [h1, h2, h3], "2026-11-09")
          == ["Read", "Walk", "Study"])
    check("a tie on minutes breaks by name",
          habit_names_by_minutes(logs, [h3, h2], "2026-11-09")
          == ["Read", "Walk"])
    check("no habits means no names",
          habit_names_by_minutes(logs, [], "2026-11-09") == [])


def test_habit_with_longest_streak():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("pairs the longest streak with its habit name",
          habit_with_longest_streak(logs, [h1, h2], "2026-11-09")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_longest_streak(logs, [], "2026-11-09") == ("", 0))
    check("no live streak means an empty pair",
          habit_with_longest_streak({}, [h1, h2], "2026-11-09") == ("", 0))


def test_done_rate_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0, 2, 4]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("three done ticks of nine due is 33.3 percent",
          done_rate_this_week(logs, [h1, h2], "2026-11-28") == 33.3)
    check("no habits means nothing due and 0.0",
          done_rate_this_week(logs, [], "2026-11-28") == 0.0)
    check("nothing done this week means 0.0",
          done_rate_this_week({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_names_by_done_count():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-08", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("names sort by done ticks, most first",
          habit_names_by_done_count(logs, [h1, h2, h3], "2026-11-09")
          == ["Read", "Study", "Walk"])
    check("a tie on done ticks breaks by name",
          habit_names_by_done_count(logs, [h3, h2], "2026-11-09")
          == ["Read", "Walk"])
    check("no habits means no names",
          habit_names_by_done_count(logs, [], "2026-11-09") == [])


def test_habit_with_most_minutes_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h2["id"], "2026-11-25", 40)
    log_minutes(logs, h1["id"], "2026-11-22", 99)
    check("pairs the week's top habit with its minutes",
          habit_with_most_minutes_this_week(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_this_week(logs, [], "2026-11-28") == ("", 0))
    check("nothing logged this week means an empty pair",
          habit_with_most_minutes_this_week({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0, 2, 4]
    logs = {}
    set_done(logs, h1["id"], "2026-11-04", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("two done ticks of ten due is 20.0 percent",
          done_rate_last_7_days(logs, [h1, h2], "2026-11-09") == 20.0)
    check("no habits means nothing due and 0.0",
          done_rate_last_7_days(logs, [], "2026-11-09") == 0.0)
    check("nothing done in the window means 0.0",
          done_rate_last_7_days({}, [h1, h2], "2026-11-09") == 0.0)


def test_average_done_rate():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("a full week and three of seven days average to 71.4",
          average_done_rate(logs, [h1, h2], "2026-11-09") == 71.4)
    check("no habits means no average and 0.0",
          average_done_rate(logs, [], "2026-11-09") == 0.0)
    check("nothing done in the window means 0.0",
          average_done_rate({}, [h1, h2], "2026-11-09") == 0.0)


def test_habit_with_most_minutes_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h2["id"], "2026-11-25", 40)
    log_minutes(logs, h1["id"], "2026-11-21", 99)
    check("pairs the window's top habit with its minutes",
          habit_with_most_minutes_last_7_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_7_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_7_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_30_days():
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-15", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-10-29", True)
    check("three done ticks of thirty due is 10.0 percent",
          done_rate_last_30_days(logs, [h2], "2026-11-28") == 10.0)
    check("no habits means nothing due and 0.0",
          done_rate_last_30_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          done_rate_last_30_days({}, [h2], "2026-11-28") == 0.0)


def test_habit_with_most_done_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    check("pairs the week's most-done habit with its count",
          habit_with_most_done_this_week(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_this_week(logs, [], "2026-11-28") == ("", 0))
    check("nothing done this week means an empty pair",
          habit_with_most_done_this_week({}, [h1, h2], "2026-11-28")
          == ("", 0))
    logs3 = {}
    set_done(logs3, h3["id"], "2026-11-22", True)
    check("a tick from last Sunday does not count this week",
          habit_with_most_done_this_week(logs3, [h3], "2026-11-28")
          == ("", 0))


def test_average_done_rate_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-23", "2026-11-24", "2026-11-25", "2026-11-26",
                "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-23", "2026-11-24", "2026-11-25"):
        set_done(logs, h2["id"], day, True)
    check("a full week and half a week average to 75.0",
          average_done_rate_this_week(logs, [h1, h2], "2026-11-28") == 75.0)
    check("no habits means no average and 0.0",
          average_done_rate_this_week(logs, [], "2026-11-28") == 0.0)
    check("nothing done this week means 0.0",
          average_done_rate_this_week({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_most_minutes_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h2["id"], "2026-11-25", 40)
    log_minutes(logs, h1["id"], "2026-10-29", 99)
    check("pairs the window's top habit with its minutes",
          habit_with_most_minutes_last_30_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_30_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-11-20", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_7_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_7_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_7_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_14_days():
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h2["id"], "2026-11-15", True)
    set_done(logs, h2["id"], "2026-11-20", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-13", True)
    check("three done ticks of fourteen due is 21.4 percent",
          done_rate_last_14_days(logs, [h2], "2026-11-28") == 21.4)
    check("no habits means nothing due and 0.0",
          done_rate_last_14_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          done_rate_last_14_days({}, [h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_30_days():
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    end = _date(2026, 11, 28)
    logs = {}
    for i in range(30):
        day = (end - _timedelta(days=i)).isoformat()
        set_done(logs, h1["id"], day, True)
        if i < 15:
            set_done(logs, h2["id"], day, True)
    check("a full window and half a window average to 75.0",
          average_done_rate_last_30_days(logs, [h1, h2], "2026-11-28") == 75.0)
    check("no habits means no average and 0.0",
          average_done_rate_last_30_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          average_done_rate_last_30_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_most_done_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-12-25", True)
    check("pairs the month's most-done habit with its count",
          habit_with_most_done_this_month(logs, [h1, h2], 2026, 11)
          == ("Study", 2))
    check("a tick from another month counts for that month",
          habit_with_most_done_this_month(logs, [h1, h2], 2026, 12)
          == ("Study", 1))
    check("no habits means an empty pair",
          habit_with_most_done_this_month(logs, [], 2026, 11) == ("", 0))
    check("nothing done in the month means an empty pair",
          habit_with_most_done_this_month({}, [h1, h2], 2026, 11)
          == ("", 0))


def test_habit_with_most_done_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-11-15", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-10-29", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_30_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_30_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_60_days():
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h2["id"], "2026-11-15", True)
    set_done(logs, h2["id"], "2026-11-20", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-09-29", True)
    check("three done ticks of sixty due is 5.0 percent",
          done_rate_last_60_days(logs, [h2], "2026-11-28") == 5.0)
    check("no habits means nothing due and 0.0",
          done_rate_last_60_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          done_rate_last_60_days({}, [h2], "2026-11-28") == 0.0)


def test_habit_with_most_done_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-11-14", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_14_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_14_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_14_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h2["id"], "2026-11-25", 40)
    log_minutes(logs, h1["id"], "2026-11-14", 99)
    check("pairs the window's top habit with its minutes",
          habit_with_most_minutes_last_14_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_14_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_14_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_90_days():
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h2["id"], "2026-11-15", True)
    set_done(logs, h2["id"], "2026-11-20", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-08-30", True)
    check("three done ticks of ninety due is 3.3 percent",
          done_rate_last_90_days(logs, [h2], "2026-11-28") == 3.3)
    check("no habits means nothing due and 0.0",
          done_rate_last_90_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          done_rate_last_90_days({}, [h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_14_days():
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    end = _date(2026, 11, 28)
    logs = {}
    for i in range(14):
        day = (end - _timedelta(days=i)).isoformat()
        set_done(logs, h1["id"], day, True)
        if i < 7:
            set_done(logs, h2["id"], day, True)
    check("a full window and half a window average to 75.0",
          average_done_rate_last_14_days(logs, [h1, h2], "2026-11-28") == 75.0)
    check("no habits means no average and 0.0",
          average_done_rate_last_14_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          average_done_rate_last_14_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_most_minutes_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 30)
    log_minutes(logs, h1["id"], "2026-11-09", 20)
    log_minutes(logs, h2["id"], "2026-11-08", 40)
    log_minutes(logs, h1["id"], "2026-12-25", 99)
    check("pairs the month's top habit with its minutes",
          habit_with_most_minutes_this_month(logs, [h1, h2], 2026, 11)
          == ("Study", 50))
    check("minutes from another month count for that month",
          habit_with_most_minutes_this_month(logs, [h1, h2], 2026, 12)
          == ("Study", 99))
    check("no habits means an empty pair",
          habit_with_most_minutes_this_month(logs, [], 2026, 11) == ("", 0))


def test_average_done_rate_last_7_days():
    from datetime import date as _date
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    end = _date(2026, 11, 28)
    logs = {}
    for i in range(7):
        day = (end - _timedelta(days=i)).isoformat()
        set_done(logs, h1["id"], day, True)
        if i < 3:
            set_done(logs, h2["id"], day, True)
    check("a full window and three of seven days average to 71.4",
          average_done_rate_last_7_days(logs, [h1, h2], "2026-11-28") == 71.4)
    check("no habits means no average and 0.0",
          average_done_rate_last_7_days(logs, [], "2026-11-28") == 0.0)
    check("nothing done in the window means 0.0",
          average_done_rate_last_7_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_minutes_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h2["id"], "2026-11-25", 40)
    log_minutes(logs, h1["id"], "2026-10-29", 99)
    check("pairs the window's least-logged habit with its minutes",
          habit_with_least_minutes_last_30_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 40))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_30_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-11-15", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-10-29", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_30_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 2))
    check("no habits means an empty pair",
          habit_with_least_done_last_30_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-09-29", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_60_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_60_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 40)
    log_minutes(logs, h3["id"], "2026-09-29", 90)
    check("pairs the window's top-minutes habit with its minutes",
          habit_with_most_minutes_last_60_days(logs, [h1, h2, h3],
                                               "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_60_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
        set_done(logs, h2["id"], day, True)
    check("six ticks of 240 due days is 2.5 percent",
          done_rate_last_120_days(logs, [h1, h2], "2026-11-28") == 2.5)
    check("no habits means 0.0",
          done_rate_last_120_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_120_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-23", "2026-11-24", "2026-11-25",
                "2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
    check("six of sixty days for one of two habits is 5.0",
          average_done_rate_last_60_days(logs, [h1, h2], "2026-11-28") == 5.0)
    check("no habits means 0.0",
          average_done_rate_last_60_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_60_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_minutes_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_14_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_14_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_14_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_14_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_14_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_14_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_minutes_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-16", 60)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_7_days(logs, [h1, h2, h3],
                                               "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_7_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_7_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-16", True)
    set_done(logs, h1["id"], "2026-11-17", True)
    set_done(logs, h1["id"], "2026-11-18", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_7_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_7_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_7_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-09-15", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_90_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_90_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_90_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 40)
    log_minutes(logs, h3["id"], "2026-08-15", 90)
    check("pairs the window's top-minutes habit with its minutes",
          habit_with_most_minutes_last_90_days(logs, [h1, h2, h3],
                                               "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_90_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_90_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
        set_done(logs, h2["id"], day, True)
    check("six ticks of 360 due days is 1.7 percent",
          done_rate_last_180_days(logs, [h1, h2], "2026-11-28") == 1.7)
    check("no habits means 0.0",
          done_rate_last_180_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_180_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-23", "2026-11-24", "2026-11-25",
                "2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
    check("six of ninety days for one of two habits is 3.3",
          average_done_rate_last_90_days(logs, [h1, h2], "2026-11-28") == 3.3)
    check("no habits means 0.0",
          average_done_rate_last_90_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_90_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_minutes_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_60_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_60_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_60_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_60_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-06-15", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_180_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_180_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_180_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 40)
    log_minutes(logs, h3["id"], "2026-05-31", 90)
    check("pairs the window's top-minutes habit with its minutes",
          habit_with_most_minutes_last_180_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_180_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_180_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
        set_done(logs, h2["id"], day, True)
    check("six ticks of 730 due days is 0.8 percent",
          done_rate_last_365_days(logs, [h1, h2], "2026-11-28") == 0.8)
    check("no habits means 0.0",
          done_rate_last_365_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_365_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_minutes_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_90_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_90_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_90_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_90_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_90_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_90_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2026-07-20", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_120_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_120_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_120_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 40)
    log_minutes(logs, h3["id"], "2026-07-20", 90)
    check("pairs the window's top-minutes habit with its minutes",
          habit_with_most_minutes_last_120_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_120_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_120_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h3["id"], "2025-11-20", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_365_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_365_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_365_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 40)
    log_minutes(logs, h3["id"], "2025-11-20", 90)
    check("pairs the window's top-minutes habit with its minutes",
          habit_with_most_minutes_last_365_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_365_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_365_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_average_done_rate_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-23", "2026-11-24", "2026-11-25",
                "2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
    check("six of 180 days for one of two habits is 1.7",
          average_done_rate_last_180_days(logs, [h1, h2], "2026-11-28") == 1.7)
    check("no habits means 0.0",
          average_done_rate_last_180_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_180_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-23", "2026-11-24", "2026-11-25",
                "2026-11-26", "2026-11-27", "2026-11-28"):
        set_done(logs, h1["id"], day, True)
    check("six of 365 days for one of two habits is 0.8",
          average_done_rate_last_365_days(logs, [h1, h2], "2026-11-28") == 0.8)
    check("no habits means 0.0",
          average_done_rate_last_365_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_365_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_minutes_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_180_days(logs, [h1, h2, h3],
                                                 "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_180_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_180_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_180_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_180_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_180_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_minutes_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-07-01", 5)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_120_days(logs, [h1, h2, h3],
                                                 "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_120_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_120_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-07-01", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_120_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_120_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_120_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_minutes_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2025-12-01", 3)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_365_days(logs, [h1, h2, h3],
                                                 "2026-11-28")
          == ("Read", 13))
    check("an earlier window end counts only the older minutes",
          habit_with_least_minutes_last_365_days(logs, [h1, h2], "2025-12-15")
          == ("Read", 3))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_365_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_365_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h2["id"], "2026-10-20", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_21_days(logs, [h1, h2, h3],
                                            "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_21_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_21_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-10-20", 5)
    check("pairs the window's most-minutes habit with its minutes",
          habit_with_most_minutes_last_21_days(logs, [h1, h2, h3],
                                               "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_21_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_21_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_minutes_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-10-01", 5)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_45_days(logs, [h1, h2, h3],
                                                "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_45_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_45_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_done_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-10-01", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_45_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_45_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_45_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("three of forty-two due ticks is 7.1 percent",
          done_rate_last_21_days(logs, [h1, h2], "2026-11-28") == 7.1)
    check("no habits means 0.0",
          done_rate_last_21_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_21_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 21 days is 7.1 percent",
          average_done_rate_last_21_days(logs, [h1, h2], "2026-11-28")
          == 7.1)
    check("no habits means 0.0",
          average_done_rate_last_21_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_21_days({}, [h1, h2], "2026-11-28")
          == 0.0)


def test_habit_with_least_done_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-09-01", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_75_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_75_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_75_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_minutes_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-09-01", 5)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_75_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 10))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_75_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_75_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h2["id"], "2026-09-01", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_75_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_75_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_75_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-09-01", 5)
    check("pairs the window's most-minutes habit with its minutes",
          habit_with_most_minutes_last_75_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_75_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_75_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("three of one hundred and fifty due ticks is 2.0 percent",
          done_rate_last_75_days(logs, [h1, h2], "2026-11-28") == 2.0)
    check("no habits means 0.0",
          done_rate_last_75_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_75_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 75 days is 2.0 percent",
          average_done_rate_last_75_days(logs, [h1, h2], "2026-11-28") == 2.0)
    check("no habits means 0.0",
          average_done_rate_last_75_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_75_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_done_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-11-25", True)
    set_done(logs, h2["id"], "2026-09-01", True)
    check("pairs the window's least-done habit with its count",
          habit_with_least_done_last_240_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 2))
    check("no habits means an empty pair",
          habit_with_least_done_last_240_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_least_done_last_240_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_done_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-25", True)
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h2["id"], "2026-11-26", True)
    set_done(logs, h2["id"], "2026-09-01", True)
    check("pairs the window's most-done habit with its count",
          habit_with_most_done_last_45_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 3))
    check("no habits means an empty pair",
          habit_with_most_done_last_45_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing done in the window means an empty pair",
          habit_with_most_done_last_45_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_most_minutes_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-09-01", 5)
    check("pairs the window's most-minutes habit with its minutes",
          habit_with_most_minutes_last_45_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Study", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_45_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_most_minutes_last_45_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_habit_with_least_minutes_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-25", 30)
    log_minutes(logs, h1["id"], "2026-11-26", 20)
    log_minutes(logs, h2["id"], "2026-11-26", 10)
    log_minutes(logs, h2["id"], "2026-09-01", 5)
    check("pairs the window's least-minutes habit with its minutes",
          habit_with_least_minutes_last_240_days(logs, [h1, h2, h3], "2026-11-28")
          == ("Read", 15))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_240_days(logs, [], "2026-11-28")
          == ("", 0))
    check("nothing logged in the window means an empty pair",
          habit_with_least_minutes_last_240_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_done_rate_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("three of 90 due ticks is 3.3 percent",
          done_rate_last_45_days(logs, [h1, h2], "2026-11-28") == 3.3)
    check("no habits means 0.0",
          done_rate_last_45_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_45_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 150 days is 1.0 percent",
          average_done_rate_last_150_days(logs, [h1, h2], "2026-11-28") == 1.0)
    check("no habits means 0.0",
          average_done_rate_last_150_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_150_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_most_done_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 150 days is found",
          habit_with_most_done_last_150_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          habit_with_most_done_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_most_done_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_done_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least done ticks in 150 days is found",
          habit_with_least_done_last_150_days(logs, [h1, h2], "2026-11-28") == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_least_done_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_minutes_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most minutes in 150 days is found",
          habit_with_most_minutes_last_150_days(logs, [h1, h2], "2026-11-28") == ("Read", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_most_minutes_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_minutes_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least minutes in 150 days is found",
          habit_with_least_minutes_last_150_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_least_minutes_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_done_rate_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("three done of 300 due over 150 days is 1.0 percent",
          done_rate_last_150_days(logs, [h1, h2], "2026-11-28") == 1.0)
    check("no habits means 0.0",
          done_rate_last_150_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_150_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the mean of two habits over 300 days is 0.5 percent",
          average_done_rate_last_300_days(logs, [h1, h2], "2026-11-28")
          == 0.5)
    check("no habits means 0.0",
          average_done_rate_last_300_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_300_days({}, [h1, h2], "2026-11-28")
          == 0.0)


def test_habit_with_most_done_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 240 days is found",
          habit_with_most_done_last_240_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          habit_with_most_done_last_240_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_most_done_last_240_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_minutes_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most minutes in 240 days is found",
          habit_with_most_minutes_last_240_days(logs, [h1, h2], "2026-11-28") == ("Read", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_240_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_most_minutes_last_240_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_done_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 300 days is found",
          habit_with_most_done_last_300_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          habit_with_most_done_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_most_done_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_done_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least done ticks in 300 days is found",
          habit_with_least_done_last_300_days(logs, [h1, h2], "2026-11-28") == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_least_done_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_minutes_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most minutes in 300 days is found",
          habit_with_most_minutes_last_300_days(logs, [h1, h2], "2026-11-28") == ("Read", 50))
    check("no habits means an empty pair",
          habit_with_most_minutes_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_most_minutes_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_minutes_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least minutes in 300 days is found",
          habit_with_least_minutes_last_300_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          habit_with_least_minutes_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_least_minutes_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_done_rate_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("three done of 480 due over 240 days is 0.6 percent",
          done_rate_last_240_days(logs, [h1, h2], "2026-11-28") == 0.6)
    check("no habits means 0.0",
          done_rate_last_240_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_240_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_done_rate_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("three done of 600 due over 300 days is 0.5 percent",
          done_rate_last_300_days(logs, [h1, h2], "2026-11-28") == 0.5)
    check("no habits means 0.0",
          done_rate_last_300_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          done_rate_last_300_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 120 days is 1.7 percent",
          average_done_rate_last_120_days(logs, [h1, h2], "2026-11-28") == 1.7)
    check("no habits means 0.0",
          average_done_rate_last_120_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_120_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 240 days is 0.8 percent",
          average_done_rate_last_240_days(logs, [h1, h2], "2026-11-28") == 0.8)
    check("no habits means 0.0",
          average_done_rate_last_240_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0",
          average_done_rate_last_240_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_least_done_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least done ticks in 365 days is found",
          habit_with_least_done_last_365_days(logs, [h1, h2],
                                              "2026-11-28") == ("Read", 1))
    check("no habits means an empty pair",
          habit_with_least_done_last_365_days(logs, [],
                                              "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          habit_with_least_done_last_365_days({}, [h1, h2],
                                              "2026-11-28") == ("", 0))


def test_habit_with_most_done_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 28 days is found", habit_with_most_done_last_28_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", habit_with_most_done_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_most_done_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_done_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least done ticks in 28 days is found", habit_with_least_done_last_28_days(logs, [h1, h2], "2026-11-28") == ("Read", 1))
    check("no habits means an empty pair", habit_with_least_done_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_least_done_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_minutes_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most minutes in 28 days is found", habit_with_most_minutes_last_28_days(logs, [h1, h2], "2026-11-28") == ("Read", 50))
    check("no habits means an empty pair", habit_with_most_minutes_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_most_minutes_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_minutes_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least minutes in 28 days is found", habit_with_least_minutes_last_28_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", habit_with_least_minutes_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_least_minutes_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_done_rate_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("three done of 56 due over 28 days is 5.4 percent", done_rate_last_28_days(logs, [h1, h2], "2026-11-28") == 5.4)
    check("no habits means 0.0", done_rate_last_28_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0", done_rate_last_28_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 28 days is 7.1 percent", average_done_rate_last_28_days(logs, [h1, h2], "2026-11-28") == 7.1)
    check("no habits means 0.0", average_done_rate_last_28_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0", average_done_rate_last_28_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_most_done_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 100 days is found", habit_with_most_done_last_100_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", habit_with_most_done_last_100_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_most_done_last_100_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_minutes_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least minutes in 100 days is found", habit_with_least_minutes_last_100_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", habit_with_least_minutes_last_100_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_least_minutes_last_100_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_done_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 35 days is found", habit_with_most_done_last_35_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", habit_with_most_done_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_most_done_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_done_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least done ticks in 35 days is found", habit_with_least_done_last_35_days(logs, [h1, h2], "2026-11-28") == ("Read", 1))
    check("no habits means an empty pair", habit_with_least_done_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_least_done_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_most_minutes_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most minutes in 35 days is found", habit_with_most_minutes_last_35_days(logs, [h1, h2], "2026-11-28") == ("Read", 50))
    check("no habits means an empty pair", habit_with_most_minutes_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_most_minutes_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_minutes_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least minutes in 35 days is found", habit_with_least_minutes_last_35_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", habit_with_least_minutes_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_least_minutes_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_done_rate_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("three done of 70 due over 35 days is 4.3 percent", done_rate_last_35_days(logs, [h1, h2], "2026-11-28") == 4.3)
    check("no habits means 0.0", done_rate_last_35_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0", done_rate_last_35_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_average_done_rate_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-26", True)
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    check("the mean of two habits over 35 days is 5.7 percent", average_done_rate_last_35_days(logs, [h1, h2], "2026-11-28") == 5.7)
    check("no habits means 0.0", average_done_rate_last_35_days(logs, [], "2026-11-28") == 0.0)
    check("no done ticks means 0.0", average_done_rate_last_35_days({}, [h1, h2], "2026-11-28") == 0.0)


def test_habit_with_most_done_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the most done ticks in 200 days is found", habit_with_most_done_last_200_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", habit_with_most_done_last_200_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_most_done_last_200_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_habit_with_least_minutes_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the habit with the least minutes in 200 days is found", habit_with_least_minutes_last_200_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", habit_with_least_minutes_last_200_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", habit_with_least_minutes_last_200_days({}, [h1, h2], "2026-11-28") == ("", 0))


if __name__ == "__main__":
    main()
    test_weekly_done_rate()
    test_habits_below_rate()
    test_least_consistent_habit()
    test_done_rate_for_habit()
    test_habits_above_rate()
    test_average_consistency()
    test_done_rate_overall()
    test_habit_with_most_minutes()
    test_best_category_by_minutes()
    test_done_rate_for_category()
    test_average_minutes_per_habit()
    test_habit_names_by_minutes()
    test_habit_with_longest_streak()
    test_done_rate_this_week()
    test_habit_names_by_done_count()
    test_habit_with_most_minutes_this_week()
    test_done_rate_last_7_days()
    test_average_done_rate()
    test_habit_with_most_minutes_last_7_days()
    test_done_rate_last_30_days()
    test_habit_with_most_done_this_week()
    test_average_done_rate_this_week()
    test_habit_with_most_minutes_last_30_days()
    test_habit_with_most_done_last_7_days()
    test_done_rate_last_14_days()
    test_average_done_rate_last_30_days()
    test_habit_with_most_done_this_month()
    test_habit_with_most_done_last_30_days()
    test_done_rate_last_60_days()
    test_habit_with_most_done_last_14_days()
    test_habit_with_most_minutes_last_14_days()
    test_done_rate_last_90_days()
    test_average_done_rate_last_14_days()
    test_habit_with_most_minutes_this_month()
    test_average_done_rate_last_7_days()
    test_habit_with_least_minutes_last_30_days()
    test_habit_with_least_done_last_30_days()
    test_habit_with_most_done_last_60_days()
    test_habit_with_most_minutes_last_60_days()
    test_done_rate_last_120_days()
    test_average_done_rate_last_60_days()
    test_habit_with_least_minutes_last_14_days()
    test_habit_with_least_done_last_14_days()
    test_habit_with_least_minutes_last_7_days()
    test_habit_with_least_done_last_7_days()
    test_habit_with_most_done_last_90_days()
    test_habit_with_most_minutes_last_90_days()
    test_done_rate_last_180_days()
    test_average_done_rate_last_90_days()
    test_habit_with_least_minutes_last_60_days()
    test_habit_with_least_done_last_60_days()
    test_habit_with_most_done_last_180_days()
    test_habit_with_most_minutes_last_180_days()
    test_done_rate_last_365_days()
    test_habit_with_least_minutes_last_90_days()
    test_habit_with_least_done_last_90_days()
    test_habit_with_most_done_last_120_days()
    test_habit_with_most_minutes_last_120_days()
    test_habit_with_most_done_last_365_days()
    test_habit_with_most_minutes_last_365_days()
    test_average_done_rate_last_180_days()
    test_average_done_rate_last_365_days()
    test_habit_with_least_minutes_last_180_days()
    test_habit_with_least_done_last_180_days()
    test_habit_with_least_minutes_last_120_days()
    test_habit_with_least_done_last_120_days()
    test_habit_with_least_minutes_last_365_days()
    test_habit_with_most_done_last_21_days()
    test_habit_with_most_minutes_last_21_days()
    test_habit_with_least_minutes_last_45_days()
    test_habit_with_least_done_last_45_days()
    test_done_rate_last_21_days()
    test_average_done_rate_last_21_days()
    test_habit_with_least_done_last_75_days()
    test_habit_with_least_minutes_last_75_days()
    test_habit_with_most_done_last_75_days()
    test_habit_with_most_minutes_last_75_days()
    test_done_rate_last_75_days()
    test_average_done_rate_last_75_days()
    test_habit_with_least_done_last_240_days()
    test_habit_with_most_done_last_45_days()
    test_habit_with_most_minutes_last_45_days()
    test_habit_with_least_minutes_last_240_days()
    test_done_rate_last_45_days()
    test_average_done_rate_last_150_days()
    test_habit_with_most_done_last_150_days()
    test_habit_with_least_done_last_150_days()
    test_habit_with_most_minutes_last_150_days()
    test_habit_with_least_minutes_last_150_days()
    test_done_rate_last_150_days()
    test_average_done_rate_last_300_days()
    test_habit_with_most_done_last_240_days()
    test_habit_with_most_minutes_last_240_days()
    test_habit_with_most_done_last_300_days()
    test_habit_with_least_done_last_300_days()
    test_habit_with_most_minutes_last_300_days()
    test_habit_with_least_minutes_last_300_days()
    test_done_rate_last_240_days()
    test_done_rate_last_300_days()
    test_average_done_rate_last_120_days()
    test_average_done_rate_last_240_days()
    test_habit_with_least_done_last_365_days()
    test_habit_with_most_done_last_28_days()
    test_habit_with_least_done_last_28_days()
    test_habit_with_most_minutes_last_28_days()
    test_habit_with_least_minutes_last_28_days()
    test_done_rate_last_28_days()
    test_average_done_rate_last_28_days()
    test_habit_with_most_done_last_100_days()
    test_habit_with_least_minutes_last_100_days()
    test_habit_with_most_done_last_35_days()
    test_habit_with_least_done_last_35_days()
    test_habit_with_most_minutes_last_35_days()
    test_habit_with_least_minutes_last_35_days()
    test_done_rate_last_35_days()
    test_average_done_rate_last_35_days()
    test_habit_with_most_done_last_200_days()
    test_habit_with_least_minutes_last_200_days()
    print(f"{PASSED} tests passed")
