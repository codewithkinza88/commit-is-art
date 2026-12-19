"""Plain-script tests for app.monthly (pytest is not installed here).

Run:  python3 tests/test_monthly.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.habits import new_habit  # noqa: E402
from app.tracker import set_done, log_minutes  # noqa: E402
from app.monthly import (average_minutes_on_logged_days,  # noqa: E402
                         average_minutes_per_day,                      busiest_weekday,
                         days_logged_this_month, days_with_no_minutes,
                         longest_day_minutes, minutes_for_weekday,
                         monthly_summary, perfect_day_dates,
                         quietest_weekday, best_day_minutes,
                         best_day_date_str, total_minutes_this_month,
                         average_percent_this_month,
                         perfect_days_this_month, month_done_rate,
                         average_minutes_this_month,
                         total_done_this_month,
                         best_day_in_month,
                         total_minutes_in_month,
                          total_done_this_year,
                          best_day_this_year,
                          total_done_in_month,
                          total_minutes_this_year,
                          average_minutes_per_day_this_month,
                          average_minutes_per_day_last_30_days,
                          average_minutes_per_day_last_30_days,
                          average_minutes_per_day_last_7_days,
                          average_minutes_per_day_last_7_days,
                          average_minutes_per_day_last_14_days,
                          average_minutes_per_day_last_60_days,
                          total_done_last_30_days,
                          total_minutes_last_60_days,
                          total_minutes_last_90_days,
                          total_done_last_60_days,
                          total_done_last_90_days,
                          total_done_last_120_days,
                          total_minutes_last_120_days,
                          total_done_last_180_days,
    total_minutes_last_365_days,
    total_done_last_365_days,
    average_minutes_per_day_last_120_days,
    average_minutes_per_day_last_365_days,
    total_done_last_14_days,
    total_done_last_21_days,
    total_done_last_45_days,
    total_minutes_last_21_days,
    total_minutes_last_45_days,
    total_done_last_75_days,
    total_minutes_last_75_days,
    total_minutes_last_150_days,
    total_done_last_150_days,
    average_minutes_per_day_last_90_days,
    total_done_last_240_days,
    total_done_last_300_days,
    total_minutes_last_240_days,
    total_minutes_last_300_days,
    average_minutes_per_day_last_150_days,
    average_minutes_per_day_last_180_days,
    average_minutes_per_day_last_240_days,
    average_minutes_per_day_last_300_days,
    total_done_last_28_days,
    total_minutes_last_28_days,
    average_minutes_per_day_last_28_days,
    total_done_last_100_days,
    total_minutes_last_100_days,
    average_minutes_per_day_last_100_days,
    total_done_last_35_days,
    total_minutes_last_35_days,
    average_minutes_per_day_last_35_days,
    total_done_last_200_days,
    total_minutes_last_200_days,
    average_minutes_per_day_last_200_days)

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def test_monthly_november():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-07", True)
    log_minutes(logs, habits[0]["id"], "2026-11-07", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    check("november has 30 days", month["days_in_month"] == 30)
    check("monthly total minutes is 45", month["total_minutes"] == 45)
    check("monthly perfect days is 1", month["perfect_days"] == 1)
    check("monthly best day is 2026-11-07",
          month["best_day_date"] == "2026-11-07")
    check("minutes by weekday puts 45 on Saturday",
          month["minutes_by_weekday"]["Sat"] == 45)
    check("minutes by weekday is zero on Monday",
          month["minutes_by_weekday"]["Mon"] == 0)
    check("minutes by weekday adds up to the total",
          sum(month["minutes_by_weekday"].values()) == month["total_minutes"])


def test_monthly_february_leap_year():
    month = monthly_summary({}, [], 2024, 2)
    check("feb 2024 has 29 days", month["days_in_month"] == 29)
    check("empty month total is 0", month["total_minutes"] == 0)
    check("empty month average is 0%", month["average_percent"] == 0)
    check("empty month perfect days is 0", month["perfect_days"] == 0)


def test_monthly_empty_habits():
    month = monthly_summary({}, [], 2026, 11)
    check("empty habits best day is first day",
          month["best_day_date"] == "2026-11-01")


def test_busiest_weekday():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)  # Monday
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)  # Wednesday
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)  # Thursday
    month = monthly_summary(logs, habits, 2026, 11)
    check("busiest weekday is Wednesday (tie goes earliest)",
          busiest_weekday(month) == "Wed")
    check("empty month has no busiest weekday",
          busiest_weekday(monthly_summary({}, [], 2026, 11)) is None)
    check("no summary has no busiest weekday",
          busiest_weekday({}) is None)


def test_quietest_weekday():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)  # Monday
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)  # Wednesday
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)  # Thursday
    month = monthly_summary(logs, habits, 2026, 11)
    check("quietest weekday is Tuesday (0 minutes, earliest)",
          quietest_weekday(month) == "Tue")
    check("empty month has no quietest weekday",
          quietest_weekday(monthly_summary({}, [], 2026, 11)) is None)
    check("no summary has no quietest weekday",
          quietest_weekday({}) is None)


def test_average_minutes_on_logged_days():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    # 120 minutes over the 3 logged days = 40 per logged day.
    check("average on logged days is 40 for November",
          average_minutes_on_logged_days(month) == 40)
    check("a month with no logged days averages 0",
          average_minutes_on_logged_days(monthly_summary({}, [], 2026, 11)) == 0)
    check("no summary averages 0",
          average_minutes_on_logged_days({}) == 0)


def test_minutes_for_weekday():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)  # Monday
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)  # Wednesday
    month = monthly_summary(logs, habits, 2026, 11)
    check("Monday minutes come from the summary",
          minutes_for_weekday(month, "Mon") == 30)
    check("Wednesday minutes come from the summary",
          minutes_for_weekday(month, "Wed") == 45)
    check("an unknown weekday name is 0 minutes",
          minutes_for_weekday(month, "Soon") == 0)


def test_longest_day_minutes():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    check("the longest day is 45 minutes",
          longest_day_minutes(month) == 45)
    check("a month with no minutes has a 0 longest day",
          longest_day_minutes(monthly_summary({}, [], 2026, 11)) == 0)
    check("no summary has a 0 longest day",
          longest_day_minutes({}) == 0)


def test_best_day_minutes():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    check("the best day logged 45 minutes",
          best_day_minutes(month) == 45)
    check("a month with no minutes has a 0 best day",
          best_day_minutes(monthly_summary({}, [], 2026, 11)) == 0)
    check("no summary has a 0 best day",
          best_day_minutes({}) == 0)


def test_average_minutes_per_day():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    # 120 minutes over 30 November days = 4 per day.
    check("average minutes per day is 4 for November",
          average_minutes_per_day(month) == 4)
    check("an empty month averages 0 minutes a day",
          average_minutes_per_day(monthly_summary({}, [], 2026, 11)) == 0)
    check("no summary averages 0 minutes a day",
          average_minutes_per_day({}) == 0)


def test_perfect_day_dates():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    set_done(logs, habits[0]["id"], "2026-11-02", True)
    set_done(logs, habits[0]["id"], "2026-11-04", True)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    # 11-02 and 11-04 are perfect (1/1, 100%); 11-05 logged minutes
    # but was not ticked and has no target, so it is not perfect.
    check("perfect days are 11-02 and 11-04",
          perfect_day_dates(month) == ["2026-11-02", "2026-11-04"])
    check("an empty month has no perfect days",
          perfect_day_dates(monthly_summary({}, [], 2026, 11)) == [])
    check("no summary has no perfect days",
          perfect_day_dates(None) == [])


def test_days_with_no_minutes():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    # 30 November days minus 3 logged = 27 quiet days.
    check("27 of 30 November days logged nothing",
          days_with_no_minutes(month) == 27)
    check("an empty month has all 30 days quiet",
          days_with_no_minutes(monthly_summary({}, [], 2026, 11)) == 30)
    check("no summary has no quiet days",
          days_with_no_minutes(None) == 0)


def test_days_logged_this_month():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    log_minutes(logs, habits[0]["id"], "2026-11-05", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    check("three days logged in November",
          days_logged_this_month(month) == 3)
    check("an empty month logs 0 days",
          days_logged_this_month(monthly_summary({}, [], 2026, 11)) == 0)
    check("no summary logs 0 days",
          days_logged_this_month(None) == 0)


def test_best_day_date_str():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    check("best day date is the top day",
          best_day_date_str(month) == "2026-11-04")
    check("an empty month's best day is its first day",
          best_day_date_str(monthly_summary({}, [], 2026, 11)) == "2026-11-01")
    check("no summary gives an empty date", best_day_date_str(None) == "")


def test_total_minutes_this_month():
    habits = [new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")]
    logs = {}
    log_minutes(logs, habits[0]["id"], "2026-11-02", 30)
    log_minutes(logs, habits[0]["id"], "2026-11-04", 45)
    month = monthly_summary(logs, habits, 2026, 11)
    check("total minutes this month", total_minutes_this_month(month) == 75)
    check("an empty month totals 0",
          total_minutes_this_month(monthly_summary({}, [], 2026, 11)) == 0)
    check("no summary totals 0", total_minutes_this_month(None) == 0)


def test_average_percent_this_month():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-09", True)
    summary = monthly_summary(logs, [habit], 2026, 11)
    check("reads the average percent from the summary",
          average_percent_this_month(summary) == summary["average_percent"])
    check("a missing summary gives 0",
          average_percent_this_month({}) == 0)
    check("None gives 0",
          average_percent_this_month(None) == 0)


def test_perfect_days_this_month():
    habit = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, habit["id"], "2026-11-09", True)
    summary = monthly_summary(logs, [habit], 2026, 11)
    check("reads the perfect days from the summary",
          perfect_days_this_month(summary) == summary["perfect_days"])
    check("a missing summary gives 0",
          perfect_days_this_month({}) == 0)
    check("a summary with 3 perfect days gives 3",
          perfect_days_this_month({"perfect_days": 3}) == 3)


def test_month_done_rate():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-11-10", True)
    check("three done days of thirty is 10.0 percent",
          month_done_rate(logs, [h1], 2026, 11) == 10.0)
    check("no habits means nothing due and 0.0",
          month_done_rate(logs, [], 2026, 11) == 0.0)
    check("nothing done in the month means 0.0",
          month_done_rate({}, [h1], 2026, 11) == 0.0)


def test_average_minutes_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-10-05", 62)
    check("sixty-two minutes over thirty-one October days is 2.0",
          average_minutes_this_month(logs, [h1], 2026, 10) == 2.0)
    check("no minutes in the month means 0.0",
          average_minutes_this_month({}, [h1], 2026, 10) == 0.0)
    check("a future month has no elapsed days and means 0.0",
          average_minutes_this_month(logs, [h1], 2027, 1) == 0.0)


def test_total_done_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-10-09", True)
    check("counts the done ticks of the month",
          total_done_this_month(logs, [h1, h2], 2026, 11) == 3)
    check("a tick from another month does not count",
          total_done_this_month(logs, [h1, h2], 2026, 10) == 1)
    check("no done ticks in the month means 0",
          total_done_this_month({}, [h1, h2], 2026, 11) == 0)


def test_best_day_in_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 40)
    log_minutes(logs, h1["id"], "2026-11-20", 40)
    log_minutes(logs, h1["id"], "2026-10-12", 99)
    check("the best day of the month is found, ties to the latest",
          best_day_in_month(logs, [h1], 2026, 11)
          == ("2026-11-20", 40))
    check("minutes from another month count for that month",
          best_day_in_month(logs, [h1], 2026, 10)
          == ("2026-10-12", 99))
    check("nothing logged in the month means an empty best day",
          best_day_in_month({}, [h1], 2026, 11) == ("", 0))


def test_total_minutes_in_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    log_minutes(logs, h1["id"], "2026-10-12", 99)
    check("sums the minutes of the month",
          total_minutes_in_month(logs, [h1], 2026, 11) == 50)
    check("minutes from another month do not count",
          total_minutes_in_month(logs, [h1], 2026, 10) == 99)
    check("no minutes in the month means 0",
          total_minutes_in_month({}, [h1], 2026, 11) == 0)


def test_total_done_this_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-12-25", True)
    set_done(logs, h1["id"], "2025-01-05", True)
    check("counts the done ticks of the year",
          total_done_this_year(logs, [h1], 2026) == 3)
    check("a tick from another year does not count",
          total_done_this_year(logs, [h1], 2025) == 1)
    check("no done ticks in the year means 0",
          total_done_this_year({}, [h1], 2026) == 0)


def test_best_day_this_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 40)
    log_minutes(logs, h1["id"], "2026-11-20", 40)
    log_minutes(logs, h1["id"], "2025-10-12", 99)
    check("the best day of the year is found, ties to the latest",
          best_day_this_year(logs, [h1], 2026)
          == ("2026-11-20", 40))
    check("minutes from another year count for that year",
          best_day_this_year(logs, [h1], 2025)
          == ("2025-10-12", 99))
    check("nothing logged in the year means an empty best day",
          best_day_this_year({}, [h1], 2026) == ("", 0))


def test_total_done_in_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-12-25", True)
    set_done(logs, h1["id"], "2025-01-05", True)
    check("counts the done ticks of the month",
          total_done_in_month(logs, [h1], 2026, 11) == 2)
    check("a tick from another month does not count",
          total_done_in_month(logs, [h1], 2026, 12) == 1)
    check("no done ticks in the month means 0",
          total_done_in_month({}, [h1], 2026, 11) == 0)


def test_total_minutes_this_year():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    log_minutes(logs, h1["id"], "2025-10-12", 99)
    check("sums the minutes of the year",
          total_minutes_this_year(logs, [h1], 2026) == 50)
    check("minutes from another year do not count",
          total_minutes_this_year(logs, [h1], 2025) == 99)
    check("no minutes in the year means 0",
          total_minutes_this_year({}, [h1], 2026) == 0)


def test_average_minutes_per_day_this_month():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    log_minutes(logs, h1["id"], "2026-12-25", 31)
    check("fifty minutes over thirty November days is 1.7",
          average_minutes_per_day_this_month(logs, [h1], 2026, 11) == 1.7)
    check("thirty-one minutes over thirty-one December days is 1.0",
          average_minutes_per_day_this_month(logs, [h1], 2026, 12) == 1.0)
    check("no minutes in the month means 0.0",
          average_minutes_per_day_this_month({}, [h1], 2026, 11) == 0.0)


def test_average_minutes_per_day_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes over thirty days is 1.7",
          average_minutes_per_day_last_30_days(logs, [h1], "2026-11-30")
          == 1.7)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-10-01", 90)
    check("minutes outside the 30-day window do not count",
          average_minutes_per_day_last_30_days(logs2, [h1], "2026-11-30")
          == 0.0)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_30_days({}, [h1], "2026-11-30")
          == 0.0)


def test_total_done_last_30_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-10-09", True)
    check("counts the done ticks of the 30-day window",
          total_done_last_30_days(logs, [h1, h2], "2026-11-30") == 3)
    check("a tick outside the window counts for its own window",
          total_done_last_30_days(logs, [h1, h2], "2026-10-31") == 1)
    check("no done ticks in the window means 0",
          total_done_last_30_days({}, [h1, h2], "2026-11-30") == 0)


def test_average_minutes_per_day_last_7_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-29", 30)
    log_minutes(logs, h1["id"], "2026-11-30", 20)
    check("fifty minutes over seven days is 7.1",
          average_minutes_per_day_last_7_days(logs, [h1], "2026-11-30")
          == 7.1)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-20", 90)
    check("minutes outside the 7-day window do not count",
          average_minutes_per_day_last_7_days(logs2, [h1], "2026-11-30")
          == 0.0)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_7_days({}, [h1], "2026-11-30")
          == 0.0)


def test_average_minutes_per_day_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-20", 30)
    log_minutes(logs, h1["id"], "2026-11-25", 20)
    check("fifty minutes over fourteen days is 3.6",
          average_minutes_per_day_last_14_days(logs, [h1], "2026-11-30")
          == 3.6)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-11-10", 90)
    check("minutes outside the 14-day window do not count",
          average_minutes_per_day_last_14_days(logs2, [h1], "2026-11-30")
          == 0.0)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_14_days({}, [h1], "2026-11-30")
          == 0.0)


def test_total_minutes_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes in the 60-day window",
          total_minutes_last_60_days(logs, [h1], "2026-11-30") == 50)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-10-01", 90)
    check("minutes outside the 60-day window do not count",
          total_minutes_last_60_days(logs2, [h1], "2026-11-30") == 0)
    check("no minutes in the window means 0",
          total_minutes_last_60_days({}, [h1], "2026-11-30") == 0)


def test_total_done_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-09-15", True)
    check("counts the done ticks of the 60-day window",
          total_done_last_60_days(logs, [h1, h2], "2026-11-30") == 3)
    check("a tick outside the window counts for its own window",
          total_done_last_60_days(logs, [h1, h2], "2026-10-31") == 1)
    check("no done ticks in the window means 0",
          total_done_last_60_days({}, [h1, h2], "2026-11-30") == 0)


def test_total_done_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-08-20", True)
    check("counts the done ticks of the 90-day window",
          total_done_last_90_days(logs, [h1, h2], "2026-11-30") == 3)
    check("a tick outside the window counts for its own window",
          total_done_last_90_days(logs, [h1, h2], "2026-10-31") == 1)
    check("no done ticks in the window means 0",
          total_done_last_90_days({}, [h1, h2], "2026-11-30") == 0)


def test_average_minutes_per_day_last_60_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-29", 30)
    log_minutes(logs, h1["id"], "2026-11-30", 20)
    check("fifty minutes over sixty days is 0.8",
          average_minutes_per_day_last_60_days(logs, [h1], "2026-11-30")
          == 0.8)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-09-30", 90)
    check("minutes outside the 60-day window do not count",
          average_minutes_per_day_last_60_days(logs2, [h1], "2026-11-30")
          == 0.0)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_60_days({}, [h1], "2026-11-30")
          == 0.0)


def test_total_minutes_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes in the 90-day window",
          total_minutes_last_90_days(logs, [h1], "2026-11-30") == 50)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-08-20", 90)
    check("minutes outside the 90-day window do not count",
          total_minutes_last_90_days(logs2, [h1], "2026-11-30") == 0)
    check("no minutes in the window means 0",
          total_minutes_last_90_days({}, [h1], "2026-11-30") == 0)


def test_total_done_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-07-20", True)
    check("counts the done ticks of the 120-day window",
          total_done_last_120_days(logs, [h1, h2], "2026-11-30") == 3)
    check("a tick outside the window counts for its own window",
          total_done_last_120_days(logs, [h1, h2], "2026-10-31") == 1)
    check("no done ticks in the window means 0",
          total_done_last_120_days({}, [h1, h2], "2026-11-30") == 0)


def test_total_minutes_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes in the 120-day window",
          total_minutes_last_120_days(logs, [h1], "2026-11-30") == 50)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-07-20", 90)
    check("minutes outside the 120-day window do not count",
          total_minutes_last_120_days(logs2, [h1], "2026-11-30") == 0)
    check("no minutes in the window means 0",
          total_minutes_last_120_days({}, [h1], "2026-11-30") == 0)


def test_total_done_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-05-31", True)
    check("counts the done ticks of the 180-day window",
          total_done_last_180_days(logs, [h1, h2], "2026-11-30") == 3)
    check("a tick outside the window counts for its own window",
          total_done_last_180_days(logs, [h1, h2], "2026-10-31") == 1)
    check("no done ticks in the window means 0",
          total_done_last_180_days({}, [h1, h2], "2026-11-30") == 0)


def test_total_minutes_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes in the 365-day window",
          total_minutes_last_365_days(logs, [h1], "2026-11-30") == 50)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2025-11-15", 90)
    check("minutes outside the 365-day window do not count",
          total_minutes_last_365_days(logs2, [h1], "2026-11-30") == 0)
    check("no minutes in the window means 0",
          total_minutes_last_365_days({}, [h1], "2026-11-30") == 0)


def test_total_done_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2025-11-15", True)
    check("counts the done ticks of the 365-day window",
          total_done_last_365_days(logs, [h1, h2], "2026-11-30") == 3)
    check("a tick outside the window counts for its own window",
          total_done_last_365_days(logs, [h1, h2], "2025-11-30") == 1)
    check("no done ticks in the window means 0",
          total_done_last_365_days({}, [h1, h2], "2026-11-30") == 0)


def test_average_minutes_per_day_last_120_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes over 120 days is 0.4",
          average_minutes_per_day_last_120_days(logs, [h1], "2026-11-30")
          == 0.4)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2026-07-01", 90)
    check("minutes outside the 120-day window do not count",
          average_minutes_per_day_last_120_days(logs2, [h1], "2026-11-30")
          == 0.0)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_120_days({}, [h1], "2026-11-30")
          == 0.0)


def test_average_minutes_per_day_last_365_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-05", 30)
    log_minutes(logs, h1["id"], "2026-11-12", 20)
    check("fifty minutes over 365 days is 0.1",
          average_minutes_per_day_last_365_days(logs, [h1], "2026-11-30")
          == 0.1)
    logs2 = {}
    log_minutes(logs2, h1["id"], "2025-11-01", 90)
    check("minutes outside the 365-day window do not count",
          average_minutes_per_day_last_365_days(logs2, [h1], "2026-11-30")
          == 0.0)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_365_days({}, [h1], "2026-11-30")
          == 0.0)


def test_total_done_last_14_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-10-20", True)
    check("counts the done ticks of the 14-day window",
          total_done_last_14_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks",
          total_done_last_14_days(logs, [h1, h2], "2026-11-08") == 1)
    check("no done ticks in the window means 0",
          total_done_last_14_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_done_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-10-18", True)
    check("counts the done ticks of the 21-day window",
          total_done_last_21_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks",
          total_done_last_21_days(logs, [h1, h2], "2026-11-08") == 1)
    check("no done ticks in the window means 0",
          total_done_last_21_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_done_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-09-20", True)
    check("counts the done ticks of the 45-day window",
          total_done_last_45_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks",
          total_done_last_45_days(logs, [h1, h2], "2026-11-08") == 1)
    check("no done ticks in the window means 0",
          total_done_last_45_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_21_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-10-18", 40)
    check("counts the minutes of the 21-day window",
          total_minutes_last_21_days(logs, [h1, h2], "2026-11-09") == 60)
    check("an earlier window end counts fewer minutes",
          total_minutes_last_21_days(logs, [h1, h2], "2026-11-08") == 20)
    check("no minutes in the window means 0",
          total_minutes_last_21_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_45_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 45-day window",
          total_minutes_last_45_days(logs, [h1, h2], "2026-11-09") == 60)
    check("an earlier window end counts fewer minutes",
          total_minutes_last_45_days(logs, [h1, h2], "2026-11-08") == 20)
    check("no minutes in the window means 0",
          total_minutes_last_45_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_done_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    set_done(logs, h1["id"], "2026-08-01", True)
    check("counts the done ticks of the 75-day window",
          total_done_last_75_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks",
          total_done_last_75_days(logs, [h1, h2], "2026-11-08") == 1)
    check("no done ticks in the window means 0",
          total_done_last_75_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_75_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 75-day window",
          total_minutes_last_75_days(logs, [h1, h2], "2026-11-09") == 100)
    check("an earlier window end counts fewer minutes",
          total_minutes_last_75_days(logs, [h1, h2], "2026-11-08") == 60)
    check("no minutes in the window means 0",
          total_minutes_last_75_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 150-day window",
          total_minutes_last_150_days(logs, [h1, h2], "2026-11-09") == 100)
    check("an earlier window end counts fewer minutes",
          total_minutes_last_150_days(logs, [h1, h2], "2026-11-08") == 60)
    check("no minutes in the window means 0",
          total_minutes_last_150_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_done_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 150-day window",
          total_done_last_150_days(logs, [h1, h2], "2026-11-09") == 4)
    check("an earlier window end counts fewer ticks",
          total_done_last_150_days(logs, [h1, h2], "2026-11-08") == 2)
    check("no done ticks in the window means 0",
          total_done_last_150_days({}, [h1, h2], "2026-11-09") == 0)


def test_average_minutes_per_day_last_90_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("100 minutes over 90 days averages 1.1 a day",
          average_minutes_per_day_last_90_days(logs, [h1, h2],
                                               "2026-11-09") == 1.1)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_90_days({}, [h1, h2],
                                               "2026-11-09") == 0.0)
    check("no habits means 0.0",
          average_minutes_per_day_last_90_days(logs, [],
                                               "2026-11-09") == 0.0)


def test_total_done_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 240-day window",
          total_done_last_240_days(logs, [h1, h2], "2026-11-09") == 4)
    check("an earlier window end counts fewer ticks",
          total_done_last_240_days(logs, [h1, h2], "2026-11-08") == 2)
    check("no done ticks in the window means 0",
          total_done_last_240_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_done_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 300-day window",
          total_done_last_300_days(logs, [h1, h2], "2026-11-09") == 4)
    check("an earlier window end counts fewer ticks",
          total_done_last_300_days(logs, [h1, h2], "2026-11-08") == 2)
    check("no done ticks in the window means 0",
          total_done_last_300_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 240-day window",
          total_minutes_last_240_days(logs, [h1, h2], "2026-11-09") == 100)
    check("an earlier window end counts fewer minutes",
          total_minutes_last_240_days(logs, [h1, h2], "2026-11-08") == 60)
    check("no minutes in the window means 0",
          total_minutes_last_240_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 300-day window",
          total_minutes_last_300_days(logs, [h1, h2], "2026-11-09") == 100)
    check("an earlier window end counts fewer minutes",
          total_minutes_last_300_days(logs, [h1, h2], "2026-11-08") == 60)
    check("no minutes in the window means 0",
          total_minutes_last_300_days({}, [h1, h2], "2026-11-09") == 0)


def test_average_minutes_per_day_last_150_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("100 minutes over 150 days averages 0.7 a day",
          average_minutes_per_day_last_150_days(logs, [h1, h2], "2026-11-09") == 0.7)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_150_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0",
          average_minutes_per_day_last_150_days(logs, [], "2026-11-09") == 0.0)


def test_average_minutes_per_day_last_180_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("100 minutes over 180 days averages 0.6 a day",
          average_minutes_per_day_last_180_days(logs, [h1, h2], "2026-11-09") == 0.6)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_180_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0",
          average_minutes_per_day_last_180_days(logs, [], "2026-11-09") == 0.0)


def test_average_minutes_per_day_last_240_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("100 minutes over 240 days averages 0.4 a day",
          average_minutes_per_day_last_240_days(logs, [h1, h2], "2026-11-09") == 0.4)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_240_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0",
          average_minutes_per_day_last_240_days(logs, [], "2026-11-09") == 0.0)


def test_average_minutes_per_day_last_300_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("100 minutes over 300 days averages 0.3 a day",
          average_minutes_per_day_last_300_days(logs, [h1, h2], "2026-11-09") == 0.3)
    check("no minutes in the window means 0.0",
          average_minutes_per_day_last_300_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0",
          average_minutes_per_day_last_300_days(logs, [], "2026-11-09") == 0.0)


def test_total_done_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 28-day window", total_done_last_28_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks", total_done_last_28_days(logs, [h1, h2], "2026-11-08") == 1)
    check("no done ticks in the window means 0", total_done_last_28_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 28-day window", total_minutes_last_28_days(logs, [h1, h2], "2026-11-09") == 60)
    check("an earlier window end counts fewer minutes", total_minutes_last_28_days(logs, [h1, h2], "2026-11-08") == 20)
    check("no minutes in the window means 0", total_minutes_last_28_days({}, [h1, h2], "2026-11-09") == 0)


def test_average_minutes_per_day_last_28_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("minutes over 28 days average 2.1 a day", average_minutes_per_day_last_28_days(logs, [h1, h2], "2026-11-09") == 2.1)
    check("no minutes in the window means 0.0", average_minutes_per_day_last_28_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0", average_minutes_per_day_last_28_days(logs, [], "2026-11-09") == 0.0)


def test_total_done_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 100-day window", total_done_last_100_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks", total_done_last_100_days(logs, [h1, h2], "2026-11-08") == 2)
    check("no done ticks in the window means 0", total_done_last_100_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 100-day window", total_minutes_last_100_days(logs, [h1, h2], "2026-11-09") == 100)
    check("an earlier window end counts fewer minutes", total_minutes_last_100_days(logs, [h1, h2], "2026-11-08") == 60)
    check("no minutes in the window means 0", total_minutes_last_100_days({}, [h1, h2], "2026-11-09") == 0)


def test_average_minutes_per_day_last_100_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("minutes over 100 days average 1.0 a day", average_minutes_per_day_last_100_days(logs, [h1, h2], "2026-11-09") == 1.0)
    check("no minutes in the window means 0.0", average_minutes_per_day_last_100_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0", average_minutes_per_day_last_100_days(logs, [], "2026-11-09") == 0.0)


def test_total_done_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 35-day window", total_done_last_35_days(logs, [h1, h2], "2026-11-09") == 3)
    check("an earlier window end counts fewer ticks", total_done_last_35_days(logs, [h1, h2], "2026-11-08") == 1)
    check("no done ticks in the window means 0", total_done_last_35_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 35-day window", total_minutes_last_35_days(logs, [h1, h2], "2026-11-09") == 60)
    check("an earlier window end counts fewer minutes", total_minutes_last_35_days(logs, [h1, h2], "2026-11-08") == 20)
    check("no minutes in the window means 0", total_minutes_last_35_days({}, [h1, h2], "2026-11-09") == 0)


def test_average_minutes_per_day_last_35_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("minutes over 35 days average 1.7 a day", average_minutes_per_day_last_35_days(logs, [h1, h2], "2026-11-09") == 1.7)
    check("no minutes in the window means 0.0", average_minutes_per_day_last_35_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0", average_minutes_per_day_last_35_days(logs, [], "2026-11-09") == 0.0)


def test_total_done_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-08-01", True)
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the done ticks of the 200-day window", total_done_last_200_days(logs, [h1, h2], "2026-11-09") == 4)
    check("an earlier window end counts fewer ticks", total_done_last_200_days(logs, [h1, h2], "2026-11-08") == 2)
    check("no done ticks in the window means 0", total_done_last_200_days({}, [h1, h2], "2026-11-09") == 0)


def test_total_minutes_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("counts the minutes of the 200-day window", total_minutes_last_200_days(logs, [h1, h2], "2026-11-09") == 100)
    check("an earlier window end counts fewer minutes", total_minutes_last_200_days(logs, [h1, h2], "2026-11-08") == 60)
    check("no minutes in the window means 0", total_minutes_last_200_days({}, [h1, h2], "2026-11-09") == 0)


def test_average_minutes_per_day_last_200_days():
    h1 = new_habit("Study", "Study", 60, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 30, "📖", "#F9A8D4", "2026-11-01")
    logs = {}
    log_minutes(logs, h1["id"], "2026-11-08", 20)
    log_minutes(logs, h1["id"], "2026-11-09", 30)
    log_minutes(logs, h2["id"], "2026-11-09", 10)
    log_minutes(logs, h1["id"], "2026-09-20", 40)
    check("minutes over 200 days average 0.5 a day", average_minutes_per_day_last_200_days(logs, [h1, h2], "2026-11-09") == 0.5)
    check("no minutes in the window means 0.0", average_minutes_per_day_last_200_days({}, [h1, h2], "2026-11-09") == 0.0)
    check("no habits means 0.0", average_minutes_per_day_last_200_days(logs, [], "2026-11-09") == 0.0)


if __name__ == "__main__":
    test_monthly_november()
    test_monthly_february_leap_year()
    test_monthly_empty_habits()
    test_busiest_weekday()
    test_quietest_weekday()
    test_average_minutes_per_day()
    test_average_minutes_on_logged_days()
    test_minutes_for_weekday()
    test_longest_day_minutes()
    test_best_day_minutes()
    test_days_logged_this_month()
    test_days_with_no_minutes()
    test_perfect_day_dates()
    test_best_day_date_str()
    test_total_minutes_this_month()
    test_average_percent_this_month()
    test_perfect_days_this_month()
    test_month_done_rate()
    test_average_minutes_this_month()
    test_total_done_this_month()
    test_best_day_in_month()
    test_total_minutes_in_month()
    test_total_done_this_year()
    test_best_day_this_year()
    test_total_done_in_month()
    test_total_minutes_this_year()
    test_average_minutes_per_day_this_month()
    test_average_minutes_per_day_last_30_days()
    test_total_done_last_30_days()
    test_average_minutes_per_day_last_7_days()
    test_average_minutes_per_day_last_14_days()
    test_total_minutes_last_60_days()
    test_total_done_last_60_days()
    test_total_done_last_90_days()
    test_average_minutes_per_day_last_60_days()
    test_total_minutes_last_90_days()
    test_total_done_last_120_days()
    test_total_minutes_last_120_days()
    test_total_done_last_180_days()
    test_total_minutes_last_365_days()
    test_total_done_last_365_days()
    test_average_minutes_per_day_last_120_days()
    test_average_minutes_per_day_last_365_days()
    test_total_done_last_14_days()
    test_total_done_last_21_days()
    test_total_done_last_45_days()
    test_total_minutes_last_21_days()
    test_total_minutes_last_45_days()
    test_total_done_last_75_days()
    test_total_minutes_last_75_days()
    test_total_minutes_last_150_days()
    test_total_done_last_150_days()
    test_average_minutes_per_day_last_90_days()
    test_total_done_last_240_days()
    test_total_done_last_300_days()
    test_total_minutes_last_240_days()
    test_total_minutes_last_300_days()
    test_average_minutes_per_day_last_150_days()
    test_average_minutes_per_day_last_180_days()
    test_average_minutes_per_day_last_240_days()
    test_average_minutes_per_day_last_300_days()
    test_total_done_last_28_days()
    test_total_minutes_last_28_days()
    test_average_minutes_per_day_last_28_days()
    test_total_done_last_100_days()
    test_total_minutes_last_100_days()
    test_average_minutes_per_day_last_100_days()
    test_total_done_last_35_days()
    test_total_minutes_last_35_days()
    test_average_minutes_per_day_last_35_days()
    test_total_done_last_200_days()
    test_total_minutes_last_200_days()
    test_average_minutes_per_day_last_200_days()
    print(f"{PASSED} tests passed")
