"""Plain-script tests for app.categories (pytest is not installed here).

Run:  python3 tests/test_categories.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import new_habit  # noqa: E402
from app.tracker import set_done, log_minutes  # noqa: E402
from app.categories import best_category, category_summary, legend_categories, total_minutes_by_category, categories_used, count_categories, best_category_minutes, worst_category, best_category_by_done_rate, category_with_lowest_done_rate, count_categories_with_done, category_with_highest_done_rate, count_categories_with_minutes, category_names_by_minutes, category_with_most_minutes, category_with_most_done, category_names_by_done_rate, category_with_lowest_minutes, category_with_lowest_done, category_with_most_done_last_30_days, category_with_most_minutes_last_30_days, category_with_most_done_last_60_days, category_with_most_minutes_last_60_days, category_with_lowest_done_last_30_days, category_with_lowest_minutes_last_30_days, category_with_most_done_last_90_days, category_with_most_minutes_last_90_days, category_with_lowest_done_last_60_days, category_with_most_done_last_120_days, category_with_most_minutes_last_120_days, category_with_lowest_minutes_last_60_days, category_with_most_done_last_150_days, category_with_most_minutes_last_150_days, category_with_most_done_last_180_days, category_with_most_minutes_last_180_days, category_with_lowest_done_last_90_days, category_with_lowest_minutes_last_90_days, category_with_lowest_done_last_120_days, category_with_lowest_minutes_last_120_days, category_with_most_done_last_240_days, category_with_most_minutes_last_240_days, category_with_most_done_last_300_days, category_with_most_minutes_last_300_days, category_with_most_done_last_365_days, category_with_most_minutes_last_365_days, category_with_lowest_done_last_150_days, category_with_lowest_minutes_last_150_days, category_with_lowest_done_last_180_days, category_with_lowest_minutes_last_180_days, category_with_lowest_done_last_240_days, category_with_lowest_minutes_last_240_days, category_with_lowest_done_last_300_days, category_with_lowest_minutes_last_300_days, category_with_most_done_last_28_days, category_with_most_minutes_last_28_days, category_with_lowest_done_last_28_days, category_with_lowest_minutes_last_28_days, category_with_most_done_last_100_days, category_with_lowest_minutes_last_100_days, category_with_most_done_last_35_days, category_with_most_minutes_last_35_days, category_with_lowest_done_last_35_days, category_with_lowest_minutes_last_35_days, category_with_most_done_last_200_days, category_with_lowest_minutes_last_200_days  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def _habits():
    return [
        new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01"),
        new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01"),
        new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01"),
    ]


def test_category_summary():
    habits = _habits()
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    summary = category_summary(logs, habits, "2026-11-07")
    check("study is 100%", summary["Study"]["percent"] == 100)
    check("study minutes is 45", summary["Study"]["minutes"] == 45)
    check("books is 0%", summary["Books"]["percent"] == 0)
    check("empty habits gives empty summary", category_summary({}, [], "2026-11-07") == {})


def test_best_category():
    habits = _habits()
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    check("best category is Study",
          best_category(logs, habits, "2026-11-07")["category"] == "Study")
    check("no habits gives no best category",
          best_category({}, [], "2026-11-07") is None)


def test_total_minutes_by_category():
    habits = _habits()
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    log_minutes(logs, habits[1]["id"], "2026-11-07", 20)
    minutes = total_minutes_by_category(logs, habits, "2026-11-07")
    check("study minutes is 45", minutes["Study"] == 45)
    check("books minutes is 20", minutes["Books"] == 20)
    check("health minutes is 0", minutes["Health"] == 0)


def test_legend_categories():
    habits = [new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01"),
              new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01"),
              new_habit("Revise", "Study", 0, "✍️", "#FFE5A3", "2026-11-01")]
    check("legend lists each present category once",
          legend_categories(habits) == ["Study", "Books"])
    check("legend is empty with no habits",
          legend_categories([]) == [])


def test_categories_used():
    habits = [
        new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01"),
        new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01"),
        new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01"),
    ]
    check("lists the used categories sorted",
          categories_used(habits) == ["Books", "Health", "Study"])
    check("a repeated category is listed once",
          categories_used(habits[:1] + habits[:1]) == ["Study"])
    check("no habits means no categories",
          categories_used([]) == [])


def test_count_categories():
    habits = [
        new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01"),
        new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01"),
        new_habit("Water", "Health", 0, "💧", "#BDE0FE", "2026-11-01"),
    ]
    check("counts three distinct categories",
          count_categories(habits) == 3)
    check("two habits in one category count once",
          count_categories(habits[:1] + habits[:1]) == 1)
    check("no habits means no categories",
          count_categories([]) == 0)


def test_best_category_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    check("the best category's minutes are read",
          best_category_minutes(logs, [h1, h2], "2026-11-09") == 30)
    check("no habits means 0 minutes",
          best_category_minutes(logs, [], "2026-11-09") == 0)
    logs2 = {}
    set_done(logs2, h1["id"], "2026-11-09", True)
    check("a best category with no minutes reads 0",
          best_category_minutes(logs2, [h1], "2026-11-09") == 0)


def test_worst_category():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    check("the category with the lowest percent done is worst",
          worst_category(logs, [h1, h2], "2026-11-09")["category"] == "Books")
    check("no habits means no worst category",
          worst_category(logs, [], "2026-11-09") is None)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-09", 30)
    check("a tie at 0 percent breaks by fewest minutes",
          worst_category(logs2, [h1, h2], "2026-11-09")["category"] == "Books")


def test_best_category_by_done_rate():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0, 2, 4]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-24", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("a tie on percent breaks by most minutes",
          best_category_by_done_rate(logs, [h1, h2], "2026-11-28")
          ["category"] == "Study")
    check("no habits means no best category",
          best_category_by_done_rate(logs, [], "2026-11-28") is None)
    logs2 = {}
    check("a category with no done ticks still has a rate of 0",
          best_category_by_done_rate(logs2, [h2], "2026-11-28")
          == {"category": "Books", "total": 6, "done": 0,
              "minutes": 0, "percent": 0})


def test_category_with_lowest_done_rate():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0, 2, 4]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-24", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("a tie on percent breaks by fewest minutes",
          category_with_lowest_done_rate(logs, [h1, h2], "2026-11-28")
          ["category"] == "Books")
    check("no habits means no lowest category",
          category_with_lowest_done_rate(logs, [], "2026-11-28") is None)
    logs2 = {}
    check("a category with no done ticks still has a rate of 0",
          category_with_lowest_done_rate(logs2, [h2], "2026-11-28")
          == {"category": "Books", "total": 6, "done": 0,
              "minutes": 0, "percent": 0})


def test_count_categories_with_done():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0, 2, 4]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-23", True)
    check("two categories with a done tick count 2",
          count_categories_with_done(logs, [h1, h2], "2026-11-28") == 2)
    logs2 = {}
    set_done(logs2, h1["id"], "2026-11-23", True)
    check("one category with a done tick counts 1",
          count_categories_with_done(logs2, [h1, h2], "2026-11-28") == 1)
    check("no done tick counts 0",
          count_categories_with_done({}, [h1, h2], "2026-11-28") == 0)
    check("no habits counts 0",
          count_categories_with_done(logs, [], "2026-11-28") == 0)


def test_category_with_highest_done_rate():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0, 2, 4]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-24", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("a tie on percent breaks by most minutes",
          category_with_highest_done_rate(logs, [h1, h2], "2026-11-28")
          ["category"] == "Study")
    check("no habits means no highest category",
          category_with_highest_done_rate(logs, [], "2026-11-28") is None)
    logs2 = {}
    for day in ("2026-11-23", "2026-11-24", "2026-11-25", "2026-11-26",
                "2026-11-27", "2026-11-28"):
        set_done(logs2, h2["id"], day, True)
    check("a category done every day has a rate of 100",
          category_with_highest_done_rate(logs2, [h2], "2026-11-28")
          == {"category": "Books", "total": 6, "done": 6,
              "minutes": 0, "percent": 100})


def test_count_categories_with_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("two categories with minutes count 2",
          count_categories_with_minutes(logs, [h1, h2], "2026-11-28") == 2)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-23", 30)
    check("one category with minutes counts 1",
          count_categories_with_minutes(logs2, [h1, h2], "2026-11-28") == 1)
    check("no minutes logged counts 0",
          count_categories_with_minutes({}, [h1, h2], "2026-11-28") == 0)


def test_category_names_by_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    log_minutes(logs, h3["id"], "2026-11-23", 30)
    check("names sort by minutes, most first, ties by name",
          category_names_by_minutes(logs, [h1, h2, h3], "2026-11-23")
          == ["Health", "Study", "Books"])
    check("no habits means no names",
          category_names_by_minutes(logs, [], "2026-11-23") == [])
    check("a date with no minutes lists the categories by name",
          category_names_by_minutes({}, [h1, h2, h3], "2026-11-23")
          == ["Books", "Health", "Study"])


def test_category_with_most_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [0]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("the category with the most minutes is found",
          category_with_most_minutes(logs, [h1, h2], "2026-11-28")
          == {"category": "Study", "total": 1, "done": 1,
              "minutes": 30, "percent": 100})
    check("no habits means no top category",
          category_with_most_minutes(logs, [], "2026-11-28") is None)
    check("no minutes logged still names a category",
          category_with_most_minutes({}, [h1, h2], "2026-11-28")
          ["category"] == "Study")


def test_category_with_most_done():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [0, 1]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-24", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("the category with the most done ticks is found",
          category_with_most_done(logs, [h1, h2], "2026-11-28")
          == {"category": "Books", "total": 2, "done": 2,
              "minutes": 10, "percent": 100})
    check("no habits means no top category",
          category_with_most_done(logs, [], "2026-11-28") is None)
    check("no done ticks still names a category",
          category_with_most_done({}, [h1, h2], "2026-11-28")
          ["category"] == "Study")


def test_category_names_by_done_rate():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [0, 1]
    h3["days"] = [0]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-23", True)
    check("names sort by done rate, best first",
          category_names_by_done_rate(logs, [h1, h2, h3], "2026-11-28")
          == ["Study", "Books", "Health"])
    check("no habits means no names",
          category_names_by_done_rate(logs, [], "2026-11-28") == [])
    logs2 = {}
    set_done(logs2, h1["id"], "2026-11-23", True)
    set_done(logs2, h2["id"], "2026-11-23", True)
    set_done(logs2, h2["id"], "2026-11-24", True)
    check("a tie on rate breaks by name",
          category_names_by_done_rate(logs2, [h1, h2], "2026-11-28")
          == ["Books", "Study"])


def test_category_with_lowest_minutes():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [0]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("the category with the fewest minutes is found",
          category_with_lowest_minutes(logs, [h1, h2], "2026-11-28")
          == {"category": "Books", "total": 1, "done": 1,
              "minutes": 10, "percent": 100})
    check("no habits means no lowest category",
          category_with_lowest_minutes(logs, [], "2026-11-28") is None)
    check("no minutes logged still names a category",
          category_with_lowest_minutes({}, [h1, h2], "2026-11-28")
          ["category"] == "Books")


def test_category_with_lowest_done():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    h1["days"] = [0]
    h2["days"] = [0, 1]
    logs = {}
    set_done(logs, h1["id"], "2026-11-23", True)
    log_minutes(logs, h1["id"], "2026-11-23", 30)
    set_done(logs, h2["id"], "2026-11-23", True)
    set_done(logs, h2["id"], "2026-11-24", True)
    log_minutes(logs, h2["id"], "2026-11-23", 10)
    check("the category with the fewest done ticks is found",
          category_with_lowest_done(logs, [h1, h2], "2026-11-28")
          == {"category": "Study", "total": 1, "done": 1,
              "minutes": 30, "percent": 100})
    check("no habits means no lowest category",
          category_with_lowest_done(logs, [], "2026-11-28") is None)
    check("no done ticks still names a category",
          category_with_lowest_done({}, [h1, h2], "2026-11-28")
          ["category"] == "Books")


def test_category_with_most_done_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 30 days is found",
          category_with_most_done_last_30_days(logs, [h1, h2], "2026-11-28")
          == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_30_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no done ticks in the window means an empty pair",
          category_with_most_done_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_minutes_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 30 days is found",
          category_with_most_minutes_last_30_days(logs, [h1, h2],
                                                  "2026-11-28")
          == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_30_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no minutes in the window means an empty pair",
          category_with_most_minutes_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_done_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 60 days is found",
          category_with_most_done_last_60_days(logs, [h1, h2], "2026-11-28")
          == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_60_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no done ticks in the window means an empty pair",
          category_with_most_done_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_minutes_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 60 days is found",
          category_with_most_minutes_last_60_days(logs, [h1, h2],
                                                  "2026-11-28")
          == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_60_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no minutes in the window means an empty pair",
          category_with_most_minutes_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_lowest_done_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the fewest done ticks in 30 days is found",
          category_with_lowest_done_last_30_days(logs, [h1, h2],
                                                 "2026-11-28")
          == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_30_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no done ticks in the window means an empty pair",
          category_with_lowest_done_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_lowest_minutes_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the fewest minutes in 30 days is found",
          category_with_lowest_minutes_last_30_days(logs, [h1, h2], "2026-11-28")
          == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_30_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no minutes in the window means an empty pair",
          category_with_lowest_minutes_last_30_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_done_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 90 days is found",
          category_with_most_done_last_90_days(logs, [h1, h2], "2026-11-28")
          == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_90_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no done ticks in the window means an empty pair",
          category_with_most_done_last_90_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_minutes_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 90 days is found",
          category_with_most_minutes_last_90_days(logs, [h1, h2], "2026-11-28")
          == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_90_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no minutes in the window means an empty pair",
          category_with_most_minutes_last_90_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_lowest_done_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the fewest done ticks in 60 days is found",
          category_with_lowest_done_last_60_days(logs, [h1, h2], "2026-11-28")
          == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_60_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no done ticks in the window means an empty pair",
          category_with_lowest_done_last_60_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_done_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 120 days is found",
          category_with_most_done_last_120_days(logs, [h1, h2], "2026-11-28")
          == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_120_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no done ticks in the window means an empty pair",
          category_with_most_done_last_120_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_most_minutes_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 120 days is found",
          category_with_most_minutes_last_120_days(logs, [h1, h2], "2026-11-28")
          == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_120_days(logs, [], "2026-11-28")
          == ("", 0))
    check("no minutes in the window means an empty pair",
          category_with_most_minutes_last_120_days({}, [h1, h2], "2026-11-28")
          == ("", 0))


def test_category_with_lowest_minutes_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 60 days is found",
          category_with_lowest_minutes_last_60_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_60_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_60_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 150 days is found",
          category_with_most_done_last_150_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_done_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 150 days is found",
          category_with_most_minutes_last_150_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_minutes_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 180 days is found",
          category_with_most_done_last_180_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_180_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_done_last_180_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 180 days is found",
          category_with_most_minutes_last_180_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_180_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_minutes_last_180_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 90 days is found",
          category_with_lowest_done_last_90_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_90_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_done_last_90_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 90 days is found",
          category_with_lowest_minutes_last_90_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_90_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_90_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 120 days is found",
          category_with_lowest_done_last_120_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_120_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_done_last_120_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 120 days is found",
          category_with_lowest_minutes_last_120_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_120_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_120_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 240 days is found",
          category_with_most_done_last_240_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_240_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_done_last_240_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 240 days is found",
          category_with_most_minutes_last_240_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_240_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_minutes_last_240_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 300 days is found",
          category_with_most_done_last_300_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_done_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 300 days is found",
          category_with_most_minutes_last_300_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_minutes_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 365 days is found",
          category_with_most_done_last_365_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair",
          category_with_most_done_last_365_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_done_last_365_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 365 days is found",
          category_with_most_minutes_last_365_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair",
          category_with_most_minutes_last_365_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_most_minutes_last_365_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 150 days is found",
          category_with_lowest_done_last_150_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_done_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 150 days is found",
          category_with_lowest_minutes_last_150_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_150_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_150_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 180 days is found",
          category_with_lowest_done_last_180_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_180_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_done_last_180_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 180 days is found",
          category_with_lowest_minutes_last_180_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_180_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_180_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 240 days is found",
          category_with_lowest_done_last_240_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_240_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_done_last_240_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 240 days is found",
          category_with_lowest_minutes_last_240_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_240_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_240_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 300 days is found",
          category_with_lowest_done_last_300_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair",
          category_with_lowest_done_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_done_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 300 days is found",
          category_with_lowest_minutes_last_300_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair",
          category_with_lowest_minutes_last_300_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair",
          category_with_lowest_minutes_last_300_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 28 days is found", category_with_most_done_last_28_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", category_with_most_done_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_most_done_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 28 days is found", category_with_most_minutes_last_28_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair", category_with_most_minutes_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_most_minutes_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 28 days is found", category_with_lowest_done_last_28_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair", category_with_lowest_done_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_lowest_done_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 28 days is found", category_with_lowest_minutes_last_28_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", category_with_lowest_minutes_last_28_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_lowest_minutes_last_28_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 100 days is found", category_with_most_done_last_100_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", category_with_most_done_last_100_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_most_done_last_100_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 100 days is found", category_with_lowest_minutes_last_100_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", category_with_lowest_minutes_last_100_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_lowest_minutes_last_100_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 35 days is found", category_with_most_done_last_35_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", category_with_most_done_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_most_done_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_minutes_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most minutes in 35 days is found", category_with_most_minutes_last_35_days(logs, [h1, h2], "2026-11-28") == ("Books", 50))
    check("no habits means an empty pair", category_with_most_minutes_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_most_minutes_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_done_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest done ticks in 35 days is found", category_with_lowest_done_last_35_days(logs, [h1, h2], "2026-11-28") == ("Books", 1))
    check("no habits means an empty pair", category_with_lowest_done_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_lowest_done_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 35 days is found", category_with_lowest_minutes_last_35_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", category_with_lowest_minutes_last_35_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_lowest_minutes_last_35_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_most_done_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the most done ticks in 200 days is found", category_with_most_done_last_200_days(logs, [h1, h2], "2026-11-28") == ("Study", 2))
    check("no habits means an empty pair", category_with_most_done_last_200_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_most_done_last_200_days({}, [h1, h2], "2026-11-28") == ("", 0))


def test_category_with_lowest_minutes_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-27", True)
    set_done(logs, h1["id"], "2026-11-28", True)
    set_done(logs, h2["id"], "2026-11-28", True)
    log_minutes(logs, h1["id"], "2026-11-28", 30)
    log_minutes(logs, h2["id"], "2026-11-28", 50)
    check("the category with the lowest minutes in 200 days is found", category_with_lowest_minutes_last_200_days(logs, [h1, h2], "2026-11-28") == ("Study", 30))
    check("no habits means an empty pair", category_with_lowest_minutes_last_200_days(logs, [], "2026-11-28") == ("", 0))
    check("nothing in the window means an empty pair", category_with_lowest_minutes_last_200_days({}, [h1, h2], "2026-11-28") == ("", 0))


if __name__ == "__main__":
    test_category_summary()
    test_best_category()
    test_total_minutes_by_category()
    test_legend_categories()
    test_categories_used()
    test_count_categories()
    test_best_category_minutes()
    test_worst_category()
    test_best_category_by_done_rate()
    test_category_with_lowest_done_rate()
    test_count_categories_with_done()
    test_category_with_highest_done_rate()
    test_count_categories_with_minutes()
    test_category_names_by_minutes()
    test_category_with_most_minutes()
    test_category_with_most_done()
    test_category_names_by_done_rate()
    test_category_with_lowest_minutes()
    test_category_with_lowest_done()
    test_category_with_most_done_last_30_days()
    test_category_with_most_minutes_last_30_days()
    test_category_with_most_done_last_60_days()
    test_category_with_most_minutes_last_60_days()
    test_category_with_lowest_done_last_30_days()
    test_category_with_lowest_minutes_last_30_days()
    test_category_with_most_done_last_90_days()
    test_category_with_most_minutes_last_90_days()
    test_category_with_lowest_done_last_60_days()
    test_category_with_most_done_last_120_days()
    test_category_with_most_minutes_last_120_days()
    test_category_with_lowest_minutes_last_60_days()
    test_category_with_most_done_last_150_days()
    test_category_with_most_minutes_last_150_days()
    test_category_with_most_done_last_180_days()
    test_category_with_most_minutes_last_180_days()
    test_category_with_lowest_done_last_90_days()
    test_category_with_lowest_minutes_last_90_days()
    test_category_with_lowest_done_last_120_days()
    test_category_with_lowest_minutes_last_120_days()
    test_category_with_most_done_last_240_days()
    test_category_with_most_minutes_last_240_days()
    test_category_with_most_done_last_300_days()
    test_category_with_most_minutes_last_300_days()
    test_category_with_most_done_last_365_days()
    test_category_with_most_minutes_last_365_days()
    test_category_with_lowest_done_last_150_days()
    test_category_with_lowest_minutes_last_150_days()
    test_category_with_lowest_done_last_180_days()
    test_category_with_lowest_minutes_last_180_days()
    test_category_with_lowest_done_last_240_days()
    test_category_with_lowest_minutes_last_240_days()
    test_category_with_lowest_done_last_300_days()
    test_category_with_lowest_minutes_last_300_days()
    test_category_with_most_done_last_28_days()
    test_category_with_most_minutes_last_28_days()
    test_category_with_lowest_done_last_28_days()
    test_category_with_lowest_minutes_last_28_days()
    test_category_with_most_done_last_100_days()
    test_category_with_lowest_minutes_last_100_days()
    test_category_with_most_done_last_35_days()
    test_category_with_most_minutes_last_35_days()
    test_category_with_lowest_done_last_35_days()
    test_category_with_lowest_minutes_last_35_days()
    test_category_with_most_done_last_200_days()
    test_category_with_lowest_minutes_last_200_days()
    print(f"{PASSED} tests passed")
