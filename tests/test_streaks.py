"""Plain-script tests for app.streaks (pytest is not installed here).

Run:  python3 tests/test_streaks.py
"""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import new_habit  # noqa: E402
from app.tracker import set_done  # noqa: E402
from app.streaks import (average_best_streak, best_streak,
                         days_since_last_done,  # noqa: E402
                         habits_on_streak, habits_with_best_streak, habits_with_best_streak_at_least,
                                              habits_with_streak_at_least,
                         last_done_label, longest_gap,
                         longest_current_streak, longest_streak_overall,
                         median_current_streak,                      streak_leaderboard,                      streak_summaries, streak_summary, streaks_by_habit,
                         total_streak_days, average_streak,
                         average_current_streak,
                         median_best_streak, shortest_best_streak,
                         shortest_current_streak,
                         longest_current_streak_name,
                         shortest_best_streak_name,
                         longest_best_streak_name,
                         average_best_streak_value,
                         habits_with_current_streak_zero,
                         total_current_streak_days,
                         count_habits_with_streak,
                         longest_best_streak_days,
                         longest_best_streak_days,
                         longest_current_streak_days,
                         count_habits_with_best_streak,
                         habits_with_current_streak_above_7,
                         habits_with_current_streak_above_7,
                         habits_with_best_streak_above_7,
                         habits_with_best_streak_above_7,
                         habits_with_current_streak_above_14,
                         habits_with_best_streak_above_14,
                         count_habits_with_current_streak,
                         current_streaks_sorted,
                         total_best_streak_days,
                          habits_with_current_streak_at_least,
                         habits_with_no_streak, streaks_sorted,
                         best_streaks_sorted, count_habits_on_streak,
    habits_with_best_streak_above_30,
    habits_with_best_streak_above_60,
    habits_with_best_streak_above_90,
    habits_with_best_streak_above_120,
    habits_with_current_streak_above_60,
    habits_with_best_streak_above_21,
    habits_with_current_streak_above_90,
    habits_with_best_streak_above_45,
    habits_with_current_streak_above_21,
    habits_with_best_streak_above_75,
    habits_with_current_streak_above_30,
    habits_with_best_streak_above_100,
    habits_with_current_streak_above_45,
    habits_with_best_streak_above_150,
    habits_with_current_streak_above_75,
    habits_with_current_streak_above_120,
    habits_with_best_streak_above_180,
    habits_with_current_streak_above_100,
    habits_with_current_streak_above_150,
    habits_with_current_streak_above_180,
    habits_with_best_streak_above_28,
    habits_with_current_streak_above_28,
    habits_with_best_streak_above_35,
    habits_with_current_streak_above_35)

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def test_best_streak():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-01", "2026-11-02", "2026-11-03", "2026-11-05", "2026-11-06"):
        set_done(logs, habit["id"], day, True)
    check("best streak is 3", best_streak(logs, habit, date(2026, 11, 6)) == 3)
    check("best streak with no logs is 0", best_streak({}, habit) == 0)


def test_days_since_last_done():
    habit = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-05", True)
    check("days since last done is 2",
          days_since_last_done(logs, habit, date(2026, 11, 7)) == 2)
    check("never done returns None",
          days_since_last_done({}, habit) is None)


def test_streak_summary():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07"):
        set_done(logs, habit["id"], day, True)
    summary = streak_summary(logs, habit, date(2026, 11, 7))
    check("summary current streak is 2", summary["current"] == 2)
    check("summary best streak is 2", summary["best"] == 2)
    check("summary days since last is 0",
          summary["days_since_last_done"] == 0)


def test_last_done_label():
    habit = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-05", True)
    check("label for two days ago",
          last_done_label(logs, habit, date(2026, 11, 7)) == "Last done 2 days ago")
    check("label for done today",
          last_done_label(logs, habit, date(2026, 11, 5)) == "Done today 🌸")
    check("label for never done",
          last_done_label({}, habit, date(2026, 11, 7)) == "Not done yet 🌱")


def test_longest_streak_overall():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-01", "2026-11-02", "2026-11-03"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-03", True)
    check("longest streak across habits is 3",
          longest_streak_overall(logs, [h1, h2], date(2026, 11, 3)) == 3)
    check("longest streak with no habits is 0",
          longest_streak_overall(logs, [], date(2026, 11, 3)) == 0)
    check("longest streak with no logs is 0",
          longest_streak_overall({}, [h1, h2], date(2026, 11, 3)) == 0)


