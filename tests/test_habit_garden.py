"""Plain-script tests for Habit Garden (pytest is not installed here).

Run:  python3 tests/test_habit_garden.py
"""

import os
import sys
import tempfile
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import (  # noqa: E402
    new_habit, add_habit, edit_habit, delete_habit, get_habit,
    archive_habit, active_habits, active_habit_names,
    count_active_habits, habit_names,
    habits_by_category, count_by_category,
    count_by_effort, newest_habit, oldest_habit, habits_with_target,
    habits_without_target, habit_ids, habits_with_icon,
    archived_habit_names, longest_habit_name,
    shortest_habit_name, archived_habit_ids,
    habit_names_sorted,
    count_archived, total_target_minutes,
    clone_habit, habit_age_days, validate_effort,
)
from app.tracker import (  # noqa: E402
    set_done, toggle_done, log_minutes, is_done, minutes_for,
    total_minutes_today, total_minutes_this_week, total_minutes_yesterday,
    total_minutes_in_range, total_minutes_last_30_days,
    total_minutes_last_14_days, total_minutes_last_7_days,
    minutes_for_habit_this_month,
    minutes_for_habit_last_7_days, minutes_for_habit_last_14_days,
    minutes_for_habit_last_30_days,
    minutes_for_habit_yesterday, is_done_yesterday,
    days_done_this_month, best_day_this_month, best_day_last_7_days,
    best_day_last_30_days,
    best_day_by_minutes, days_done_this_week, days_done_last_7_days,
    days_done_last_14_days, days_done_last_30_days,
    first_done_date,
    done_count_today, done_count_yesterday, is_done_today,
    done_count_last_7_days, done_count_this_week,
    minutes_this_week_for_habit, best_day_this_week,
    done_count_last_90_days, minutes_last_90_days_for_habit,
    minutes_last_120_days_for_habit,
    is_done_this_week,
    done_count_this_month_for_habit,
    minutes_this_month_for_habit,
    most_minutes_day_this_month,
    done_count_last_30_days_for_habit,
    minutes_last_30_days_for_habit,
    is_done_this_month,
    minutes_last_7_days_for_habit,
    done_count_last_60_days_for_habit,
    minutes_last_60_days_for_habit,
    done_count_last_90_days_for_habit,
    done_count_last_120_days_for_habit,
    done_count_last_180_days_for_habit,
    minutes_last_180_days_for_habit,
    done_count_this_year_for_habit,
    minutes_this_year_for_habit,
    most_minutes_day_this_year,
    done_count_last_14_days_for_habit,
    minutes_last_14_days_for_habit,
    is_done_this_year,
    current_streak, daily_summary, last_7_days,
    best_day_last_60_days,
    best_day_last_90_days,
    minutes_for_habit_last_60_days,
    minutes_for_habit_last_90_days,
    days_done_last_90_days,
    best_day_last_120_days,
    best_day_last_180_days,
    best_day_last_365_days,
    minutes_for_habit_last_120_days,
    minutes_for_habit_last_180_days,
    days_done_last_60_days,
    best_day_last_21_days,
    best_day_last_45_days,
    minutes_for_habit_last_45_days,
    minutes_for_habit_last_365_days,
    days_done_last_120_days,
    days_done_last_45_days,
    best_day_last_75_days,
    best_day_last_14_days,
    minutes_for_habit_last_75_days,
    minutes_for_habit_last_240_days,
    days_done_last_75_days,
    days_done_last_180_days,
    best_day_last_240_days,
    best_day_last_150_days,
    minutes_for_habit_last_150_days,
    minutes_for_habit_last_300_days,
    days_done_last_240_days,
    days_done_last_365_days,
    best_day_last_300_days,
    minutes_for_habit_last_21_days,
    days_done_last_150_days,
    days_done_last_300_days,
    days_done_last_21_days,
    days_done_last_28_days,
    days_done_last_35_days)
from app.garden import (  # noqa: E402
    counts_text, days_to_next_stage, growth_stage, garden_summary,
    empty_garden_message, next_habit_to_water, plants_by_stage,
    stage_progress, total_plants)
from app.store import empty_store, seed_store, load_store, save_store  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def test_add_edit_delete_habit():
    habits = []
    habit = new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-07")
    add_habit(habits, habit)
    check("add_habit", len(habits) == 1 and habits[0]["name"] == "Study — DSA")
    check("edit_habit rename + target",
          edit_habit(habits, habit["id"], name="Study — DSA / course",
                     target_minutes=90)
          and habits[0]["name"] == "Study — DSA / course"
          and habits[0]["target_minutes"] == 90)
    check("edit_habit unknown id returns False",
          edit_habit(habits, "nope", name="X") is False)
    check("edit_habit blank name is ignored",
          edit_habit(habits, habit["id"], name="   ")
          and habits[0]["name"] == "Study — DSA / course")
    check("delete_habit", delete_habit(habits, habit["id"]) and habits == [])
    check("delete_habit unknown id returns False",
          delete_habit(habits, "nope") is False)
    check("get_habit missing returns None", get_habit(habits, "nope") is None)


def test_tick_and_minutes():
    habits = [new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-07")]
    habit = habits[0]
    logs = {}
    check("not done at first", is_done(logs, habit, "2026-11-07") is False)
    set_done(logs, habit["id"], "2026-11-07", True)
    check("tick marks done", is_done(logs, habit, "2026-11-07") is True)
    check("toggle unticks", toggle_done(logs, habit["id"], "2026-11-07") is False)
    check("log_minutes adds up", log_minutes(logs, habit["id"], "2026-11-07", 15) == 15
          and log_minutes(logs, habit["id"], "2026-11-07", 15) == 30)
    check("minutes reach target counts as done",
          minutes_for(logs, habit["id"], "2026-11-07") == 30
          and is_done(logs, habit, "2026-11-07") is True)
    check("log_minutes ignores bad input",
          log_minutes(logs, habit["id"], "2026-11-07", "oops") == 30)


def test_streak_and_summary():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-05"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-05"),
        new_habit("Drink water", "Health", 0, "💧", "#BDE0FE", "2026-11-05"),
    ]
    logs = {}
    # Study done 3 days in a row, reading only today.
    for day in ("2026-11-05", "2026-11-06", "2026-11-07"):
        set_done(logs, habits[0]["id"], day, True)
    set_done(logs, habits[1]["id"], "2026-11-07", True)
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[1]["id"], "2026-11-07", 20)
    check("streak 3 days", current_streak(logs, habits[0],
          end_date=__import__("datetime").date(2026, 11, 7)) == 3)
    check("streak 1 day for reading", current_streak(
        logs, habits[1], end_date=__import__("datetime").date(2026, 11, 7)) == 1)
    summary = daily_summary(logs, habits, "2026-11-07")
    check("daily summary 2 of 3 done", summary["done"] == 2 and summary["total"] == 3)
    check("daily summary percent", summary["percent"] == 67)
    check("daily summary total minutes", summary["total_minutes"] == 65)
    check("daily summary best habit", summary["best_habit"] == "Study — DSA")
    week = last_7_days(logs, habits,
                       end_date=__import__("datetime").date(2026, 11, 7))
    check("last 7 days has 7 entries", len(week) == 7)
    check("last 7 days oldest first", week[0]["date"] == "2026-11-01"
          and week[-1]["date"] == "2026-11-07")


