"""Plain-script tests for app.schedule.

Run:  python3 tests/test_schedule.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import new_habit  # noqa: E402
from app.schedule import (count_due_every_day, count_due_on_weekday,
                          count_due_this_week,
                          count_due_today, count_due_tomorrow,  # noqa: E402
                          count_due_today_undone, due_this_week,
                          habits_due_every_day, habits_due_on,
                          habits_not_due_today, habits_not_due_tomorrow,
                          due_today_names, due_tomorrow_names,
                          due_this_week_names, due_next_week_names,
                          due_tomorrow_habit_names,
                          count_habits_due_tomorrow,
                          due_today_habit_names,
                          count_habits_due_today,
                          count_habits_due_this_week,
                          count_due_next_week,
                          habits_due_tomorrow, count_due_today_done,
                          habits_due_on_weekday_name,
                          is_due_today, next_due_weekday,
                          next_due_weekday_name, weekday_name,
                          weekday_of,
                          count_habits_due_next_week,
                          count_habits_due_last_week,
                          count_habits_due_this_month,
                          count_habits_due_last_month,
                          count_habits_due_last_year,
    count_habits_due_yesterday,
    count_habits_due_last_30_days,
    count_habits_due_last_90_days,
    count_habits_due_next_year,
    count_due_this_month,
    count_due_last_week,
    count_habits_due_last_7_days,
    count_habits_due_last_14_days,
    count_habits_due_last_180_days,
    count_habits_due_last_365_days,
    count_due_last_month,
    count_due_next_year,
    count_habits_due_last_21_days,
    count_habits_due_last_45_days,
    count_habits_due_last_75_days,
    count_habits_due_last_150_days,
    count_due_this_year,
    count_due_last_year,
    count_habits_due_last_240_days,
    count_habits_due_last_60_days,
    count_habits_due_last_120_days,
    count_due_last_21_days,
    count_due_last_45_days,
    count_habits_due_last_300_days,
    count_due_last_7_days,
    count_due_last_14_days,
    count_due_last_30_days,
    count_due_last_90_days,
    count_due_last_60_days,
    count_due_last_75_days,
    count_due_last_120_days,
    count_due_last_180_days,
    count_due_last_240_days,
    count_due_last_365_days,
    count_due_last_150_days,
    count_due_last_300_days,
    count_habits_due_last_28_days,
    count_due_last_28_days,
    count_habits_due_last_100_days,
    count_due_last_100_days,
    count_habits_due_last_35_days,
    count_due_last_35_days,
    count_habits_due_last_200_days,
    count_due_last_200_days)
from app.tracker import set_done  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def main():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, weekend]
    check("monday has daily+weekday", len(habits_due_on(habits, 0)) == 2)
    check("saturday has daily+weekend", len(habits_due_on(habits, 5)) == 2)
    check("sunday excludes weekday habit",
          weekday_only not in habits_due_on(habits, 6))
    check("weekday names", weekday_name(0) == "Mon" and weekday_name(6) == "Sun")
    check("bad weekday name", weekday_name(9) == "?")
    check("empty list", habits_due_on([], 0) == [])


def test_due_this_week():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    monday_only = new_habit("Monday run", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    monday_only["days"] = [0]
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, monday_only, weekend]
    check("friday this week skips the monday-only habit",
          due_this_week(habits, 4) == [daily, weekday_only, weekend])
    check("monday this week has every habit",
          len(due_this_week(habits, 0)) == 4)
    check("sunday this week has daily and weekend only",
          due_this_week(habits, 6) == [daily, weekend])


def test_is_due_today():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    check("a habit with no days is due every day",
          is_due_today(daily, 5) is True)
    check("a Mon-Fri habit is due on Monday",
          is_due_today(weekday_only, 0) is True)
    check("a Mon-Fri habit is not due on Saturday",
          is_due_today(weekday_only, 5) is False)


def test_habits_due_tomorrow():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, weekend]
    check("due tomorrow from Friday is daily and weekend",
          habits_due_tomorrow(habits, 4) == [daily, weekend])
    check("due tomorrow from Sunday wraps to Monday",
          habits_due_tomorrow(habits, 6) == [daily, weekday_only])
    check("due tomorrow with no habits is empty",
          habits_due_tomorrow([], 0) == [])


def test_count_due_today():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, weekend]
    check("two habits due on Monday",
          count_due_today(habits, 0) == 2)
    check("two habits due on Saturday",
          count_due_today(habits, 5) == 2)
    check("no habits due means 0",
          count_due_today([], 0) == 0)


def test_count_due_tomorrow():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, weekend]
    check("two habits due tomorrow from Monday",
          count_due_tomorrow(habits, 0) == 2)
    check("two habits due tomorrow from Friday",
          count_due_tomorrow(habits, 4) == 2)
    check("no habits due means 0",
          count_due_tomorrow([], 0) == 0)


def test_count_due_today_undone():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, weekend]
    logs = {}
    # 2026-11-09 is a Monday: daily + weekday_only due, weekend not.
    check("both due habits are undone at first",
          count_due_today_undone(habits, logs, 0, "2026-11-09") == 2)
    set_done(logs, daily["id"], "2026-11-09", True)
    check("a ticked habit no longer counts as undone",
          count_due_today_undone(habits, logs, 0, "2026-11-09") == 1)
    set_done(logs, weekday_only["id"], "2026-11-09", True)
    check("all due habits done means 0 undone",
          count_due_today_undone(habits, logs, 0, "2026-11-09") == 0)


def test_count_due_this_week():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [daily, weekday_only, weekend]
    check("all three are due at some point from Monday",
          count_due_this_week(habits, 0) == 3)
    check("only the daily and weekend habits are due from Saturday",
          count_due_this_week(habits, 5) == 2)
    check("no habits due this week means 0",
          count_due_this_week([], 0) == 0)


def test_habits_due_every_day():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    check("only the habit without days is due every day",
          habits_due_every_day([daily, weekday_only, weekend]) == [daily])
    check("a habit with an empty days list is due every day",
          habits_due_every_day([daily]) == [daily])
    check("no daily habits gives []",
          habits_due_every_day([weekday_only, weekend]) == [])


def test_weekday_of():
    check("2026-11-09 is a Monday",
          weekday_of("2026-11-09") == 0)
    check("2026-11-14 is a Saturday",
          weekday_of("2026-11-14") == 5)
    check("an impossible date gives -1",
          weekday_of("2026-02-30") == -1)
    check("non-date text gives -1",
          weekday_of("soon") == -1)


def test_count_due_on_weekday():
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF",
                             "2026-11-01")
    weekday_only["days"] = [0, 2, 4]  # Mon, Wed, Fri
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE",
                      "2026-11-01")
    check("two habits are due on Monday",
          count_due_on_weekday([weekday_only, daily], 0) == 2)
    check("only the daily habit is due on Tuesday",
          count_due_on_weekday([weekday_only, daily], 1) == 1)
    check("no habits means nothing due",
          count_due_on_weekday([], 0) == 0)


def test_next_due_weekday_name():
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF",
                             "2026-11-01")
    weekday_only["days"] = [0, 2, 4]  # Mon, Wed, Fri
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE",
                      "2026-11-01")
    check("Tuesday waits until Wednesday",
          next_due_weekday_name(weekday_only, 1) == "Wed")
    check("Saturday wraps around to Monday",
          next_due_weekday_name(weekday_only, 5) == "Mon")
    check("a daily habit names the given weekday",
          next_due_weekday_name(daily, 3) == "Thu")


def test_next_due_weekday():
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF",
                             "2026-11-01")
    weekday_only["days"] = [0, 2, 4]  # Mon, Wed, Fri
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE",
                      "2026-11-01")
    check("due today stays on today",
          next_due_weekday(weekday_only, 2) == 2)
    check("Tuesday waits until Wednesday",
          next_due_weekday(weekday_only, 1) == 2)
    check("Saturday wraps around to Monday",
          next_due_weekday(weekday_only, 5) == 0)
    check("a daily habit is due on the given weekday",
          next_due_weekday(daily, 3) == 3)


def test_habits_due_on_weekday_name():
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF",
                             "2026-11-01")
    weekday_only["days"] = [0, 2, 4]  # Mon, Wed, Fri
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE",
                      "2026-11-01")
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5",
                        "2026-11-01")
    weekend["days"] = [5, 6]
    habits = [weekday_only, daily, weekend]
    check("Tuesday names the daily habit only",
          habits_due_on_weekday_name(habits, "Tue") == [daily])
    check("Saturday names daily and weekend habits",
          habits_due_on_weekday_name(habits, "Sat") == [daily, weekend])
    check("an unknown name names nobody",
          habits_due_on_weekday_name(habits, "Funday") == [])


def test_count_due_every_day():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    check("one habit is due every day",
          count_due_every_day([daily, weekday_only, weekend]) == 1)
    check("no daily habits give 0",
          count_due_every_day([weekday_only, weekend]) == 0)
    check("no habits give 0", count_due_every_day([]) == 0)


def test_habits_not_due_today():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    check("on Monday the weekend habit is not due",
          habits_not_due_today([daily, weekday_only, weekend], 0) == [weekend])
    check("on Saturday the weekday habit is not due",
          habits_not_due_today([daily, weekday_only, weekend], 5)
          == [weekday_only])
    check("no habits give none", habits_not_due_today([], 0) == [])


def test_due_today_names():
    daily = new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    weekday_only = new_habit("Study - DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    weekday_only["days"] = [0, 1, 2, 3, 4]  # Mon-Fri
    weekend = new_habit("Long walk", "Health", 0, "🏃", "#C8F7C5", "2026-11-01")
    weekend["days"] = [5, 6]
    check("Monday names the daily and weekday habits",
          due_today_names([daily, weekday_only, weekend], 0)
          == ["Drink water", "Study - DSA"])
    check("Saturday names the daily and weekend habits",
          due_today_names([daily, weekday_only, weekend], 5)
          == ["Drink water", "Long walk"])
    check("no habits give no names", due_today_names([], 0) == [])


def test_due_tomorrow_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [1]
    habits = [h1, h2, h3]
    check("names the habits due tomorrow (Tuesday after Monday)",
          due_tomorrow_names(habits, 0) == ["Read", "Walk"])
    check("Sunday wraps to Monday",
          due_tomorrow_names(habits, 6) == ["Study", "Walk"])
    check("no habits means no names",
          due_tomorrow_names([], 0) == [])


def test_count_due_today_done():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    check("counts the one due habit already done",
          count_due_today_done([h1, h2], logs, 0, "2026-11-09") == 1)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts both when both are done",
          count_due_today_done([h1, h2], logs, 0, "2026-11-09") == 2)
    check("no done habits means 0",
          count_due_today_done([h1, h2], {}, 0, "2026-11-09") == 0)


def test_habits_not_due_tomorrow():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [1]
    habits = [h1, h2, h3]
    check("names the habits not due tomorrow (Tuesday after Monday)",
          habits_not_due_tomorrow(habits, 0) == [h1])
    check("Sunday wraps to Monday",
          habits_not_due_tomorrow(habits, 6) == [h2])
    check("no habits means none not due",
          habits_not_due_tomorrow([], 0) == [])


def test_due_this_week_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [1]
    habits = [h1, h2, h3]
    check("names every habit due this week from Monday",
          due_this_week_names(habits, 0) == ["Study", "Read", "Walk"])
    check("from Sunday only the every-day habit is due",
          due_this_week_names(habits, 6) == ["Walk"])
    check("no habits means no names",
          due_this_week_names([], 0) == [])


def test_due_next_week_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("names every habit due next week from Saturday",
          due_next_week_names(habits, "2026-11-28")
          == ["Study", "Read", "Walk"])
    check("a Monday-only habit is still due next week",
          due_next_week_names([h1], "2026-11-23") == ["Study"])
    check("no habits means no names",
          due_next_week_names([], "2026-11-28") == [])


def test_count_due_next_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due next week",
          count_due_next_week(habits, "2026-11-28") == 3)
    check("a Monday-only habit still counts",
          count_due_next_week([h1], "2026-11-23") == 1)
    check("no habits counts 0",
          count_due_next_week([], "2026-11-28") == 0)


def test_due_tomorrow_habit_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("names the habits due on Sunday from Saturday",
          due_tomorrow_habit_names(habits, "2026-11-28")
          == ["Read", "Walk"])
    check("Sunday wraps to Monday for tomorrow",
          due_tomorrow_habit_names(habits, "2026-11-29")
          == ["Study", "Walk"])
    check("no habits means no names",
          due_tomorrow_habit_names([], "2026-11-28") == [])


def test_count_habits_due_tomorrow():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due on Sunday from Saturday",
          count_habits_due_tomorrow(habits, "2026-11-28") == 2)
    check("Sunday wraps to Monday for tomorrow",
          count_habits_due_tomorrow(habits, "2026-11-29") == 2)
    check("no habits counts 0",
          count_habits_due_tomorrow([], "2026-11-28") == 0)


def test_due_today_habit_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("names the habits due on Saturday",
          due_today_habit_names(habits, "2026-11-28") == ["Walk"])
    check("Sunday is due for the Sunday habit",
          due_today_habit_names(habits, "2026-11-29")
          == ["Read", "Walk"])
    check("no habits means no names",
          due_today_habit_names([], "2026-11-28") == [])


def test_count_habits_due_today():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due on Saturday",
          count_habits_due_today(habits, "2026-11-28") == 1)
    check("Sunday counts two habits",
          count_habits_due_today(habits, "2026-11-29") == 2)
    check("no habits counts 0",
          count_habits_due_today([], "2026-11-28") == 0)


def test_count_habits_due_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due Mon..Saturday",
          count_habits_due_this_week(habits, "2026-11-28") == 2)
    check("Sunday adds the Sunday habit",
          count_habits_due_this_week(habits, "2026-11-29") == 3)
    check("no habits count 0",
          count_habits_due_this_week([], "2026-11-28") == 0)


def test_count_habits_due_next_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due next Mon..Sun",
          count_habits_due_next_week(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_next_week([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_next_week([], "2026-11-28") == 0)


def test_count_habits_due_last_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due last Mon..Sun",
          count_habits_due_last_week(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_week([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_week([], "2026-11-28") == 0)


def test_count_habits_due_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in November",
          count_habits_due_this_month(habits, 2026, 11) == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_this_month([h1], 2026, 11) == 1)
    check("no habits count 0",
          count_habits_due_this_month([], 2026, 11) == 0)


def test_count_habits_due_last_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due last month (October)",
          count_habits_due_last_month(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_month([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_month([], "2026-11-28") == 0)


def test_count_habits_due_last_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due last year (2025)",
          count_habits_due_last_year(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_year([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_year([], "2026-11-28") == 0)


def test_count_habits_due_yesterday():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due on Friday",
          count_habits_due_yesterday(habits, "2026-11-28") == 1)
    check("Sunday adds the Sunday habit",
          count_habits_due_yesterday(habits, "2026-11-30") == 2)
    check("no habits count 0",
          count_habits_due_yesterday([], "2026-11-28") == 0)


def test_count_habits_due_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 30 days",
          count_habits_due_last_30_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_30_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_30_days([], "2026-11-28") == 0)


def test_count_habits_due_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 90 days",
          count_habits_due_last_90_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_90_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_90_days([], "2026-11-28") == 0)


def test_count_habits_due_next_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due next year (2027)",
          count_habits_due_next_year(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_next_year([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_next_year([], "2026-11-28") == 0)


def test_count_due_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in November",
          count_due_this_month(habits, 2026, 11) == 3)
    check("only the Monday habit counts on its own",
          count_due_this_month([h1], 2026, 11) == 1)
    check("no habits count 0",
          count_due_this_month([], 2026, 11) == 0)


def test_count_due_last_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due last Mon..Sun",
          count_due_last_week(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_week([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_week([], "2026-11-28") == 0)


def test_count_habits_due_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 7 days",
          count_habits_due_last_7_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_7_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_7_days([], "2026-11-28") == 0)


def test_count_habits_due_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 14 days",
          count_habits_due_last_14_days(habits, "2026-11-28") == 3)
    check("only the Sunday habit counts on its own",
          count_habits_due_last_14_days([h2], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_14_days([], "2026-11-28") == 0)


def test_count_habits_due_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 180 days",
          count_habits_due_last_180_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_180_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_180_days([], "2026-11-28") == 0)


def test_count_habits_due_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 365 days",
          count_habits_due_last_365_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_365_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_365_days([], "2026-11-28") == 0)


def test_count_due_last_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in October from November",
          count_due_last_month(habits, 2026, 11) == 3)
    check("January wraps to the previous December",
          count_due_last_month([h1], 2026, 1) == 1)
    check("no habits count 0",
          count_due_last_month([], 2026, 11) == 0)


def test_count_due_next_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due next year",
          count_due_next_year(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_next_year([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_next_year([], "2026-11-28") == 0)


def test_count_habits_due_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 21 days",
          count_habits_due_last_21_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_21_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_21_days([], "2026-11-28") == 0)


def test_count_habits_due_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 45 days",
          count_habits_due_last_45_days(habits, "2026-11-28") == 3)
    check("only the Sunday habit counts on its own",
          count_habits_due_last_45_days([h2], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_45_days([], "2026-11-28") == 0)


def test_count_habits_due_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 75 days",
          count_habits_due_last_75_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_75_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_75_days([], "2026-11-28") == 0)


def test_count_habits_due_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 150 days",
          count_habits_due_last_150_days(habits, "2026-11-28") == 3)
    check("only the Sunday habit counts on its own",
          count_habits_due_last_150_days([h2], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_150_days([], "2026-11-28") == 0)


def test_count_due_this_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due this year",
          count_due_this_year(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_this_year([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_this_year([], "2026-11-28") == 0)


def test_count_due_last_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due last year",
          count_due_last_year(habits, "2026-11-28") == 3)
    check("only the Sunday habit counts on its own",
          count_due_last_year([h2], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_year([], "2026-11-28") == 0)


def test_count_habits_due_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 240 days",
          count_habits_due_last_240_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_240_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_240_days([], "2026-11-28") == 0)


def test_count_habits_due_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 60 days",
          count_habits_due_last_60_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_60_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_60_days([], "2026-11-28") == 0)


def test_count_habits_due_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 120 days",
          count_habits_due_last_120_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_120_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_120_days([], "2026-11-28") == 0)


def test_count_due_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 21 days",
          count_due_last_21_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_21_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_21_days([], "2026-11-28") == 0)


def test_count_due_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 45 days",
          count_due_last_45_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_45_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_45_days([], "2026-11-28") == 0)


def test_count_habits_due_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 300 days",
          count_habits_due_last_300_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_300_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_habits_due_last_300_days([], "2026-11-28") == 0)


def test_count_due_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 7 days",
          count_due_last_7_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_7_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_7_days([], "2026-11-28") == 0)


def test_count_due_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 14 days",
          count_due_last_14_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_14_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_14_days([], "2026-11-28") == 0)


def test_count_due_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 30 days",
          count_due_last_30_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_30_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_30_days([], "2026-11-28") == 0)


def test_count_due_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 90 days",
          count_due_last_90_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_90_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_90_days([], "2026-11-28") == 0)


def test_count_due_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 60 days",
          count_due_last_60_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_60_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_60_days([], "2026-11-28") == 0)


def test_count_due_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 75 days",
          count_due_last_75_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_75_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_75_days([], "2026-11-28") == 0)


def test_count_due_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 120 days",
          count_due_last_120_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_120_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_120_days([], "2026-11-28") == 0)


def test_count_due_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 180 days",
          count_due_last_180_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_180_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_180_days([], "2026-11-28") == 0)


def test_count_due_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 240 days",
          count_due_last_240_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_240_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_240_days([], "2026-11-28") == 0)


def test_count_due_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 365 days",
          count_due_last_365_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_365_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_365_days([], "2026-11-28") == 0)


def test_count_due_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 150 days",
          count_due_last_150_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_150_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_150_days([], "2026-11-28") == 0)


def test_count_due_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 300 days",
          count_due_last_300_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_300_days([h1], "2026-11-28") == 1)
    check("no habits count 0",
          count_due_last_300_days([], "2026-11-28") == 0)


def test_count_habits_due_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 28 days",
          count_habits_due_last_28_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_28_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_habits_due_last_28_days([], "2026-11-28") == 0)


def test_count_due_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 28 days",
          count_due_last_28_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_28_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_due_last_28_days([], "2026-11-28") == 0)


def test_count_habits_due_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 100 days",
          count_habits_due_last_100_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_100_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_habits_due_last_100_days([], "2026-11-28") == 0)


def test_count_due_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 100 days",
          count_due_last_100_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_100_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_due_last_100_days([], "2026-11-28") == 0)


def test_count_habits_due_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 35 days",
          count_habits_due_last_35_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_35_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_habits_due_last_35_days([], "2026-11-28") == 0)


def test_count_due_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 35 days",
          count_due_last_35_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_35_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_due_last_35_days([], "2026-11-28") == 0)


def test_count_habits_due_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 200 days",
          count_habits_due_last_200_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_habits_due_last_200_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_habits_due_last_200_days([], "2026-11-28") == 0)


def test_count_due_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [6]
    habits = [h1, h2, h3]
    check("counts the habits due in the last 200 days",
          count_due_last_200_days(habits, "2026-11-28") == 3)
    check("only the Monday habit counts on its own",
          count_due_last_200_days([h1], "2026-11-28") == 1)
    check("no habits count 0", count_due_last_200_days([], "2026-11-28") == 0)


if __name__ == "__main__":
    main()
    test_due_this_week()
    test_is_due_today()
    test_habits_due_tomorrow()
    test_count_due_today()
    test_count_due_tomorrow()
    test_count_due_today_undone()
    test_count_due_this_week()
    test_weekday_of()
    test_habits_due_every_day()
    test_next_due_weekday()
    test_habits_due_on_weekday_name()
    test_count_due_on_weekday()
    test_next_due_weekday_name()
    test_count_due_every_day()
    test_habits_not_due_today()
    test_due_today_names()
    test_due_tomorrow_names()
    test_count_due_today_done()
    test_habits_not_due_tomorrow()
    test_due_this_week_names()
    test_due_next_week_names()
    test_count_due_next_week()
    test_due_tomorrow_habit_names()
    test_count_habits_due_tomorrow()
    test_due_today_habit_names()
    test_count_habits_due_today()
    test_count_habits_due_this_week()
    test_count_habits_due_next_week()
    test_count_habits_due_last_week()
    test_count_habits_due_this_month()
    test_count_habits_due_last_month()
    test_count_habits_due_last_year()
    test_count_habits_due_yesterday()
    test_count_habits_due_last_30_days()
    test_count_habits_due_last_90_days()
    test_count_habits_due_next_year()
    test_count_due_this_month()
    test_count_due_last_week()
    test_count_habits_due_last_7_days()
    test_count_habits_due_last_14_days()
    test_count_habits_due_last_180_days()
    test_count_habits_due_last_365_days()
    test_count_due_last_month()
    test_count_due_next_year()
    test_count_habits_due_last_21_days()
    test_count_habits_due_last_45_days()
    test_count_habits_due_last_75_days()
    test_count_habits_due_last_150_days()
    test_count_due_this_year()
    test_count_due_last_year()
    test_count_habits_due_last_240_days()
    test_count_habits_due_last_60_days()
    test_count_habits_due_last_120_days()
    test_count_due_last_21_days()
    test_count_due_last_45_days()
    test_count_habits_due_last_300_days()
    test_count_due_last_7_days()
    test_count_due_last_14_days()
    test_count_due_last_30_days()
    test_count_due_last_90_days()
    test_count_due_last_60_days()
    test_count_due_last_75_days()
    test_count_due_last_120_days()
    test_count_due_last_180_days()
    test_count_due_last_240_days()
    test_count_due_last_365_days()
    test_count_due_last_150_days()
    test_count_due_last_300_days()
    test_count_habits_due_last_28_days()
    test_count_due_last_28_days()
    test_count_habits_due_last_100_days()
    test_count_due_last_100_days()
    test_count_habits_due_last_35_days()
    test_count_due_last_35_days()
    test_count_habits_due_last_200_days()
    test_count_due_last_200_days()
    print(f"{PASSED} tests passed")