def test_shortest_best_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-01", "2026-11-02", "2026-11-03"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-03", True)
    check("shortest best streak across habits is 1",
          shortest_best_streak(logs, [h1, h2], date(2026, 11, 3)) == 1)
    check("shortest streak with no habits is 0",
          shortest_best_streak(logs, [], date(2026, 11, 3)) == 0)
    check("shortest streak with no logs is 0",
          shortest_best_streak({}, [h1, h2], date(2026, 11, 3)) == 0)


def test_average_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-01", "2026-11-02", "2026-11-03"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-03", True)
    check("average best streak of 3 and 1 is 2.0",
          average_streak(logs, [h1, h2], date(2026, 11, 3)) == 2.0)
    check("average streak with no habits is 0.0",
          average_streak(logs, [], date(2026, 11, 3)) == 0.0)
    check("average streak with no logs is 0.0",
          average_streak({}, [h1, h2], date(2026, 11, 3)) == 0.0)


def test_median_best_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    logs = {}
    for day in ("2026-11-01", "2026-11-02", "2026-11-03"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-03", True)
    check("median best streak of 3, 1 and 0 is 1.0",
          median_best_streak(logs, [h1, h2, h3], date(2026, 11, 3)) == 1.0)
    check("median best streak with no habits is 0.0",
          median_best_streak(logs, [], date(2026, 11, 3)) == 0.0)
    check("median of two streaks averages them",
          median_best_streak(logs, [h1, h2], date(2026, 11, 3)) == 2.0)


def test_average_best_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    for day in ("2026-11-01", "2026-11-02", "2026-11-03"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-03", True)
    check("average best streak of 3 and 1 is 2.0",
          average_best_streak(logs, [h1, h2], date(2026, 11, 3)) == 2.0)
    check("average best streak with no habits is 0.0",
          average_best_streak(logs, [], date(2026, 11, 3)) == 0.0)
    check("average best streak of a never-done habit is 0.0",
          average_best_streak({}, [h2], date(2026, 11, 3)) == 0.0)


def test_longest_gap():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    check("never done has no gap", longest_gap(logs, habit) == 0)
    set_done(logs, habit["id"], "2026-11-01", True)
    check("done once has no gap", longest_gap(logs, habit) == 0)
    set_done(logs, habit["id"], "2026-11-02", True)
    check("back-to-back days have no gap", longest_gap(logs, habit) == 0)
    set_done(logs, habit["id"], "2026-11-05", True)
    check("Mon to Thu is a 2-day gap", longest_gap(logs, habit) == 2)
    set_done(logs, habit["id"], "2026-11-06", True)
    check("longest gap stays 2", longest_gap(logs, habit) == 2)


def test_streak_leaderboard():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    board = streak_leaderboard(logs, [h1, h2, h3], date(2026, 11, 6))
    check("longest streak leads the board", board[0]["name"] == "Study")
    check("leaderboard streak is 3", board[0]["current"] == 3)
    check("never-done habit sits last with 0",
          board[-1]["name"] == "Walk" and board[-1]["current"] == 0)
    check("empty habits give an empty board",
          streak_leaderboard(logs, []) == [])


def test_longest_current_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Live streaks on 2026-11-06 are 3, 1, 0 -> longest live is 3.
    check("longest live streak is 3",
          longest_current_streak(logs, [h1, h2, h3],
                                 date(2026, 11, 6)) == 3)
    # On 2026-11-07 every streak is broken -> longest live is 0.
    check("broken streaks give a 0 longest live streak",
          longest_current_streak(logs, [h1, h2, h3],
                                 date(2026, 11, 7)) == 0)
    check("no habits give a 0 longest live streak",
          longest_current_streak(logs, []) == 0)


def test_habits_with_best_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-06", True)
    # Best streaks are 3, 3, 1.
    check("the two habits sharing the best streak are named",
          habits_with_best_streak(logs, [h1, h2, h3],
                                  date(2026, 11, 6)) == ["Study", "Read"])
    check("no habits means an empty list",
          habits_with_best_streak(logs, [], date(2026, 11, 6)) == [])
    check("no streaks at all means an empty list",
          habits_with_best_streak({}, [h1, h2, h3],
                                  date(2026, 11, 6)) == [])


def test_streaks_by_habit():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0.
    check("streaks are keyed by habit id",
          streaks_by_habit(logs, [h1, h2, h3], date(2026, 11, 6))
          == {h1["id"]: 3, h2["id"]: 1, h3["id"]: 0})
    check("no habits means an empty map",
          streaks_by_habit(logs, [], date(2026, 11, 6)) == {})
    check("no logs means every streak is 0",
          streaks_by_habit({}, [h1, h2], date(2026, 11, 6))
          == {h1["id"]: 0, h2["id"]: 0})


def test_streaks_sorted():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0.
    check("streaks sort longest first",
          streaks_sorted(logs, [h1, h2, h3], date(2026, 11, 6))
          == [("Study", 3), ("Read", 1), ("Walk", 0)])
    logs2 = {}
    set_done(logs2, h1["id"], "2026-11-06", True)
    set_done(logs2, h2["id"], "2026-11-06", True)
    check("ties keep creation order",
          streaks_sorted(logs2, [h2, h1, h3], date(2026, 11, 6))
          == [("Read", 1), ("Study", 1), ("Walk", 0)])
    check("no habits means an empty list",
          streaks_sorted(logs, [], date(2026, 11, 6)) == [])


def test_total_streak_days():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0.
    check("total streak days add the live streaks",
          total_streak_days(logs, [h1, h2, h3], date(2026, 11, 6)) == 4)
    check("no habits means 0 streak days",
          total_streak_days(logs, [], date(2026, 11, 6)) == 0)
    check("no logs means 0 streak days",
          total_streak_days({}, [h1, h2, h3], date(2026, 11, 6)) == 0)


def test_habits_with_streak_at_least():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0.
    check("only the 3-day streak reaches level 3",
          habits_with_streak_at_least(logs, [h1, h2, h3], 3,
                                      date(2026, 11, 6)) == ["Study"])
    check("two habits reach level 1, in creation order",
          habits_with_streak_at_least(logs, [h1, h2, h3], 1,
                                      date(2026, 11, 6)) == ["Study", "Read"])
    check("no habit reaches level 4",
          habits_with_streak_at_least(logs, [h1, h2, h3], 4,
                                      date(2026, 11, 6)) == [])


def test_habits_on_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0 -> 2 on a streak.
    check("two habits are on a streak",
          habits_on_streak(logs, [h1, h2, h3], date(2026, 11, 6)) == 2)
    # On 2026-11-07 both streaks are broken -> 0 on a streak.
    check("a broken streak counts as off the streak",
          habits_on_streak(logs, [h1, h2, h3], date(2026, 11, 7)) == 0)
    check("no habits give 0 on a streak",
          habits_on_streak(logs, []) == 0)


def test_habits_with_no_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0 -> only Walk has none.
    check("only the habit with no streak is named",
          habits_with_no_streak(logs, [h1, h2, h3],
                                date(2026, 11, 6)) == ["Walk"])
    # On 2026-11-07 both streaks are broken -> all three have none.
    check("broken streaks all count as no streak",
          habits_with_no_streak(logs, [h1, h2, h3],
                                date(2026, 11, 7)) == ["Study", "Read", "Walk"])
    check("no habits means an empty list",
          habits_with_no_streak(logs, []) == [])


def test_median_current_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    # Current streaks on 2026-11-06 are 3, 1, 0 -> median 1.
    check("median current streak is 1",
          median_current_streak(logs, [h1, h2, h3], date(2026, 11, 6)) == 1.0)
    # A broken streak counts as 0: Study's streak ends 2026-11-07.
    check("a broken streak counts as 0 in the median",
          median_current_streak(logs, [h1, h2, h3], date(2026, 11, 7)) == 0.0)
    check("no habits give a 0.0 median current streak",
          median_current_streak(logs, []) == 0.0)


def test_best_streaks_sorted():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🏃", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-06", True)
    set_done(logs, h3["id"], "2026-11-06", True)
    check("best streaks longest first",
          best_streaks_sorted(logs, [h1, h2], date(2026, 11, 6))
          == [("Study", 3), ("Read", 1)])
    check("a tie keeps creation order",
          best_streaks_sorted(logs, [h2, h3], date(2026, 11, 6))
          == [("Read", 1), ("Walk", 1)])
    check("no habits give no pairs", best_streaks_sorted(logs, []) == [])


def test_count_habits_on_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-06", True)
    check("one habit on a streak",
          count_habits_on_streak(logs, [h1, h2], date(2026, 11, 6)) == 1)
    check("a broken streak counts as 0",
          count_habits_on_streak(logs, [h1, h2], date(2026, 11, 7)) == 0)
    check("no habits give 0", count_habits_on_streak(logs, []) == 0)


def test_streak_summaries():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-06", True)
    summaries = streak_summaries(logs, [h1, h2], date(2026, 11, 6))
    check("one summary per habit", len(summaries) == 2)
    check("the first summary carries the live streak",
          summaries[0]["current"] == 1)
    check("no habits give no summaries", streak_summaries(logs, []) == [])


def test_habits_with_best_streak_at_least():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("a 3-day best streak reaches 3",
          habits_with_best_streak_at_least(logs, [h1, h2], 3,
                                           date(2026, 11, 9)) == ["Study"])
    check("a 3-day best streak reaches 2",
          habits_with_best_streak_at_least(logs, [h1, h2], 2,
                                           date(2026, 11, 9)) == ["Study"])
    check("no habit reaches 4",
          habits_with_best_streak_at_least(logs, [h1, h2], 4,
                                           date(2026, 11, 9)) == [])


def test_average_current_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("a 3-day and a 1-day current streak average 2.0",
          average_current_streak(logs, [h1, h2], date(2026, 11, 9)) == 2.0)
    check("no habits means 0.0",
          average_current_streak(logs, [], date(2026, 11, 9)) == 0.0)
    check("no done days means 0.0",
          average_current_streak({}, [h1, h2], date(2026, 11, 9)) == 0.0)


def test_shortest_current_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("the shortest current streak is the 1-day one",
          shortest_current_streak(logs, [h1, h2], date(2026, 11, 9)) == 1)
    check("no habits means 0",
          shortest_current_streak(logs, [], date(2026, 11, 9)) == 0)
    check("no done days means 0",
          shortest_current_streak({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_longest_current_streak_name():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("names the habit with the longest live streak",
          longest_current_streak_name(logs, [h1, h2], date(2026, 11, 9))
          == "Study")
    check("no habits means no name",
          longest_current_streak_name(logs, [], date(2026, 11, 9)) == "")
    check("no live streak means no name",
          longest_current_streak_name({}, [h1, h2], date(2026, 11, 9)) == "")


def test_shortest_best_streak_name():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("names the habit with the shortest best streak",
          shortest_best_streak_name(logs, [h1, h2], date(2026, 11, 9))
          == "Read")
    check("no habits means no name",
          shortest_best_streak_name(logs, [], date(2026, 11, 9)) == "")
    check("a habit never done has the shortest best streak",
          shortest_best_streak_name({}, [h1, h2], date(2026, 11, 9))
          == "Study")


def test_longest_best_streak_name():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("names the habit with the longest best streak",
          longest_best_streak_name(logs, [h1, h2], date(2026, 11, 9))
          == "Study")
    check("no habits means no name",
          longest_best_streak_name(logs, [], date(2026, 11, 9)) == "")
    check("no best streak means no name",
          longest_best_streak_name({}, [h1, h2], date(2026, 11, 9)) == "")


def test_average_best_streak_value():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
        set_done(logs, h3["id"], day, True)
    check("one, two and two best streaks average to five thirds",
          average_best_streak_value(logs, [h1, h2, h3], date(2026, 11, 9))
          == 5 / 3)
    check("no habits means no average and 0.0",
          average_best_streak_value(logs, [], date(2026, 11, 9)) == 0.0)
    check("habits never done average to 0.0",
          average_best_streak_value({}, [h1, h2], date(2026, 11, 9)) == 0.0)


def test_current_streaks_sorted():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
        set_done(logs, h3["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("pairs sort by current streak, ties by name",
          current_streaks_sorted(logs, [h1, h2, h3], date(2026, 11, 9))
          == [("Study", 3), ("Walk", 3), ("Read", 1)])
    check("no habits means no pairs",
          current_streaks_sorted(logs, [], date(2026, 11, 9)) == [])
    check("habits never done have 0 streaks, sorted by name",
          current_streaks_sorted({}, [h1, h2], date(2026, 11, 9))
          == [("Read", 0), ("Study", 0)])


def test_total_best_streak_days():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
        set_done(logs, h3["id"], day, True)
    check("three, two and two best streaks total 7",
          total_best_streak_days(logs, [h1, h2, h3], date(2026, 11, 9)) == 7)
    check("no habits totals 0",
          total_best_streak_days(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done total 0",
          total_best_streak_days({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_habits_with_current_streak_at_least():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
        set_done(logs, h3["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("names the habits with a current streak of at least 2",
          habits_with_current_streak_at_least(logs, [h1, h2, h3], 2,
                                              date(2026, 11, 9))
          == ["Study", "Walk"])
    check("no habit reaches a streak of 4",
          habits_with_current_streak_at_least(logs, [h1, h2, h3], 4,
                                              date(2026, 11, 9)) == [])
    check("no habits means no names",
          habits_with_current_streak_at_least(logs, [], 2,
                                              date(2026, 11, 9)) == [])


def test_habits_with_current_streak_zero():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("names the habit with no current streak",
          habits_with_current_streak_zero(logs, [h1, h2, h3],
                                          date(2026, 11, 9)) == ["Walk"])
    check("no habits means no names",
          habits_with_current_streak_zero(logs, [], date(2026, 11, 9)) == [])
    check("habits never done all have a zero streak",
          habits_with_current_streak_zero({}, [h1, h2], date(2026, 11, 9))
          == ["Study", "Read"])


def test_total_current_streak_days():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("three, one and zero current streaks total 4",
          total_current_streak_days(logs, [h1, h2, h3], date(2026, 11, 9)) == 4)
    check("no habits total 0",
          total_current_streak_days(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done total 0",
          total_current_streak_days({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_count_habits_with_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("two habits on a streak count 2",
          count_habits_with_streak(logs, [h1, h2, h3], date(2026, 11, 9)) == 2)
    check("no habits count 0",
          count_habits_with_streak(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done count 0",
          count_habits_with_streak({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_longest_best_streak_days():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("the longest best streak is 3 days",
          longest_best_streak_days(logs, [h1, h2, h3], date(2026, 11, 9)) == 3)
    check("no habits give 0 days",
          longest_best_streak_days(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done give 0 days",
          longest_best_streak_days({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_count_habits_with_best_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("two habits have a best streak above 0",
          count_habits_with_best_streak(logs, [h1, h2, h3],
                                       date(2026, 11, 9)) == 2)
    check("no habits count 0",
          count_habits_with_best_streak(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done count 0",
          count_habits_with_best_streak({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_habits_with_current_streak_above_7():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05",
                "2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 8-day streak is above 7",
          habits_with_current_streak_above_7(logs, [h1, h2, h3],
                                             date(2026, 11, 9)) == ["Study"])
    check("a 7-day streak is not above 7",
          habits_with_current_streak_above_7(logs, [h1, h2, h3],
                                             date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_7(logs, [], date(2026, 11, 9)) == [])


def test_count_habits_with_current_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("two habits have a current streak above 0",
          count_habits_with_current_streak(logs, [h1, h2, h3],
                                          date(2026, 11, 9)) == 2)
    check("no habits count 0",
          count_habits_with_current_streak(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done count 0",
          count_habits_with_current_streak({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_longest_current_streak_days():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("the longest current streak is 3 days",
          longest_current_streak_days(logs, [h1, h2, h3], date(2026, 11, 9)) == 3)
    check("no habits give 0 days",
          longest_current_streak_days(logs, [], date(2026, 11, 9)) == 0)
    check("habits never done give 0 days",
          longest_current_streak_days({}, [h1, h2], date(2026, 11, 9)) == 0)


def test_habits_with_best_streak_above_7():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05",
                "2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 8-day best streak is above 7",
          habits_with_best_streak_above_7(logs, [h1, h2, h3],
                                          date(2026, 11, 9)) == ["Study"])
    check("a 7-day best streak is not above 7",
          habits_with_best_streak_above_7(logs, [h1, h2, h3],
                                          date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_7(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_current_streak_above_14():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29",
                "2026-10-30", "2026-10-31", "2026-11-01", "2026-11-02",
                "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 15-day streak is above 14",
          habits_with_current_streak_above_14(logs, [h1, h2, h3],
                                              date(2026, 11, 9)) == ["Study"])
    check("a 14-day streak is not above 14",
          habits_with_current_streak_above_14(logs, [h1, h2, h3],
                                              date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_14(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_14():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29",
                "2026-10-30", "2026-10-31", "2026-11-01", "2026-11-02",
                "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 15-day best streak is above 14",
          habits_with_best_streak_above_14(logs, [h1, h2, h3],
                                           date(2026, 11, 9)) == ["Study"])
    check("a 14-day best streak is not above 14",
          habits_with_best_streak_above_14(logs, [h1, h2, h3],
                                           date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_14(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_30():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 10, 10)
    for i in range(31):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 31-day best streak is above 30",
          habits_with_best_streak_above_30(logs, [h1, h2, h3],
                                           date(2026, 11, 9)) == ["Study"])
    check("a 30-day best streak is not above 30",
          habits_with_best_streak_above_30(logs, [h1, h2, h3],
                                           date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_30(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_60():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 9, 10)
    for i in range(61):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 61-day best streak is above 60",
          habits_with_best_streak_above_60(logs, [h1, h2, h3],
                                           date(2026, 11, 9)) == ["Study"])
    check("a 60-day best streak is not above 60",
          habits_with_best_streak_above_60(logs, [h1, h2, h3],
                                           date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_60(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_90():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 8, 10)
    for i in range(91):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 91-day best streak is above 90",
          habits_with_best_streak_above_90(logs, [h1, h2, h3],
                                           date(2026, 11, 9)) == ["Study"])
    check("a 90-day best streak is not above 90",
          habits_with_best_streak_above_90(logs, [h1, h2, h3],
                                           date(2026, 11, 7)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_90(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_120():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 7, 12)
    for i in range(121):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 121-day best streak is above 120",
          habits_with_best_streak_above_120(logs, [h1, h2, h3],
                                            date(2026, 11, 9)) == ["Study"])
    check("a 120-day best streak is not above 120",
          habits_with_best_streak_above_120(logs, [h1, h2, h3],
                                            date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_120(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_current_streak_above_60():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 9, 10)
    for i in range(61):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 61-day current streak is above 60",
          habits_with_current_streak_above_60(logs, [h1, h2, h3],
                                              date(2026, 11, 9)) == ["Study"])
    check("a 30-day current streak is not above 60",
          habits_with_current_streak_above_60(logs, [h1, h2, h3],
                                              date(2026, 10, 9)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_60(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_21():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 10, 19)
    for i in range(22):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 22-day best streak is above 21",
          habits_with_best_streak_above_21(logs, [h1, h2, h3],
                                           date(2026, 11, 9)) == ["Study"])
    check("a 21-day best streak is not above 21",
          habits_with_best_streak_above_21(logs, [h1, h2, h3],
                                           date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_21(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_current_streak_above_90():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 8, 11)
    for i in range(91):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 91-day current streak is above 90",
          habits_with_current_streak_above_90(logs, [h1, h2, h3],
                                              date(2026, 11, 9)) == ["Study"])
    check("a 60-day current streak is not above 90",
          habits_with_current_streak_above_90(logs, [h1, h2, h3],
                                              date(2026, 10, 9)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_90(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_45():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 9, 25)
    for i in range(46):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 46-day best streak is above 45",
          habits_with_best_streak_above_45(logs, [h1, h2, h3],
                 date(2026, 11, 9)) == ["Study"])
    check("a 45-day best streak is not above 45",
          habits_with_best_streak_above_45(logs, [h1, h2, h3],
                 date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_45(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_current_streak_above_21():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 10, 19)
    for i in range(22):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 22-day current streak is above 21",
          habits_with_current_streak_above_21(logs, [h1, h2, h3],
                 date(2026, 11, 9)) == ["Study"])
    check("a 21-day current streak is not above 21",
          habits_with_current_streak_above_21(logs, [h1, h2, h3],
                 date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_21(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_75():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 8, 26)
    for i in range(76):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 76-day best streak is above 75",
          habits_with_best_streak_above_75(logs, [h1, h2, h3],
                 date(2026, 11, 9)) == ["Study"])
    check("a 75-day best streak is not above 75",
          habits_with_best_streak_above_75(logs, [h1, h2, h3],
                 date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_75(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_current_streak_above_30():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    start = date(2026, 10, 10)
    for i in range(31):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 31-day current streak is above 30",
          habits_with_current_streak_above_30(logs, [h1, h2, h3],
                 date(2026, 11, 9)) == ["Study"])
    check("a 30-day current streak is not above 30",
          habits_with_current_streak_above_30(logs, [h1, h2, h3],
                 date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_30(logs, [], date(2026, 11, 9)) == [])


def test_habits_with_best_streak_above_100():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    start = date(2026, 7, 31)
    for i in range(101):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08"):
        set_done(logs, h2["id"], day, True)
    check("only the 101-day best streak is above 100",
          habits_with_best_streak_above_100(logs, [h1, h2],
                 date(2026, 11, 8)) == ["Study"])
    check("a 100-day best streak is not above 100",
          habits_with_best_streak_above_100(logs, [h1, h2],
                 date(2026, 11, 7)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_100(logs, [], date(2026, 11, 8))
          == [])


def test_habits_with_current_streak_above_45():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    start = date(2026, 9, 25)
    for i in range(46):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 46-day current streak is above 45",
          habits_with_current_streak_above_45(logs, [h1, h2],
                 date(2026, 11, 9)) == ["Study"])
    check("a 45-day current streak is not above 45",
          habits_with_current_streak_above_45(logs, [h1, h2],
                 date(2026, 11, 8)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_45(logs, [], date(2026, 11, 9))
          == [])


def test_habits_with_best_streak_above_150():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 8)
    start = end - _timedelta(days=150)
    for i in range(151):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 151-day best streak is above 150",
          habits_with_best_streak_above_150(logs, [h1, h2], end) == ["Study"])
    check("a 150-day best streak is not above 150",
          habits_with_best_streak_above_150(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_150(logs, [], end) == [])


def test_habits_with_current_streak_above_75():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=75)
    for i in range(76):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 76-day current streak is above 75",
          habits_with_current_streak_above_75(logs, [h1, h2], end) == ["Study"])
    check("a 75-day current streak is not above 75",
          habits_with_current_streak_above_75(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_75(logs, [], end) == [])


def test_habits_with_current_streak_above_120():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=120)
    for i in range(121):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 121-day current streak is above 120",
          habits_with_current_streak_above_120(logs, [h1, h2], end) == ["Study"])
    check("a 120-day current streak is not above 120",
          habits_with_current_streak_above_120(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_120(logs, [], end) == [])


def test_habits_with_best_streak_above_180():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 8)
    start = end - _timedelta(days=180)
    for i in range(181):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 181-day best streak is above 180",
          habits_with_best_streak_above_180(logs, [h1, h2], end) == ["Study"])
    check("a 180-day best streak is not above 180",
          habits_with_best_streak_above_180(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_best_streak_above_180(logs, [], end) == [])


def test_habits_with_current_streak_above_100():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=100)
    for i in range(101):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 101-day current streak is above 100",
          habits_with_current_streak_above_100(logs, [h1, h2], end) == ["Study"])
    check("a 100-day current streak is not above 100",
          habits_with_current_streak_above_100(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_100(logs, [], end) == [])


def test_habits_with_current_streak_above_150():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=150)
    for i in range(151):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 151-day current streak is above 150",
          habits_with_current_streak_above_150(logs, [h1, h2], end) == ["Study"])
    check("a 150-day current streak is not above 150",
          habits_with_current_streak_above_150(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_150(logs, [], end) == [])


def test_habits_with_current_streak_above_180():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=180)
    for i in range(181):
        set_done(logs, h1["id"],
                 (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 181-day current streak is above 180",
          habits_with_current_streak_above_180(logs, [h1, h2], end) == ["Study"])
    check("a 180-day current streak is not above 180",
          habits_with_current_streak_above_180(logs, [h1, h2],
                 end - _timedelta(days=1)) == [])
    check("no habits means no names",
          habits_with_current_streak_above_180(logs, [], end) == [])


def test_habits_with_best_streak_above_28():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=28)
    for i in range(29):
        set_done(logs, h1["id"], (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 29-day best streak is above 28", habits_with_best_streak_above_28(logs, [h1, h2], end) == ["Study"])
    check("a 28-day best streak is not above 28", habits_with_best_streak_above_28(logs, [h1, h2], end - _timedelta(days=1)) == [])
    check("no habits means no names", habits_with_best_streak_above_28(logs, [], end) == [])


def test_habits_with_current_streak_above_28():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=28)
    for i in range(29):
        set_done(logs, h1["id"], (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 29-day current streak is above 28", habits_with_current_streak_above_28(logs, [h1, h2], end) == ["Study"])
    check("a 28-day current streak is not above 28", habits_with_current_streak_above_28(logs, [h1, h2], end - _timedelta(days=1)) == [])
    check("no habits means no names", habits_with_current_streak_above_28(logs, [], end) == [])


def test_habits_with_best_streak_above_35():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=35)
    for i in range(36):
        set_done(logs, h1["id"], (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 36-day best streak is above 35", habits_with_best_streak_above_35(logs, [h1, h2], end) == ["Study"])
    check("a 35-day best streak is not above 35", habits_with_best_streak_above_35(logs, [h1, h2], end - _timedelta(days=1)) == [])
    check("no habits means no names", habits_with_best_streak_above_35(logs, [], end) == [])


def test_habits_with_current_streak_above_35():
    from datetime import timedelta as _timedelta

    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    end = date(2026, 11, 9)
    start = end - _timedelta(days=35)
    for i in range(36):
        set_done(logs, h1["id"], (start + _timedelta(days=i)).isoformat(), True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    check("only the 36-day current streak is above 35", habits_with_current_streak_above_35(logs, [h1, h2], end) == ["Study"])
    check("a 35-day current streak is not above 35", habits_with_current_streak_above_35(logs, [h1, h2], end - _timedelta(days=1)) == [])
    check("no habits means no names", habits_with_current_streak_above_35(logs, [], end) == [])


if __name__ == "__main__":
    test_best_streak()
    test_average_streak()
    test_median_best_streak()
    test_median_current_streak()
    test_average_best_streak()
    test_days_since_last_done()
    test_streak_summary()
    test_last_done_label()
    test_longest_streak_overall()
    test_shortest_best_streak()
    test_longest_gap()
    test_streak_leaderboard()
    test_habits_on_streak()
    test_habits_with_no_streak()
    test_longest_current_streak()
    test_habits_with_streak_at_least()
    test_habits_with_best_streak()
    test_streaks_by_habit()
    test_streaks_sorted()
    test_total_streak_days()
    test_best_streaks_sorted()
    test_count_habits_on_streak()
    test_streak_summaries()
    test_habits_with_best_streak_at_least()
    test_average_current_streak()
    test_shortest_current_streak()
    test_longest_current_streak_name()
    test_shortest_best_streak_name()
    test_longest_best_streak_name()
    test_average_best_streak_value()
    test_current_streaks_sorted()
    test_total_best_streak_days()
    test_habits_with_current_streak_at_least()
    test_habits_with_current_streak_zero()
    test_total_current_streak_days()
    test_count_habits_with_streak()
    test_longest_best_streak_days()
    test_count_habits_with_best_streak()
    test_habits_with_current_streak_above_7()
    test_count_habits_with_current_streak()
    test_longest_current_streak_days()
    test_habits_with_best_streak_above_7()
    test_habits_with_current_streak_above_14()
    test_habits_with_best_streak_above_14()
    test_habits_with_best_streak_above_30()
    test_habits_with_best_streak_above_60()
    test_habits_with_best_streak_above_90()
    test_habits_with_best_streak_above_120()
    test_habits_with_current_streak_above_60()
    test_habits_with_best_streak_above_21()
    test_habits_with_current_streak_above_90()
    test_habits_with_best_streak_above_45()
    test_habits_with_current_streak_above_21()
    test_habits_with_best_streak_above_75()
    test_habits_with_current_streak_above_30()
    test_habits_with_best_streak_above_100()
    test_habits_with_current_streak_above_45()
    test_habits_with_best_streak_above_150()
    test_habits_with_current_streak_above_75()
    test_habits_with_current_streak_above_120()
    test_habits_with_best_streak_above_180()
    test_habits_with_current_streak_above_100()
    test_habits_with_current_streak_above_150()
    test_habits_with_current_streak_above_180()
    test_habits_with_best_streak_above_28()
    test_habits_with_current_streak_above_28()
    test_habits_with_best_streak_above_35()
    test_habits_with_current_streak_above_35()
    print(f"{PASSED} tests passed")