def test_garden_stages():
    check("seed at streak 0", growth_stage(0)["stage"] == "seed")
    check("tick today grows a sprout", growth_stage(0, True)["stage"] == "sprout")
    check("sprout at streak 1", growth_stage(1)["stage"] == "sprout")
    check("growing at streak 2", growth_stage(2)["stage"] == "growing")
    check("blooming at streak 4", growth_stage(4)["stage"] == "blooming")
    check("full bloom at streak 7", growth_stage(7)["stage"] == "full_bloom")
    check("one day to sprout from seed", days_to_next_stage(0) == 1)
    check("one day to growing at streak 1", days_to_next_stage(1) == 1)
    check("two days to blooming at streak 2", days_to_next_stage(2) == 2)
    check("no days left in full bloom", days_to_next_stage(7) == 0)
    habits = [new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-07")]
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    summary = garden_summary(habits, logs, "2026-11-07")
    check("garden summary has one sprout",
          summary["counts"].get("sprout") == 1
          and summary["plants"][0]["label"] == "Sprout")
    check("due today is zero when the only habit is done",
          summary["due_today"] == 0)
    second = new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    summary2 = garden_summary(habits + [second], logs, "2026-11-07")
    check("due today counts undone habits", summary2["due_today"] == 1)
    check("due today is all when nothing is done",
          garden_summary(habits + [second], {}, "2026-11-07")["due_today"] == 2)


def test_empty_store_and_seed():
    check("empty summary is 0%", daily_summary({}, [], "2026-11-07")["percent"] == 0)
    check("empty garden message", "empty" in garden_summary([], {}, "2026-11-07")["message"])
    store = seed_store()
    check("seed store has 3 starter habits", len(store["habits"]) == 3)
    check("seed habits are editable sample data",
          store["habits"][0]["name"] == "Study — DSA / course"
          and store["habits"][1]["target_minutes"] == 30)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "store.json")
        check("missing file loads empty", load_store(path) == empty_store())
        save_store(store, path)
        loaded = load_store(path)
        check("save/load round-trip", len(loaded["habits"]) == 3)
        with open(path, "w", encoding="utf-8") as f:
            f.write("{not json")
        check("corrupt file loads empty", load_store(path) == empty_store())


def test_garden_counts_text():
    check("counts text lists seeds and sprouts",
          counts_text({"seed": 2, "sprout": 1})
          == "🌱 2 seeds • 🌿 1 sprout")
    check("counts text handles full bloom",
          counts_text({"full_bloom": 2}) == "🌷 2 in full bloom")
    check("counts text is empty without plants",
          counts_text({}) == "No plants yet 🌱")
    check("counts text skips zero stages",
          "🌿" not in counts_text({"seed": 1}))


def test_empty_garden_message():
    message = empty_garden_message()
    check("empty garden message mentions empty", "empty" in message)
    check("empty garden message matches garden summary",
          message == garden_summary([], {}, "2026-11-07")["message"])


def test_total_minutes_today():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-05"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-05"),
    ]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[1]["id"], "2026-11-07", 20)
    check("total minutes today sums habits",
          total_minutes_today(logs, habits, "2026-11-07") == 65)
    check("total minutes today is 0 on an empty day",
          total_minutes_today(logs, habits, "2026-11-08") == 0)
    check("total minutes today is 0 with no habits",
          total_minutes_today(logs, [], "2026-11-07") == 0)


def test_next_habit_to_water():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-05"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-05"),
    ]
    logs = {}
    check("next to water is the first habit",
          next_habit_to_water(habits, logs, "2026-11-07") is habits[0])
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    check("next to water skips done habits",
          next_habit_to_water(habits, logs, "2026-11-07") is habits[1])
    set_done(logs, habits[1]["id"], "2026-11-07", True)
    check("next to water is None when all done",
          next_habit_to_water(habits, logs, "2026-11-07") is None)


def test_archive_habit():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-07"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-07"),
    ]
    check("new habits are not archived", habits[0].get("archived") is False)
    check("archive_habit archives and returns the habit",
          archive_habit(habits, habits[0]["id"]) is habits[0]
          and habits[0]["archived"] is True)
    check("active_habits hides archived ones",
          active_habits(habits) == [habits[1]])
    check("archive_habit unknown id returns None",
          archive_habit(habits, "nope") is None)
    check("habits saved before archiving count as active",
          active_habits([{"id": "old", "name": "Old habit"}])[0]["id"] == "old")


def test_done_count_today():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-07"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-07"),
    ]
    logs = {}
    check("done count is 0 with nothing done",
          done_count_today(logs, habits, "2026-11-07") == 0)
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    check("done count is 1 with one habit done",
          done_count_today(logs, habits, "2026-11-07") == 1)
    check("done count is 0 on an empty day",
          done_count_today(logs, habits, "2026-11-08") == 0)


def test_plants_by_stage():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-05"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-05"),
    ]
    logs = {}
    check("plants by stage are seeds with nothing done",
          plants_by_stage(habits, logs, "2026-11-07") == {"seed": 2})
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    check("plants by stage splits done and undone",
          plants_by_stage(habits, logs, "2026-11-07") == {"sprout": 1, "seed": 1})
    check("plants by stage is empty with no habits",
          plants_by_stage([], {}, "2026-11-07") == {})


def test_habits_by_category():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-07"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-07"),
        new_habit("Revise notes", "Study", 30, "✍️", "#FFE5A3", "2026-11-07"),
    ]
    check("habits by category returns both Study habits",
          [h["name"] for h in habits_by_category(habits, "Study")]
          == ["Study — DSA", "Revise notes"])
    check("habits by category with no match is empty",
          habits_by_category(habits, "Health") == [])
    check("habits by category on an empty list is empty",
          habits_by_category([], "Study") == [])


def test_garden_percent_done():
    habits = [
        new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-07"),
        new_habit("Read a book", "Books", 30, "📖", "#F9A8D4", "2026-11-07"),
    ]
    logs = {}
    check("percent done is 0 with nothing done",
          garden_summary(habits, logs, "2026-11-07")["percent_done"] == 0)
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    check("percent done is 50 with one of two done",
          garden_summary(habits, logs, "2026-11-07")["percent_done"] == 50)
    check("percent done is 0 with no plants",
          garden_summary([], {}, "2026-11-07")["percent_done"] == 0)



def test_total_minutes_this_week():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-06", 20)
    log_minutes(logs, habits[0]["id"], "2026-10-30", 99)
    check("total minutes this week sums the last 7 days",
          total_minutes_this_week(logs, habits, "2026-11-07") == 65)
    check("total minutes this week is 0 with no logs",
          total_minutes_this_week({}, habits, "2026-11-07") == 0)
    check("total minutes this week is 0 with no habits",
          total_minutes_this_week(logs, [], "2026-11-07") == 0)


def test_days_done_this_week():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-06", "2026-11-07"):
        set_done(logs, habit["id"], day, True)
    check("three non-consecutive days count as 3",
          days_done_this_week(logs, habit, "2026-11-07") == 3)
    check("days done is 0 with no logs",
          days_done_this_week({}, habit, "2026-11-07") == 0)
    check("days done is 0 outside the window",
          days_done_this_week(logs, habit, "2026-11-20") == 0)


def test_days_done_last_7_days():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-06", "2026-11-07"):
        set_done(logs, habit["id"], day, True)
    check("three non-consecutive days count as 3",
          days_done_last_7_days(logs, habit, "2026-11-07") == 3)
    check("days done is 0 with no logs",
          days_done_last_7_days({}, habit, "2026-11-07") == 0)
    check("days done is 0 outside the window",
          days_done_last_7_days(logs, habit, "2026-11-20") == 0)


def test_first_done_date():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-06", True)
    set_done(logs, habit["id"], "2026-11-04", True)
    set_done(logs, habit["id"], "2026-11-07", True)
    check("first done date is the earliest done day",
          first_done_date(logs, habit) == "2026-11-04")
    check("never done has no first date",
          first_done_date({}, habit) == "")
    check("a ticked day counts even without minutes",
          first_done_date(logs, habit) != "")


def test_total_minutes_last_30_days():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[0]["id"], "2026-10-20", 30)
    log_minutes(logs, habits[0]["id"], "2026-10-08", 99)
    check("last 30 days sums the 30-day window",
          total_minutes_last_30_days(logs, habits, "2026-11-07") == 75)
    check("last 30 days is 0 with no logs",
          total_minutes_last_30_days({}, habits, "2026-11-07") == 0)
    check("last 30 days is 0 with no habits",
          total_minutes_last_30_days(logs, [], "2026-11-07") == 0)


def test_total_minutes_in_range():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-06", 20)
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-09", 10)
    check("range total adds both days in the range",
          total_minutes_in_range(logs, habits, "2026-11-06",
                                 "2026-11-07") == 65)
    check("range total skips days outside the range",
          total_minutes_in_range(logs, habits, "2026-11-06",
                                 "2026-11-06") == 20)
    check("a reversed range is 0",
          total_minutes_in_range(logs, habits, "2026-11-09",
                                 "2026-11-06") == 0)
    check("an empty log range is 0",
          total_minutes_in_range({}, habits, "2026-11-06",
                                 "2026-11-07") == 0)


