"""Plain-script tests for app.validation.

Run:  python3 tests/test_validation.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.validation import (MAX_NAME_LEN, validate_category,  # noqa: E402
                            validate_colour, validate_date_str,
                            validate_habit_days,                         validate_habit_name,
                            validate_icon, validate_minutes, validate_percent, validate_month,
                            validate_day_of_month, validate_hour,
                            validate_day, validate_count,
                            validate_date, validate_time,
                            validate_non_empty_string,
                            validate_positive_float,
                            validate_positive_int,
                            validate_minute, validate_second,
                            validate_year,
                            validate_habit_id,
                            validate_note_text,                         validate_target_minutes,
                            validate_search_query,
                            validate_weekday, validate_weekly_target)

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def main():
    check("good name", validate_habit_name("Study") == (True, "Study", ""))
    check("trims name", validate_habit_name("  Read  ")[1] == "Read")
    check("blank name invalid", validate_habit_name("   ")[0] is False)
    check("long name invalid", validate_habit_name("x" * 61)[0] is False)
    check("long name trimmed", len(validate_habit_name("x" * 61)[1]) == MAX_NAME_LEN)
    check("good minutes", validate_minutes(45) == (True, 45, ""))
    check("string minutes", validate_minutes("30") == (True, 30, ""))
    check("negative minutes", validate_minutes(-5)[0] is False)
    check("text minutes", validate_minutes("lots")[0] is False)
    check("too many minutes capped", validate_minutes(9999)[1] == 1440)
    check("good icon passes", validate_icon("📚") == "📚")
    check("unknown icon falls back to seedling", validate_icon("🚀") == "🌱")
    check("blank icon falls back to seedling", validate_icon("") == "🌱")
    check("good category passes", validate_category("Study") == "Study")
    check("unknown category falls back to Daily Life",
          validate_category("Cooking") == "Daily Life")
    check("blank category falls back to Daily Life",
          validate_category("") == "Daily Life")
    check("good target minutes passes", validate_target_minutes(60) == 60)
    check("blank target minutes is 0", validate_target_minutes("") == 0)
    check("negative target minutes is 0", validate_target_minutes(-10) == 0)
    check("text target minutes is 0", validate_target_minutes("lots") == 0)
    check("huge target minutes caps at a day",
          validate_target_minutes(9999) == 1440)


def test_validate_note_text():
    check("note text is trimmed",
          validate_note_text("  Read chapter 3  ") == "Read chapter 3")
    check("blank note text becomes empty",
          validate_note_text("   ") == "")
    check("long note text is capped at 200 chars",
          len(validate_note_text("x" * 250)) == 200)
    check("non-text note becomes empty",
          validate_note_text(None) == "")


def test_validate_date_str():
    check("a good date passes through",
          validate_date_str("2026-11-21") == "2026-11-21")
    check("a date with spaces is trimmed",
          validate_date_str("  2026-11-21  ") == "2026-11-21")
    check("an impossible date becomes empty",
          validate_date_str("2026-02-30") == "")
    check("non-date text becomes empty",
          validate_date_str("tomorrow") == "")
    check("a non-text date becomes empty",
          validate_date_str(None) == "")


def test_validate_weekly_target():
    check("a normal weekly target passes through",
          validate_weekly_target(300) == 300)
    check("a blank weekly target becomes 0",
          validate_weekly_target("") == 0)
    check("a negative weekly target becomes 0",
          validate_weekly_target(-50) == 0)
    check("a weekly target over a week is capped at 10080",
          validate_weekly_target(20000) == 10080)
    check("a non-numeric weekly target becomes 0",
          validate_weekly_target("soon") == 0)


def test_validate_colour():
    check("a real app colour passes through",
          validate_colour("#F9A8D4") == "#F9A8D4")
    check("an unknown colour falls back to soft sky blue",
          validate_colour("#123456") == "#BDE0FE")
    check("a blank colour falls back to soft sky blue",
          validate_colour("") == "#BDE0FE")


def test_validate_weekday():
    check("Monday is 0 and Sunday is 6",
          validate_weekday(0) == 0 and validate_weekday(6) == 6)
    check("numeric text parses to a weekday",
          validate_weekday("3") == 3)
    check("out-of-range, junk and floats are -1",
          validate_weekday(7) == -1
          and validate_weekday("soon") == -1
          and validate_weekday(2.5) == -1
          and validate_weekday(True) == -1
          and validate_weekday(None) == -1)


def test_validate_habit_days():
    check("a normal weekday list passes through sorted",
          validate_habit_days([4, 0, 2]) == [0, 2, 4])
    check("duplicate weekdays are kept once",
          validate_habit_days([1, 1, 3]) == [1, 3])
    check("out-of-range weekdays are dropped",
          validate_habit_days([0, 7, -1, 6]) == [0, 6])
    check("junk entries are dropped, a non-list becomes []",
          validate_habit_days(["soon", None, True, 2.5, "3", 2]) == [2, 3]
          and validate_habit_days("Mon") == [])


def test_validate_percent():
    check("good percent", validate_percent(75) == (True, 75, ""))
    check("string percent", validate_percent("40") == (True, 40, ""))
    check("negative percent", validate_percent(-5)[0] is False)
    check("text percent", validate_percent("lots")[0] is False)
    check("too much percent capped",
          validate_percent(250) == (False, 100, "Percent cannot be more than 100"))


def test_validate_habit_id():
    check("good id", validate_habit_id("h1") == (True, "h1", ""))
    check("trims id", validate_habit_id("  h2  ")[1] == "h2")
    check("blank id invalid", validate_habit_id("   ")[0] is False)
    check("non-text id invalid", validate_habit_id(42)[0] is False)
    check("missing id invalid", validate_habit_id(None)[0] is False)


def test_validate_search_query():
    check("a query is stripped", validate_search_query("  study  ") == "study")
    check("a blank query is empty", validate_search_query("   ") == "")
    check("no query is empty", validate_search_query(None) == "")


def test_validate_month():
    check("a month in range is valid",
          validate_month(6) == (True, 6, ""))
    check("a non-numeric month is invalid",
          validate_month("June") == (False, 0, "Month must be a number"))
    check("a month below 1 is invalid",
          validate_month(0) == (False, 0, "Month cannot be less than 1"))
    check("a month over 12 is capped at 12",
          validate_month(13) == (False, 12, "Month cannot be more than 12"))


def test_validate_day_of_month():
    check("a day in range is valid",
          validate_day_of_month(15) == (True, 15, ""))
    check("a non-numeric day is invalid",
          validate_day_of_month("fifteenth")
          == (False, 0, "Day must be a number"))
    check("a day below 1 is invalid",
          validate_day_of_month(0)
          == (False, 0, "Day cannot be less than 1"))
    check("a day over 31 is capped at 31",
          validate_day_of_month(32)
          == (False, 31, "Day cannot be more than 31"))


def test_validate_hour():
    check("an hour in range is valid",
          validate_hour(12) == (True, 12, ""))
    check("a non-numeric hour is invalid",
          validate_hour("noon") == (False, 0, "Hour must be a number"))
    check("an hour below 0 is invalid",
          validate_hour(-1) == (False, 0, "Hour cannot be less than 0"))
    check("an hour over 23 is capped at 23",
          validate_hour(24) == (False, 23, "Hour cannot be more than 23"))


def test_validate_minute():
    check("a minute in range is valid",
          validate_minute(30) == (True, 30, ""))
    check("a non-numeric minute is invalid",
          validate_minute("half")
          == (False, 0, "Minute must be a number"))
    check("a minute below 0 is invalid",
          validate_minute(-1)
          == (False, 0, "Minute cannot be less than 0"))
    check("a minute over 59 is capped at 59",
          validate_minute(60)
          == (False, 59, "Minute cannot be more than 59"))


def test_validate_second():
    check("a second in range is valid",
          validate_second(45) == (True, 45, ""))
    check("a non-numeric second is invalid",
          validate_second("half")
          == (False, 0, "Second must be a number"))
    check("a second below 0 is invalid",
          validate_second(-5)
          == (False, 0, "Second cannot be less than 0"))
    check("a second over 59 is capped at 59",
          validate_second(60)
          == (False, 59, "Second cannot be more than 59"))


def test_validate_year():
    check("a year in range is valid",
          validate_year(2026) == (True, 2026, ""))
    check("a non-numeric year is invalid",
          validate_year("next")
          == (False, 0, "Year must be a number"))
    check("a year below 2000 is invalid",
          validate_year(1999)
          == (False, 0, "Year cannot be less than 2000"))
    check("a year over 2100 is capped at 2100",
          validate_year(2101)
          == (False, 2100, "Year cannot be more than 2100"))


def test_validate_day():
    check("a day in range is valid",
          validate_day(15) == (True, 15, ""))
    check("a non-numeric day is invalid",
          validate_day("half")
          == (False, 0, "Day must be a number"))
    check("a day below 1 is invalid",
          validate_day(0)
          == (False, 0, "Day cannot be less than 1"))
    check("a day over 31 is invalid, not capped",
          validate_day(32)
          == (False, 0, "Day cannot be more than 31"))


def test_validate_count():
    check("a count of 5 is valid",
          validate_count(5) == (True, 5, ""))
    check("a non-numeric count is invalid",
          validate_count("five")
          == (False, 0, "Count must be a number"))
    check("a count below 0 is invalid",
          validate_count(-1)
          == (False, 0, "Count cannot be less than 0"))
    check("a count of 0 is valid",
          validate_count(0) == (True, 0, ""))


def test_validate_date():
    check("a real date is valid",
          validate_date("2026-11-30") == (True, "2026-11-30", ""))
    check("an impossible date is invalid",
          validate_date("2026-02-30")
          == (False, "", "Date must be YYYY-MM-DD"))
    check("non-date text is invalid",
          validate_date("not a date")
          == (False, "", "Date must be YYYY-MM-DD"))
    check("a non-text date is invalid",
          validate_date(20261130)
          == (False, "", "Date must be text"))


def test_validate_time():
    check("a real time is valid",
          validate_time("09:30") == (True, "09:30", ""))
    check("a single-digit time is cleaned to two digits",
          validate_time("9:5") == (True, "09:05", ""))
    check("an hour over 23 is invalid",
          validate_time("25:00")
          == (False, "", "Time must be HH:MM"))
    check("non-time text is invalid",
          validate_time("half past")
          == (False, "", "Time must be HH:MM"))


def test_validate_positive_int():
    check("a positive int is valid",
          validate_positive_int(5) == (True, 5, ""))
    check("digits as text are valid",
          validate_positive_int("10") == (True, 10, ""))
    check("a whole float is valid",
          validate_positive_int(3.0) == (True, 3, ""))
    check("zero is invalid",
          validate_positive_int(0)
          == (False, 0, "Count must be more than 0"))
    check("a negative int is invalid",
          validate_positive_int(-3)
          == (False, 0, "Count must be more than 0"))
    check("a fractional float is invalid",
          validate_positive_int(3.5)
          == (False, 0, "Count must be a whole number"))
    check("non-numeric text is invalid",
          validate_positive_int("abc")
          == (False, 0, "Count must be a number"))


def test_validate_non_empty_string():
    check("a non-empty string is valid",
          validate_non_empty_string("Study") == (True, "Study", ""))
    check("a blank string is invalid",
          validate_non_empty_string("   ")
          == (False, "", "Text cannot be empty"))
    check("a non-string is invalid",
          validate_non_empty_string(123)
          == (False, "", "Text must be a string"))


def test_validate_positive_float():
    check("a positive float is valid",
          validate_positive_float(2.5) == (True, 2.5, ""))
    check("zero is invalid",
          validate_positive_float(0)
          == (False, 0.0, "Count must be more than 0"))
    check("a bool is invalid",
          validate_positive_float(True)
          == (False, 0.0, "Count must be a number"))


if __name__ == "__main__":
    main()
    test_validate_note_text()
    test_validate_date_str()
    test_validate_weekly_target()
    test_validate_habit_days()
    test_validate_weekday()
    test_validate_colour()
    test_validate_percent()
    test_validate_habit_id()
    test_validate_search_query()
    test_validate_month()
    test_validate_day_of_month()
    test_validate_hour()
    test_validate_minute()
    test_validate_second()
    test_validate_year()
    test_validate_day()
    test_validate_count()
    test_validate_date()
    test_validate_time()
    test_validate_positive_int()
    test_validate_non_empty_string()
    test_validate_positive_float()
    print(f"{PASSED} tests passed")