def test_best_day_by_minutes():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-06", 20)
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-09", 10)
    best = best_day_by_minutes(logs, habits, date(2026, 11, 9))
    check("best day by minutes is 2026-11-07",
          best == {"date": "2026-11-07", "minutes": 45})
    check("no minutes logged means no best day",
          best_day_by_minutes({}, habits, date(2026, 11, 9)) is None)
    log_minutes(logs, habits[0]["id"], "2026-11-09", 35)
    check("a tie goes to the most recent day",
          best_day_by_minutes(logs, habits, date(2026, 11, 9))["date"]
          == "2026-11-09")


def test_total_minutes_yesterday():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-06", 20)
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    check("total minutes yesterday reads the day before",
          total_minutes_yesterday(logs, habits, "2026-11-07") == 20)
    check("total minutes yesterday is 0 with no logs",
          total_minutes_yesterday({}, habits, "2026-11-07") == 0)
    check("total minutes yesterday is 0 with no habits",
          total_minutes_yesterday(logs, [], "2026-11-07") == 0)


def test_total_plants():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05"),
              new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-05")]
    check("total plants counts the habits", total_plants(habits) == 2)
    check("total plants is 0 with no habits", total_plants([]) == 0)
    check("total plants is 0 with None", total_plants(None) == 0)


def test_count_by_category():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-07"),
              new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07"),
              new_habit("Revise", "Study", 30, "✍️", "#FFE5A3", "2026-11-07")]
    check("count by category groups Study and Books",
          count_by_category(habits) == {"Study": 2, "Books": 1})
    check("count by category is empty with no habits",
          count_by_category([]) == {})
    check("count by category is empty with None",
          count_by_category(None) == {})


def test_count_by_effort():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-07"),
              new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07"),
              new_habit("Revise", "Study", 30, "✍️", "#FFE5A3", "2026-11-07")]
    habits[0]["effort"] = "Hard"
    habits[1]["effort"] = "Easy"
    habits[2]["effort"] = "Hard"
    check("count by effort groups Hard and Easy",
          count_by_effort(habits) == {"Hard": 2, "Easy": 1})
    check("a missing effort counts as Medium",
          count_by_effort([new_habit("Walk", "Health", 0, "🚶", "#BDE0FE",
                                     "2026-11-07")]) == {"Medium": 1})
    check("count by effort is empty with no habits",
          count_by_effort([]) == {})


def test_newest_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-06")
    check("the newest habit is the latest created date",
          newest_habit([h1, h2, h3]) is h2)
    check("no habits means no newest habit",
          newest_habit([]) is None)
    check("a habit with no date never wins",
          newest_habit([{"name": "Mystery"}, h1]) is h1)


def test_oldest_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-06")
    check("the oldest habit is the earliest created date",
          oldest_habit([h1, h2, h3]) is h1)
    check("no habits means no oldest habit",
          oldest_habit([]) is None)
    check("a habit with no date counts as the oldest",
          oldest_habit([h1, {"name": "Mystery"}])["name"] == "Mystery")


def test_habits_with_target():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-07")
    h3 = new_habit("Walk", "Health", 30, "🚶", "#BDE0FE", "2026-11-06")
    check("habits with a target keep creation order",
          habits_with_target([h1, h2, h3]) == [h1, h3])
    check("no targets means an empty list",
          habits_with_target([h2]) == [])
    check("no habits means an empty list",
          habits_with_target([]) == [])


def test_habits_without_target():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-07")
    h3 = new_habit("Walk", "Health", 30, "🚶", "#BDE0FE", "2026-11-06")
    check("habits without a target keep creation order",
          habits_without_target([h1, h2, h3]) == [h2])
    check("every habit with a target means an empty list",
          habits_without_target([h1, h3]) == [])
    check("no habits means an empty list",
          habits_without_target([]) == [])


def test_count_archived():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    archive_habit([h1, h2], h2["id"])
    check("one archived habit counts as 1",
          count_archived([h1, h2]) == 1)
    check("no archived habits count as 0",
          count_archived([h1]) == 0)
    check("no habits count as 0",
          count_archived([]) == 0)


def test_count_active_habits():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    check("two active habits count as 2",
          count_active_habits([h1, h2]) == 2)
    archive_habit([h1, h2], h2["id"])
    check("one archived habit leaves 1 active",
          count_active_habits([h1, h2]) == 1)
    check("no habits count as 0",
          count_active_habits([]) == 0)


def test_habit_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    check("habit names keep creation order",
          habit_names([h1, h2]) == ["Study", "Read"])
    check("one habit gives one name",
          habit_names([h2]) == ["Read"])
    check("no habits means an empty list",
          habit_names([]) == [])


def test_total_target_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-06")
    check("target minutes add up across habits",
          total_target_minutes([h1, h2, h3]) == 90)
    check("no targets means 0 minutes",
          total_target_minutes([h3]) == 0)
    check("no habits means 0 minutes",
          total_target_minutes([]) == 0)


def test_minutes_for_habit_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-03", 20)
    log_minutes(logs, h1["id"], "2026-11-10", 45)
    log_minutes(logs, h1["id"], "2026-10-31", 99)
    check("minutes in the month add up",
          minutes_for_habit_this_month(logs, h1, 2026, 11) == 65)
    check("minutes outside the month do not count",
          minutes_for_habit_this_month(logs, h1, 2026, 10) == 99)
    check("no logs in the month is 0",
          minutes_for_habit_this_month({}, h1, 2026, 11) == 0)


def test_days_done_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    set_done(logs, h1["id"], "2026-11-03")
    set_done(logs, h1["id"], "2026-11-10")
    set_done(logs, h1["id"], "2026-11-11")
    set_done(logs, h1["id"], "2026-10-31")
    check("three done days in the month count as 3",
          days_done_this_month(logs, h1, 2026, 11) == 3)
    check("a done day outside the month does not count",
          days_done_this_month(logs, h1, 2026, 10) == 1)
    check("no done days in the month is 0",
          days_done_this_month({}, h1, 2026, 11) == 0)


def test_total_minutes_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-14", 30)
    log_minutes(logs, h1["id"], "2026-11-01", 20)
    log_minutes(logs, h1["id"], "2026-10-31", 99)
    check("last 14 days sum the 14-day window",
          total_minutes_last_14_days(logs, [h1], "2026-11-14") == 50)
    check("a day 14 days back is outside the window",
          total_minutes_last_14_days(logs, [h1], "2026-11-15") == 30)
    check("no logs in the window is 0",
          total_minutes_last_14_days({}, [h1], "2026-11-14") == 0)


def test_total_minutes_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-14", 30)
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-07", 99)
    check("last 7 days sum the 7-day window",
          total_minutes_last_7_days(logs, [h1], "2026-11-14") == 50)
    check("a day 7 days back is outside the window",
          total_minutes_last_7_days(logs, [h1], "2026-11-15") == 30)
    check("no logs in the window is 0",
          total_minutes_last_7_days({}, [h1], "2026-11-14") == 0)


def test_minutes_for_habit_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-14", 30)
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-07", 99)
    check("last 7 days sum the 7-day window",
          minutes_for_habit_last_7_days(logs, h1, "2026-11-14") == 50)
    check("a day 7 days back is outside the window",
          minutes_for_habit_last_7_days(logs, h1, "2026-11-15") == 30)
    check("no logs in the window is 0",
          minutes_for_habit_last_7_days({}, h1, "2026-11-14") == 0)


def test_best_day_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 40)
    log_minutes(logs, h1["id"], "2026-11-12", 70)
    log_minutes(logs, h1["id"], "2026-10-31", 999)
    check("the best day is the one with the most minutes",
          best_day_this_month(logs, [h1], 2026, 11) == ("2026-11-12", 70))
    check("no minutes logged in the month is empty",
          best_day_this_month({}, [h1], 2026, 11) == ("", 0))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-05", 40)
    log_minutes(logs2, h1["id"], "2026-11-12", 40)
    check("equal days pick the most recent one",
          best_day_this_month(logs2, [h1], 2026, 11) == ("2026-11-12", 40))


def test_best_day_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-05")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-10", 40)
    log_minutes(logs, h1["id"], "2026-11-12", 70)
    log_minutes(logs, h1["id"], "2026-11-07", 999)
    check("the best day is the one with the most minutes",
          best_day_last_7_days(logs, [h1], "2026-11-14") == ("2026-11-12", 70))
    check("no minutes logged in the window is empty",
          best_day_last_7_days({}, [h1], "2026-11-14") == ("", 0))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-10", 40)
    log_minutes(logs2, h1["id"], "2026-11-12", 40)
    check("equal days pick the most recent one",
          best_day_last_7_days(logs2, [h1], "2026-11-14") == ("2026-11-12", 40))


def test_stage_progress():
    check("stage progress is 0 at a fresh seed", stage_progress(0) == 0.0)
    check("stage progress is 0 at the start of sprout",
          stage_progress(1) == 0.0)
    check("stage progress is halfway through growing",
          stage_progress(3) == 0.5)
    check("stage progress is 1 in full bloom", stage_progress(7) == 1.0)
    check("stage progress stays 1 past a week", stage_progress(10) == 1.0)


def test_clone_habit():
    habits = []
    habit = new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF",
                      "2026-11-07")
    add_habit(habits, habit)
    copy = clone_habit(habits, habit["id"])
    check("clone is a different habit",
          copy is not None and copy["id"] != habit["id"])
    check("clone name has (copy)",
          copy["name"] == "Study — DSA (copy)")
    check("clone keeps category", copy["category"] == "Study")
    check("clone keeps target", copy["target_minutes"] == 60)
    check("clone keeps icon and colour",
          copy["icon"] == "📚" and copy["colour"] == "#A5D8FF")
    check("clone is added to the list", len(habits) == 2)
    check("clone is not archived", copy["archived"] is False)
    check("cloning a missing habit is None",
          clone_habit(habits, "nope") is None)


def test_effort_level():
    habit = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-07")
    check("new habit defaults to Medium effort",
          habit["effort"] == "Medium")
    hard = new_habit("Run", "Health", 0, "🏃", "#BDE0FE", "2026-11-07",
                     "Hard")
    check("new habit keeps Hard effort", hard["effort"] == "Hard")
    weird = new_habit("Nap", "Health", 0, "😴", "#BDE0FE", "2026-11-07",
                      "Impossible")
    check("unknown effort falls back to Medium",
          weird["effort"] == "Medium")
    check("validate_effort passes Easy", validate_effort("Easy") == "Easy")
    check("validate_effort rejects junk",
          validate_effort("extreme") == "Medium")
    habits = [habit]
    edit_habit(habits, habit["id"], effort="Easy")
    check("edit changes effort", habit["effort"] == "Easy")
    edit_habit(habits, habit["id"], effort="nope")
    check("edit rejects bad effort", habit["effort"] == "Medium")


def test_habit_age_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-07")
    check("age on the planted day is 0",
          habit_age_days(habit, "2026-11-07") == 0)
    check("age counts days",
          habit_age_days(habit, "2026-11-17") == 10)
    check("age never goes negative",
          habit_age_days(habit, "2026-11-01") == 0)
    check("missing created_date is 0",
          habit_age_days({}, "2026-11-17") == 0)
    check("bad created_date is 0",
          habit_age_days({"created_date": "soon"}, "2026-11-17") == 0)


def test_habit_ids():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    check("ids in creation order", habit_ids([a, b]) == [a["id"], b["id"]])
    check("no habits give no ids", habit_ids([]) == [])
    check("a missing id is empty", habit_ids([{"name": "No id"}]) == [""])


def test_habits_with_icon():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    c = new_habit("Revise", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    check("finds habits with the icon",
          habits_with_icon([a, b, c], "📚") == [a, c])
    check("an unused icon finds none", habits_with_icon([a, b], "🏃") == [])
    check("no habits find none", habits_with_icon([], "📚") == [])


def test_archived_habit_names():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01")
    archive_habit([a, b], b["id"])
    check("names the archived habit",
          archived_habit_names([a, b]) == ["Water"])
    check("none archived gives no names", archived_habit_names([a]) == [])
    check("no habits give no names", archived_habit_names([]) == [])


def test_longest_habit_name():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    b = new_habit("Read a book every night", "Books", 0, "📖", "#FFC6FF",
                  "2026-11-01")
    check("longest name wins",
          longest_habit_name([a, b]) == "Read a book every night")
    check("a tie keeps the first habit",
          longest_habit_name([a, a]) == "Study")
    check("no habits give an empty name", longest_habit_name([]) == "")


def test_minutes_for_habit_yesterday():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, a["id"], "2026-11-09", 45)
    check("minutes from yesterday",
          minutes_for_habit_yesterday(logs, a, "2026-11-10") == 45)
    check("today does not count as yesterday",
          minutes_for_habit_yesterday(logs, a, "2026-11-09") == 0)
    check("no logs give 0",
          minutes_for_habit_yesterday({}, a, "2026-11-10") == 0)


def test_days_done_last_14_days():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, a["id"], "2026-11-01", True)
    set_done(logs, a["id"], "2026-11-10", True)
    check("two done days in the window",
          days_done_last_14_days(logs, a, "2026-11-10") == 2)
    check("a done day outside the window does not count",
          days_done_last_14_days(logs, a, "2026-11-09") == 1)
    check("no logs give 0",
          days_done_last_14_days({}, a, "2026-11-10") == 0)


def test_minutes_for_habit_last_14_days():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, a["id"], "2026-11-01", 30)
    log_minutes(logs, a["id"], "2026-11-10", 45)
    check("sums the last 14 days",
          minutes_for_habit_last_14_days(logs, a, "2026-11-10") == 75)
    check("minutes outside the window do not count",
          minutes_for_habit_last_14_days(logs, a, "2026-11-09") == 30)
    check("no logs give 0",
          minutes_for_habit_last_14_days({}, a, "2026-11-10") == 0)


def test_is_done_yesterday():
    a = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, a["id"], "2026-11-09", True)
    check("done yesterday", is_done_yesterday(logs, a, "2026-11-10") is True)
    check("not done yesterday",
          is_done_yesterday(logs, a, "2026-11-09") is False)
    check("no logs give False",
          is_done_yesterday({}, a, "2026-11-10") is False)


def test_shortest_habit_name():
    habits = [new_habit("Study DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01"),
              new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")]
    check("the shortest name is found",
          shortest_habit_name(habits) == "Read")
    check("a tie goes to the first habit in creation order",
          shortest_habit_name([new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01"),
                               new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")]) == "Read")
    check("no habits means no name",
          shortest_habit_name([]) == "")


def test_archived_habit_ids():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    habits = [h1, h2]
    archive_habit(habits, h2["id"])
    check("the archived habit id is listed",
          archived_habit_ids(habits) == [h2["id"]])
    check("an active habit id is not listed",
          archived_habit_ids([h1]) == [])
    check("no habits means no ids",
          archived_habit_ids([]) == [])


def test_days_done_last_30_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-10-20", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-10-10", True)
    check("counts done days in the last 30 days",
          days_done_last_30_days(logs, habit, "2026-11-09") == 3)
    check("a day 20 days back counts in 30 days but not in 14",
          days_done_last_14_days(logs, habit, "2026-11-09") == 2)
    check("no done days means 0",
          days_done_last_30_days({}, habit, "2026-11-09") == 0)


def test_minutes_for_habit_last_30_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-10-20", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-10-10", 10)
    check("sums the minutes of the last 30 days",
          minutes_for_habit_last_30_days(logs, habit, "2026-11-09") == 50)
    check("a day 20 days back counts in 30 days but not in 14",
          minutes_for_habit_last_14_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_30_days({}, habit, "2026-11-09") == 0)


def test_done_count_yesterday():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h2["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    check("counts the habits done yesterday",
          done_count_yesterday(logs, [h1, h2], "2026-11-09") == 2)
    check("today's ticks do not count as yesterday",
          done_count_yesterday(logs, [h1, h2], "2026-11-08") == 0)
    check("no done habits yesterday means 0",
          done_count_yesterday({}, [h1, h2], "2026-11-09") == 0)


def test_best_day_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-10-20", 40)
    log_minutes(logs, h1["id"], "2026-10-09", 50)
    check("the best day in the last 30 days is found",
          best_day_last_30_days(logs, [h1], "2026-11-09")
          == ("2026-10-20", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_30_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_30_days({}, [h1], "2026-11-09") == ("", 0))


def test_active_habit_names():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    habits = [h1, h2]
    archive_habit(habits, h2["id"])
    check("the active habit name is listed",
          active_habit_names(habits) == ["Study"])
    check("an archived habit name is not listed",
          active_habit_names([h2]) == [])
    check("no habits means no names",
          active_habit_names([]) == [])


def test_habit_names_sorted():
    habits = [new_habit("Study DSA", "Study", 60, "📚", "#A5D8FF", "2026-11-01"),
              new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")]
    check("names come back sorted alphabetically",
          habit_names_sorted(habits) == ["Read", "Study DSA"])
    check("a single name sorts to itself",
          habit_names_sorted(habits[:1]) == ["Study DSA"])
    check("no habits means no names",
          habit_names_sorted([]) == [])


def test_is_done_today():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-09", True)
    check("a habit done on the date is done today",
          is_done_today(logs, habit, "2026-11-09") is True)
    check("a habit not done on the date is not done today",
          is_done_today(logs, habit, "2026-11-08") is False)
    check("no logs means not done today",
          is_done_today({}, habit, "2026-11-09") is False)


def test_done_count_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-08", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-11-02", True)
    check("counts the done ticks of the last 7 days",
          done_count_last_7_days(logs, [h1, h2], "2026-11-09") == 3)
    check("a tick 7 days back counts when the window ends a day earlier",
          done_count_last_7_days(logs, [h1, h2], "2026-11-08") == 2)
    check("no done ticks means 0",
          done_count_last_7_days({}, [h1, h2], "2026-11-09") == 0)


def test_done_count_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h1["id"], "2026-11-24", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    set_done(logs, h1["id"], "2026-11-22", True)
    check("counts the done ticks of the calendar week",
          done_count_this_week(logs, [h1, h2], "2026-11-28") == 3)
    check("a tick from the previous Sunday does not count",
          done_count_this_week(logs, [h1, h2], "2026-11-23") == 1)
    check("no done ticks this week means 0",
          done_count_this_week({}, [h1, h2], "2026-11-28") == 0)


def test_minutes_this_week_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h1["id"], "2026-11-22", 10)
    check("sums the minutes of the calendar week",
          minutes_this_week_for_habit(logs, h1, "2026-11-28") == 50)
    check("only Monday's minutes count on a Monday",
          minutes_this_week_for_habit(logs, h1, "2026-11-23") == 30)
    check("no minutes this week means 0",
          minutes_this_week_for_habit({}, h1, "2026-11-28") == 0)


def test_best_day_this_week():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 40)
    log_minutes(logs, h1["id"], "2026-11-28", 40)
    log_minutes(logs, h1["id"], "2026-11-22", 99)
    check("the best day of the week is found",
          best_day_this_week(logs, [h1], "2026-11-28")
          == ("2026-11-28", 40))
    check("a tie goes to the most recent day",
          best_day_this_week(logs, [h1], "2026-11-25")
          == ("2026-11-25", 40))
    check("nothing logged this week means an empty best day",
          best_day_this_week({}, [h1], "2026-11-28") == ("", 0))


def test_done_count_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-31", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    set_done(logs, h1["id"], "2026-08-29", True)
    check("counts the done ticks of the last 90 days",
          done_count_last_90_days(logs, [h1, h2], "2026-11-28") == 2)
    check("a tick 90 days back is outside the window",
          done_count_last_90_days(logs, [h1, h2], "2026-11-27") == 1)
    check("no done ticks means 0",
          done_count_last_90_days({}, [h1, h2], "2026-11-28") == 0)


def test_minutes_last_90_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-08-31", 30)
    log_minutes(logs, h1["id"], "2026-11-28", 20)
    log_minutes(logs, h1["id"], "2026-08-29", 15)
    check("sums the minutes of the last 90 days",
          minutes_last_90_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("minutes 90 days back are outside the window",
          minutes_last_90_days_for_habit(logs, h1, "2026-11-27") == 30)
    check("no minutes in the window means 0",
          minutes_last_90_days_for_habit({}, h1, "2026-11-28") == 0)


def test_is_done_this_week():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-25", True)
    check("a tick mid-week means done this week",
          is_done_this_week(logs, habit, "2026-11-28") is True)
    logs2 = {}
    set_done(logs2, habit["id"], "2026-11-22", True)
    check("a tick from last Sunday does not count",
          is_done_this_week(logs2, habit, "2026-11-28") is False)
    check("no logs means not done this week",
          is_done_this_week({}, habit, "2026-11-28") is False)


def test_done_count_this_month_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-10-09", True)
    check("counts the habit's done ticks in the month",
          done_count_this_month_for_habit(logs, habit, 2026, 11) == 2)
    check("a tick from another month does not count",
          done_count_this_month_for_habit(logs, habit, 2026, 10) == 1)
    check("no done ticks in the month means 0",
          done_count_this_month_for_habit({}, habit, 2026, 11) == 0)


def test_minutes_this_month_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 30)
    log_minutes(logs, h1["id"], "2026-11-09", 20)
    log_minutes(logs, h1["id"], "2026-10-09", 10)
    check("sums the habit's minutes in the month",
          minutes_this_month_for_habit(logs, h1, 2026, 11) == 50)
    check("minutes from another month do not count",
          minutes_this_month_for_habit(logs, h1, 2026, 10) == 10)
    check("no minutes in the month means 0",
          minutes_this_month_for_habit({}, h1, 2026, 11) == 0)


def test_most_minutes_day_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 40)
    log_minutes(logs, h1["id"], "2026-11-20", 40)
    log_minutes(logs, h1["id"], "2026-10-12", 99)
    check("the most-minutes day of the month is found, ties to the latest",
          most_minutes_day_this_month(logs, [h1], 2026, 11)
          == ("2026-11-20", 40))
    check("minutes from another month count for that month",
          most_minutes_day_this_month(logs, [h1], 2026, 10)
          == ("2026-10-12", 99))
    check("nothing logged in the month means an empty best day",
          most_minutes_day_this_month({}, [h1], 2026, 11) == ("", 0))


def test_done_count_last_30_days_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-10-30", True)
    set_done(logs, habit["id"], "2026-11-28", True)
    set_done(logs, habit["id"], "2026-09-30", True)
    check("counts the done ticks of the last 30 days",
          done_count_last_30_days_for_habit(logs, habit, "2026-11-28") == 2)
    check("a tick 30 days back is outside the window",
          done_count_last_30_days_for_habit(logs, habit, "2026-11-27") == 1)
    check("no done ticks in the window means 0",
          done_count_last_30_days_for_habit({}, habit, "2026-11-28") == 0)


def test_minutes_last_30_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-10-30", 30)
    log_minutes(logs, h1["id"], "2026-11-28", 20)
    log_minutes(logs, h1["id"], "2026-09-30", 15)
    check("sums the minutes of the last 30 days",
          minutes_last_30_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("minutes 30 days back are outside the window",
          minutes_last_30_days_for_habit(logs, h1, "2026-11-27") == 30)
    check("no minutes in the window means 0",
          minutes_last_30_days_for_habit({}, h1, "2026-11-28") == 0)


def test_is_done_this_month():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-25", True)
    check("a tick mid-month means done this month",
          is_done_this_month(logs, habit, 2026, 11) is True)
    logs2 = {}
    set_done(logs2, habit["id"], "2026-10-22", True)
    check("a tick from last month does not count",
          is_done_this_month(logs2, habit, 2026, 11) is False)
    check("no logs means not done this month",
          is_done_this_month({}, habit, 2026, 11) is False)


def test_done_count_this_year_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2025-01-09", True)
    check("counts the habit's done ticks in the year",
          done_count_this_year_for_habit(logs, habit, 2026) == 2)
    check("a tick from another year does not count",
          done_count_this_year_for_habit(logs, habit, 2025) == 1)
    check("no done ticks in the year means 0",
          done_count_this_year_for_habit({}, habit, 2026) == 0)


def test_minutes_this_year_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 30)
    log_minutes(logs, h1["id"], "2026-11-09", 20)
    log_minutes(logs, h1["id"], "2025-10-09", 10)
    check("sums the habit's minutes in the year",
          minutes_this_year_for_habit(logs, h1, 2026) == 50)
    check("minutes from another year do not count",
          minutes_this_year_for_habit(logs, h1, 2025) == 10)
    check("no minutes in the year means 0",
          minutes_this_year_for_habit({}, h1, 2026) == 0)


def test_most_minutes_day_this_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 40)
    log_minutes(logs, h1["id"], "2026-11-20", 40)
    log_minutes(logs, h1["id"], "2025-10-12", 99)
    check("the most-minutes day of the year is found, ties to the latest",
          most_minutes_day_this_year(logs, [h1], 2026)
          == ("2026-11-20", 40))
    check("minutes from another year count for that year",
          most_minutes_day_this_year(logs, [h1], 2025)
          == ("2025-10-12", 99))
    check("nothing logged in the year means an empty best day",
          most_minutes_day_this_year({}, [h1], 2026) == ("", 0))


def test_done_count_last_14_days_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-15", True)
    set_done(logs, habit["id"], "2026-11-28", True)
    set_done(logs, habit["id"], "2026-11-13", True)
    check("counts the done ticks of the last 14 days",
          done_count_last_14_days_for_habit(logs, habit, "2026-11-28") == 2)
    check("a tick 14 days back is outside the window",
          done_count_last_14_days_for_habit(logs, habit, "2026-11-27") == 1)
    check("no done ticks in the window means 0",
          done_count_last_14_days_for_habit({}, habit, "2026-11-28") == 0)


def test_minutes_last_14_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-15", 30)
    log_minutes(logs, h1["id"], "2026-11-28", 20)
    log_minutes(logs, h1["id"], "2026-11-13", 15)
    check("sums the minutes of the last 14 days",
          minutes_last_14_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("minutes 14 days back are outside the window",
          minutes_last_14_days_for_habit(logs, h1, "2026-11-27") == 30)
    check("no minutes in the window means 0",
          minutes_last_14_days_for_habit({}, h1, "2026-11-28") == 0)


def test_is_done_this_year():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-25", True)
    check("a tick this year means done this year",
          is_done_this_year(logs, habit, 2026) is True)
    logs2 = {}
    set_done(logs2, habit["id"], "2025-10-22", True)
    check("a tick from last year does not count",
          is_done_this_year(logs2, habit, 2026) is False)
    check("no logs means not done this year",
          is_done_this_year({}, habit, 2026) is False)


def test_minutes_last_7_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    log_minutes(logs, h1["id"], "2026-11-21", 99)
    check("sums the minutes of the last 7 days",
          minutes_last_7_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("a day 7 days back is inside the window",
          minutes_last_7_days_for_habit(logs, h1, "2026-11-27") == 149)
    check("no minutes in the window means 0",
          minutes_last_7_days_for_habit({}, h1, "2026-11-28") == 0)


def test_done_count_last_60_days_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-15", True)
    set_done(logs, habit["id"], "2026-11-28", True)
    set_done(logs, habit["id"], "2026-09-29", True)
    check("counts the done ticks of the last 60 days",
          done_count_last_60_days_for_habit(logs, habit, "2026-11-28") == 2)
    check("a tick 60 days back is inside its own window",
          done_count_last_60_days_for_habit(logs, habit, "2026-09-29") == 1)
    check("a tick 61 days back is outside the window",
          done_count_last_60_days_for_habit(logs, habit, "2026-09-28") == 0)
    check("no done ticks in the window means 0",
          done_count_last_60_days_for_habit({}, habit, "2026-11-28") == 0)


def test_done_count_last_90_days_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-15", True)
    set_done(logs, habit["id"], "2026-11-28", True)
    set_done(logs, habit["id"], "2026-08-30", True)
    check("counts the done ticks of the last 90 days",
          done_count_last_90_days_for_habit(logs, habit, "2026-11-28") == 2)
    check("a tick 90 days back is inside its own window",
          done_count_last_90_days_for_habit(logs, habit, "2026-08-30") == 1)
    check("no done ticks in the window means 0",
          done_count_last_90_days_for_habit({}, habit, "2026-11-28") == 0)


def test_done_count_last_120_days_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-15", True)
    set_done(logs, habit["id"], "2026-11-28", True)
    set_done(logs, habit["id"], "2026-08-01", True)
    check("counts the done ticks of the last 120 days",
          done_count_last_120_days_for_habit(logs, habit, "2026-11-28") == 3)
    check("a tick 120 days back is inside its own window",
          done_count_last_120_days_for_habit(logs, habit, "2026-08-01") == 1)
    check("no done ticks in the window means 0",
          done_count_last_120_days_for_habit({}, habit, "2026-11-28") == 0)


def test_minutes_last_120_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-08-01", 30)
    log_minutes(logs, h1["id"], "2026-11-28", 20)
    log_minutes(logs, h1["id"], "2026-07-31", 15)
    check("sums the minutes of the last 120 days",
          minutes_last_120_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("minutes 120 days back are inside their own window",
          minutes_last_120_days_for_habit(logs, h1, "2026-07-31") == 15)
    check("no minutes in the window means 0",
          minutes_last_120_days_for_habit({}, h1, "2026-11-28") == 0)


def test_done_count_last_180_days_for_habit():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-15", True)
    set_done(logs, habit["id"], "2026-11-28", True)
    set_done(logs, habit["id"], "2026-06-15", True)
    set_done(logs, habit["id"], "2026-05-31", True)
    check("counts the done ticks of the last 180 days",
          done_count_last_180_days_for_habit(logs, habit, "2026-11-28") == 3)
    check("a tick at the window's end counts for its own window",
          done_count_last_180_days_for_habit(logs, habit, "2026-05-31") == 1)
    check("no done ticks in the window means 0",
          done_count_last_180_days_for_habit({}, habit, "2026-11-28") == 0)


def test_minutes_last_180_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-06-15", 30)
    log_minutes(logs, h1["id"], "2026-11-28", 20)
    log_minutes(logs, h1["id"], "2026-05-31", 15)
    check("sums the minutes of the last 180 days",
          minutes_last_180_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("minutes 180 days back are inside their own window",
          minutes_last_180_days_for_habit(logs, h1, "2026-05-31") == 15)
    check("no minutes in the window means 0",
          minutes_last_180_days_for_habit({}, h1, "2026-11-28") == 0)


def test_minutes_last_60_days_for_habit():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-15", 30)
    log_minutes(logs, h1["id"], "2026-11-28", 20)
    log_minutes(logs, h1["id"], "2026-09-29", 15)
    check("sums the minutes of the last 60 days",
          minutes_last_60_days_for_habit(logs, h1, "2026-11-28") == 50)
    check("minutes 60 days back are inside their own window",
          minutes_last_60_days_for_habit(logs, h1, "2026-09-29") == 15)
    check("minutes 61 days back are outside the window",
          minutes_last_60_days_for_habit(logs, h1, "2026-09-28") == 0)
    check("no minutes in the window means 0",
          minutes_last_60_days_for_habit({}, h1, "2026-11-28") == 0)


def test_best_day_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-10-20", 40)
    log_minutes(logs, h1["id"], "2026-09-09", 50)
    check("the best day in the last 60 days is found",
          best_day_last_60_days(logs, [h1], "2026-11-09")
          == ("2026-10-20", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_60_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_60_days({}, [h1], "2026-11-09") == ("", 0))


def test_best_day_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-10-20", 40)
    log_minutes(logs, h1["id"], "2026-08-10", 50)
    check("the best day in the last 90 days is found",
          best_day_last_90_days(logs, [h1], "2026-11-09")
          == ("2026-10-20", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_90_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_90_days({}, [h1], "2026-11-09") == ("", 0))


def test_minutes_for_habit_last_60_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-09-09", 10)
    check("sums the minutes of the last 60 days",
          minutes_for_habit_last_60_days(logs, habit, "2026-11-09") == 50)
    check("a day 40 days back counts in 60 days but not in 30",
          minutes_for_habit_last_30_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_60_days({}, habit, "2026-11-09") == 0)


def test_minutes_for_habit_last_90_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-08-25", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-08-10", 10)
    check("sums the minutes of the last 90 days",
          minutes_for_habit_last_90_days(logs, habit, "2026-11-09") == 50)
    check("a day 76 days back counts in 90 days but not in 60",
          minutes_for_habit_last_60_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_90_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_90_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-08-10", True)
    check("counts done days in the last 90 days",
          days_done_last_90_days(logs, habit, "2026-11-09") == 3)
    check("a day 40 days back counts in 90 days but not in 30",
          days_done_last_30_days(logs, habit, "2026-11-09") == 2)
    check("no done days means 0",
          days_done_last_90_days({}, habit, "2026-11-09") == 0)


def test_best_day_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-08-15", 40)
    log_minutes(logs, h1["id"], "2026-07-01", 50)
    check("the best day in the last 120 days is found",
          best_day_last_120_days(logs, [h1], "2026-11-09")
          == ("2026-08-15", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_120_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_120_days({}, [h1], "2026-11-09") == ("", 0))


def test_best_day_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-06-15", 40)
    log_minutes(logs, h1["id"], "2026-05-01", 50)
    check("the best day in the last 180 days is found",
          best_day_last_180_days(logs, [h1], "2026-11-09")
          == ("2026-06-15", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_180_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_180_days({}, [h1], "2026-11-09") == ("", 0))


def test_best_day_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2025-12-15", 40)
    log_minutes(logs, h1["id"], "2025-11-01", 50)
    check("the best day in the last 365 days is found",
          best_day_last_365_days(logs, [h1], "2026-11-09")
          == ("2025-12-15", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_365_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_365_days({}, [h1], "2026-11-09") == ("", 0))


def test_minutes_for_habit_last_120_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-07-15", 10)
    check("sums the minutes of the last 120 days",
          minutes_for_habit_last_120_days(logs, habit, "2026-11-09") == 60)
    check("a day 40 days back counts in 120 days but not in 30",
          minutes_for_habit_last_30_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_120_days({}, habit, "2026-11-09") == 0)


def test_minutes_for_habit_last_180_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-06-15", 10)
    check("sums the minutes of the last 180 days",
          minutes_for_habit_last_180_days(logs, habit, "2026-11-09") == 60)
    check("a day 147 days back counts in 180 days but not in 120",
          minutes_for_habit_last_120_days(logs, habit, "2026-11-09") == 50)
    check("no minutes means 0",
          minutes_for_habit_last_180_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_60_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-09-10", True)
    check("counts done days in the last 60 days",
          days_done_last_60_days(logs, habit, "2026-11-09") == 3)
    check("a day 40 days back counts in 60 days but not in 30",
          days_done_last_30_days(logs, habit, "2026-11-09") == 2)
    check("no done days means 0",
          days_done_last_60_days({}, habit, "2026-11-09") == 0)


def test_best_day_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-10-25", 40)
    log_minutes(logs, h1["id"], "2026-10-01", 50)
    check("the best day in the last 21 days is found",
          best_day_last_21_days(logs, [h1], "2026-11-09")
          == ("2026-10-25", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_21_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_21_days({}, [h1], "2026-11-09") == ("", 0))


def test_best_day_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-10-01", 40)
    log_minutes(logs, h1["id"], "2026-09-01", 50)
    check("the best day in the last 45 days is found",
          best_day_last_45_days(logs, [h1], "2026-11-09")
          == ("2026-10-01", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_45_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_45_days({}, [h1], "2026-11-09") == ("", 0))


def test_minutes_for_habit_last_45_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-08-15", 10)
    check("sums the minutes of the last 45 days",
          minutes_for_habit_last_45_days(logs, habit, "2026-11-09") == 50)
    check("a day 40 days back counts in 45 days but not in 30",
          minutes_for_habit_last_30_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_45_days({}, habit, "2026-11-09") == 0)


def test_minutes_for_habit_last_365_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2025-12-15", 10)
    check("sums the minutes of the last 365 days",
          minutes_for_habit_last_365_days(logs, habit, "2026-11-09") == 60)
    check("a day last December counts in 365 days but not in 120",
          minutes_for_habit_last_120_days(logs, habit, "2026-11-09") == 50)
    check("no minutes means 0",
          minutes_for_habit_last_365_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_120_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-07-01", True)
    check("counts done days in the last 120 days",
          days_done_last_120_days(logs, habit, "2026-11-09") == 3)
    check("a day 40 days back counts in 120 days but not in 30",
          days_done_last_30_days(logs, habit, "2026-11-09") == 2)
    check("no done days means 0",
          days_done_last_120_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_45_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-09-20", True)
    check("counts done days in the last 45 days",
          days_done_last_45_days(logs, habit, "2026-11-09") == 3)
    check("a day 40 days back counts in 45 days but not in 30",
          days_done_last_30_days(logs, habit, "2026-11-09") == 2)
    check("no done days means 0",
          days_done_last_45_days({}, habit, "2026-11-09") == 0)


def test_best_day_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-09-15", 40)
    log_minutes(logs, h1["id"], "2026-08-01", 50)
    check("the best day in the last 75 days is found",
          best_day_last_75_days(logs, [h1], "2026-11-09")
          == ("2026-09-15", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_75_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_75_days({}, [h1], "2026-11-09") == ("", 0))


def test_best_day_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-11-01", 40)
    log_minutes(logs, h1["id"], "2026-10-20", 50)
    check("the best day in the last 14 days is found",
          best_day_last_14_days(logs, [h1], "2026-11-09")
          == ("2026-11-01", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_14_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_14_days({}, [h1], "2026-11-09") == ("", 0))


def test_minutes_for_habit_last_75_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-08-15", 10)
    check("sums the minutes of the last 75 days",
          minutes_for_habit_last_75_days(logs, habit, "2026-11-09") == 50)
    check("a day 40 days back counts in 75 days but not in 30",
          minutes_for_habit_last_30_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_75_days({}, habit, "2026-11-09") == 0)


def test_minutes_for_habit_last_240_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-04-15", 10)
    check("sums the minutes of the last 240 days",
          minutes_for_habit_last_240_days(logs, habit, "2026-11-09") == 60)
    check("a day last April counts in 240 days but not in 120",
          minutes_for_habit_last_120_days(logs, habit, "2026-11-09") == 50)
    check("no minutes means 0",
          minutes_for_habit_last_240_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_75_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-08-20", True)
    check("counts done days in the last 75 days",
          days_done_last_75_days(logs, habit, "2026-11-09") == 3)
    check("a day 40 days back counts in 75 days but not in 30",
          days_done_last_30_days(logs, habit, "2026-11-09") == 2)
    check("no done days means 0",
          days_done_last_75_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_180_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-06-15", True)
    check("counts done days in the last 180 days",
          days_done_last_180_days(logs, habit, "2026-11-09") == 4)
    check("a day in June counts in 180 days but not in 90",
          days_done_last_90_days(logs, habit, "2026-11-09") == 3)
    check("no done days means 0",
          days_done_last_180_days({}, habit, "2026-11-09") == 0)


def test_best_day_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-09-15", 40)
    log_minutes(logs, h1["id"], "2026-03-01", 50)
    check("the best day in the last 240 days is found",
          best_day_last_240_days(logs, [h1], "2026-11-09")
          == ("2026-09-15", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_240_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_240_days({}, [h1], "2026-11-09") == ("", 0))


def test_best_day_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h1["id"], "2026-09-15", 40)
    log_minutes(logs, h1["id"], "2026-06-01", 50)
    check("the best day in the last 150 days is found",
          best_day_last_150_days(logs, [h1], "2026-11-09")
          == ("2026-09-15", 40))
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-08", 25)
    log_minutes(logs2, h1["id"], "2026-11-09", 25)
    check("a tie goes to the most recent day",
          best_day_last_150_days(logs2, [h1], "2026-11-09")
          == ("2026-11-09", 25))
    check("nothing logged means an empty best day",
          best_day_last_150_days({}, [h1], "2026-11-09") == ("", 0))


def test_minutes_for_habit_last_150_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-09-30", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-06-20", 10)
    check("sums the minutes of the last 150 days",
          minutes_for_habit_last_150_days(logs, habit, "2026-11-09") == 60)
    check("a day in June counts in 150 days but not in 120",
          minutes_for_habit_last_120_days(logs, habit, "2026-11-09") == 50)
    check("no minutes means 0",
          minutes_for_habit_last_150_days({}, habit, "2026-11-09") == 0)


def test_minutes_for_habit_last_300_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-01-15", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-04-15", 10)
    check("sums the minutes of the last 300 days",
          minutes_for_habit_last_300_days(logs, habit, "2026-11-09") == 60)
    check("a day last April counts in 300 days but not in 120",
          minutes_for_habit_last_120_days(logs, habit, "2026-11-09") == 30)
    check("no minutes means 0",
          minutes_for_habit_last_300_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_240_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-06-15", True)
    check("counts done days in the last 240 days",
          days_done_last_240_days(logs, habit, "2026-11-09") == 4)
    check("a day in June counts in 240 days but not in 90",
          days_done_last_90_days(logs, habit, "2026-11-09") == 3)
    check("no done days means 0",
          days_done_last_240_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_365_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    set_done(logs, habit["id"], "2026-01-20", True)
    check("counts done days in the last 365 days",
          days_done_last_365_days(logs, habit, "2026-11-09") == 4)
    check("a day in January counts in 365 days but not in 180",
          days_done_last_180_days(logs, habit, "2026-11-09") == 3)
    check("no done days means 0",
          days_done_last_365_days({}, habit, "2026-11-09") == 0)


def test_best_day_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-02-01", 50)
    check("the best day of the last 300 days is found",
          best_day_last_300_days(logs, [h1, h2], "2026-11-09")
          == ("2026-02-01", 50))
    check("a window before every log is empty",
          best_day_last_300_days(logs, [h1, h2], "2026-01-01")
          == ("", 0))
    check("no logs means an empty pair",
          best_day_last_300_days({}, [h1, h2], "2026-11-09")
          == ("", 0))


def test_minutes_for_habit_last_21_days():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, habit["id"], "2026-11-08", 20)
    log_minutes(logs, habit["id"], "2026-11-09", 30)
    log_minutes(logs, habit["id"], "2026-10-18", 40)
    check("sums the habit minutes of the last 21 days",
          minutes_for_habit_last_21_days(logs, habit, "2026-11-09") == 50)
    check("an earlier window end sums fewer minutes",
          minutes_for_habit_last_21_days(logs, habit, "2026-11-08") == 20)
    check("no minutes in the window means 0",
          minutes_for_habit_last_21_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_150_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-01-20", True)
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    check("counts done days in the last 150 days",
          days_done_last_150_days(logs, habit, "2026-11-09") == 3)
    check("an earlier window end counts fewer days",
          days_done_last_150_days(logs, habit, "2026-11-08") == 2)
    check("no done days means 0",
          days_done_last_150_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_300_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-01-20", True)
    set_done(logs, habit["id"], "2026-09-30", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    check("counts done days in the last 300 days",
          days_done_last_300_days(logs, habit, "2026-11-09") == 4)
    check("an earlier window end counts fewer days",
          days_done_last_300_days(logs, habit, "2026-11-08") == 3)
    check("no done days means 0",
          days_done_last_300_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_21_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-10-18", True)
    set_done(logs, habit["id"], "2026-10-25", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    check("counts done days in the last 21 days",
          days_done_last_21_days(logs, habit, "2026-11-09") == 3)
    check("an earlier window end counts fewer days",
          days_done_last_21_days(logs, habit, "2026-11-08") == 2)
    check("no done days means 0",
          days_done_last_21_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_28_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-10-18", True)
    set_done(logs, habit["id"], "2026-10-25", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    check("counts done days in the last 28 days", days_done_last_28_days(logs, habit, "2026-11-09") == 4)
    check("an earlier window end counts fewer days", days_done_last_28_days(logs, habit, "2026-11-08") == 3)
    check("no done days means 0", days_done_last_28_days({}, habit, "2026-11-09") == 0)


def test_days_done_last_35_days():
    habit = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-10-18", True)
    set_done(logs, habit["id"], "2026-10-25", True)
    set_done(logs, habit["id"], "2026-11-08", True)
    set_done(logs, habit["id"], "2026-11-09", True)
    check("counts done days in the last 35 days", days_done_last_35_days(logs, habit, "2026-11-09") == 4)
    check("an earlier window end counts fewer days", days_done_last_35_days(logs, habit, "2026-11-08") == 3)
    check("no done days means 0", days_done_last_35_days({}, habit, "2026-11-09") == 0)


if __name__ == "__main__":
    test_add_edit_delete_habit()
    test_tick_and_minutes()
    test_streak_and_summary()
    test_garden_stages()
    test_garden_counts_text()
    test_empty_store_and_seed()
    test_empty_garden_message()
    test_total_minutes_today()
    test_next_habit_to_water()
    test_archive_habit()
    test_garden_percent_done()
    test_done_count_today()
    test_plants_by_stage()
    test_habits_by_category()
    test_total_minutes_this_week()
    test_total_minutes_yesterday()
    test_total_minutes_last_30_days()
    test_days_done_this_week()
    test_days_done_last_7_days()
    test_first_done_date()
    test_total_minutes_in_range()
    test_best_day_by_minutes()
    test_total_plants()
    test_count_by_category()
    test_count_by_effort()
    test_newest_habit()
    test_oldest_habit()
    test_habits_with_target()
    test_habits_without_target()
    test_count_archived()
    test_count_active_habits()
    test_habit_names()
    test_total_target_minutes()
    test_minutes_for_habit_this_month()
    test_days_done_this_month()
    test_total_minutes_last_14_days()
    test_total_minutes_last_7_days()
    test_minutes_for_habit_last_7_days()
    test_best_day_this_month()
    test_best_day_last_7_days()
    test_stage_progress()
    test_clone_habit()
    test_effort_level()
    test_habit_age_days()
    test_habit_ids()
    test_habits_with_icon()
    test_archived_habit_names()
    test_longest_habit_name()
    test_minutes_for_habit_yesterday()
    test_days_done_last_14_days()
    test_minutes_for_habit_last_14_days()
    test_is_done_yesterday()
    test_shortest_habit_name()
    test_archived_habit_ids()
    test_days_done_last_30_days()
    test_minutes_for_habit_last_30_days()
    test_done_count_yesterday()
    test_best_day_last_30_days()
    test_active_habit_names()
    test_habit_names_sorted()
    test_is_done_today()
    test_done_count_last_7_days()
    test_done_count_this_week()
    test_minutes_this_week_for_habit()
    test_best_day_this_week()
    test_done_count_last_90_days()
    test_minutes_last_90_days_for_habit()
    test_is_done_this_week()
    test_done_count_last_120_days_for_habit()
    test_minutes_last_120_days_for_habit()
    test_done_count_last_180_days_for_habit()
    test_minutes_last_180_days_for_habit()
    test_done_count_this_month_for_habit()
    test_minutes_this_month_for_habit()
    test_most_minutes_day_this_month()
    test_done_count_last_30_days_for_habit()
    test_minutes_last_30_days_for_habit()
    test_is_done_this_month()
    test_done_count_this_year_for_habit()
    test_minutes_this_year_for_habit()
    test_most_minutes_day_this_year()
    test_done_count_last_14_days_for_habit()
    test_minutes_last_14_days_for_habit()
    test_is_done_this_year()
    test_minutes_last_7_days_for_habit()
    test_done_count_last_60_days_for_habit()
    test_done_count_last_90_days_for_habit()
    test_minutes_last_60_days_for_habit()
    test_best_day_last_60_days()
    test_best_day_last_90_days()
    test_minutes_for_habit_last_60_days()
    test_minutes_for_habit_last_90_days()
    test_days_done_last_90_days()
    test_best_day_last_120_days()
    test_best_day_last_180_days()
    test_best_day_last_365_days()
    test_minutes_for_habit_last_120_days()
    test_minutes_for_habit_last_180_days()
    test_days_done_last_60_days()
    test_best_day_last_21_days()
    test_best_day_last_45_days()
    test_minutes_for_habit_last_45_days()
    test_minutes_for_habit_last_365_days()
    test_days_done_last_120_days()
    test_days_done_last_45_days()
    test_best_day_last_75_days()
    test_best_day_last_14_days()
    test_minutes_for_habit_last_75_days()
    test_minutes_for_habit_last_240_days()
    test_days_done_last_75_days()
    test_days_done_last_180_days()
    test_best_day_last_240_days()
    test_best_day_last_150_days()
    test_minutes_for_habit_last_150_days()
    test_minutes_for_habit_last_300_days()
    test_days_done_last_240_days()
    test_days_done_last_365_days()
    test_best_day_last_300_days()
    test_minutes_for_habit_last_21_days()
    test_days_done_last_150_days()
    test_days_done_last_300_days()
    test_days_done_last_21_days()
    test_days_done_last_28_days()
    test_days_done_last_35_days()
    print(f"{PASSED} tests passed")

