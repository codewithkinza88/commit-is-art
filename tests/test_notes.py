"""Plain-script tests for app.notes.

Run:  python3 tests/test_notes.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.notes import (MAX_NOTE_LEN, add_note, count_notes,  # noqa: E402
                       count_notes_for_day, find_notes, get_note, has_note,
                       latest_note, latest_note_date, latest_note_text,
                       earliest_note, earliest_note_text,
                       longest_note, longest_note_for_habit,
                       shortest_note_for_habit, first_note_for_habit,
                                                             longest_note_text,
                                                             notes_count_this_week,
                       notes_for_day, notes_for_habit, notes_on_date,
                                          notes_for_habit_this_month,
                       notes_for_habit_this_week, notes_in_month,
                       notes_in_range, notes_for_habit_last_7_days,
                       notes_for_habit_today,
                       notes_for_habit_last_14_days,
                       notes_for_habit_last_30_days, notes_this_week,
                       notes_this_week_count, notes_this_month,
                       notes_this_month_count,
                       notes_last_7_days,
                       notes_last_7_days_count,
                        last_note_for_habit,
                       notes_last_30_days,
                       notes_last_60_days,
                       notes_last_90_days,
                       notes_last_90_days,
                       notes_last_90_days_count,
                       notes_last_90_days_count,
                       notes_last_120_days,
                       notes_last_180_days,
                       notes_last_180_days_count,
                       notes_last_60_days_count,
                       notes_this_year_count,
                       notes_last_30_days_count,
                       last_note_date_for_habit,
                       notes_count_last_7_days,
                       notes_count_last_14_days,
                       notes_count_last_30_days,
                       shortest_note_text, total_notes_count,
    notes_last_365_days,
    notes_last_14_days,
    notes_count_last_120_days,
    notes_count_last_180_days,
    notes_count_last_60_days,
    notes_count_last_90_days,
    notes_count_last_150_days,
    notes_count_last_240_days,
    notes_count_last_300_days,
    notes_count_last_365_days,
    notes_count_last_21_days,
    notes_count_last_45_days,
    notes_count_last_75_days,
    notes_count_last_28_days,
    notes_count_last_100_days,
    notes_count_last_35_days,
    notes_count_last_200_days)

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def main():
    notes = {}
    check("add and get", add_note(notes, "h1", "2026-11-10", "Read chapter 3") == "Read chapter 3")
    check("get saved note", get_note(notes, "h1", "2026-11-10") == "Read chapter 3")
    check("missing note is empty", get_note(notes, "h2", "2026-11-10") == "")
    check("has note", has_note(notes, "h1", "2026-11-10") is True)
    check("no note", has_note(notes, "h1", "2026-11-11") is False)
    check("trims whitespace", add_note(notes, "h1", "2026-11-11", "  done  ") == "done")
    check("caps long notes", len(add_note(notes, "h1", "2026-11-12", "x" * 500)) == MAX_NOTE_LEN)
    check("blank note clears", add_note(notes, "h1", "2026-11-10", "   ") == "")
    check("count notes across days", count_notes(notes, "h1") == 2)
    check("count notes for other habit", count_notes(notes, "h2") == 0)
    check("count notes with no store", count_notes(None, "h1") == 0)


def test_latest_note():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-11", "Mid note")
    check("latest note is the newest",
          latest_note(notes, "h1") == ("2026-11-12", "Finished chapter 4"))
    add_note(notes, "h1", "2026-11-13", "   ")
    check("latest note skips blank notes",
          latest_note(notes, "h1") == ("2026-11-12", "Finished chapter 4"))
    check("latest note with no notes is empty",
          latest_note(notes, "h2") == ("", ""))


def test_notes_for_day():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-11", "Finished chapter 4")
    add_note(notes, "h3", "2026-11-10", "   ")
    check("notes for a day lists both habits",
          notes_for_day(notes, "2026-11-10") == [("h1", "Read chapter 3"),
                                                  ("h2", "Watered the plants")])
    check("notes for a day skips blank notes",
          len(notes_for_day(notes, "2026-11-10")) == 2)
    check("notes for an empty day is empty",
          notes_for_day(notes, "2026-11-12") == [])


def test_count_notes_for_day():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h3", "2026-11-10", "   ")
    add_note(notes, "h1", "2026-11-11", "Finished chapter 4")
    check("count notes for a day counts two non-empty notes",
          count_notes_for_day(notes, "2026-11-10") == 2)
    check("count notes for a day with one note is 1",
          count_notes_for_day(notes, "2026-11-11") == 1)
    check("count notes for an empty day is 0",
          count_notes_for_day(notes, "2026-11-12") == 0)


def test_find_notes():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3 of the book")
    add_note(notes, "h2", "2026-11-11", "Chapter 4 was hard")
    add_note(notes, "h1", "2026-11-12", "Watered the plants")
    found = find_notes(notes, "chapter")
    check("find_notes matches case-insensitively", len(found) == 2)
    check("find_notes returns date, habit and text",
          found[0] == ("2026-11-10", "h1", "Read chapter 3 of the book"))
    check("find_notes matches an uppercase query",
          len(find_notes(notes, "CHAPTER")) == 2)
    check("find_notes finds one match",
          find_notes(notes, "plants") ==
          [("2026-11-12", "h1", "Watered the plants")])
    check("find_notes finds nothing for no match",
          find_notes(notes, "banana") == [])
    check("blank query finds nothing",
          find_notes(notes, "   ") == [])


def test_notes_for_habit():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes for one habit are oldest first",
          notes_for_habit(notes, "h1") ==
          [("2026-11-10", "Read chapter 3"),
           ("2026-11-12", "Finished chapter 4")])
    check("notes for a habit with no notes is empty",
          notes_for_habit(notes, "h9") == [])
    check("notes for one habit skips blank notes",
          len(notes_for_habit(notes, "h1")) == 2)


def test_longest_note():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4 and started 5")
    add_note(notes, "h2", "2026-11-11", "A very long note indeed, longer")
    check("longest note is the longest text",
          longest_note(notes, "h1")
          == ("2026-11-12", "Finished chapter 4 and started 5"))
    add_note(notes, "h1", "2026-11-13", "Finished chapter 4 and started 5")
    check("a tie goes to the most recent note",
          longest_note(notes, "h1")[0] == "2026-11-13")
    check("a habit with no notes has no longest note",
          longest_note(notes, "h9") == ("", ""))



def test_longest_note_text():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4 and started 5")
    add_note(notes, "h2", "2026-11-11", "A very long note indeed, longer")
    check("longest note text is the longest text",
          longest_note_text(notes, "h1") == "Finished chapter 4 and started 5")
    check("another habit has its own longest text",
          longest_note_text(notes, "h2") == "A very long note indeed, longer")
    check("a habit with no notes has empty text",
          longest_note_text(notes, "h9") == "")


def test_notes_in_range():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes in range cover both days in order",
          notes_in_range(notes, "2026-11-10", "2026-11-11") ==
          [("2026-11-10", "h1", "Read chapter 3"),
           ("2026-11-10", "h2", "Watered the plants")])
    check("notes in range skip days outside it",
          notes_in_range(notes, "2026-11-12", "2026-11-12") ==
          [("2026-11-12", "h1", "Finished chapter 4")])
    check("notes in range skip blank notes",
          len(notes_in_range(notes, "2026-11-10", "2026-11-12")) == 3)
    check("an empty range has no notes",
          notes_in_range(notes, "2026-11-13", "2026-11-14") == [])


def test_notes_for_habit_this_month():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-10-31", "Too old to count")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes this month for h1 are the two in-month notes",
          notes_for_habit_this_month(notes, "h1", 2026, 11) ==
          [("2026-11-03", "Read chapter 3"),
           ("2026-11-12", "Finished chapter 4")])
    check("another habit's notes do not leak in",
          notes_for_habit_this_month(notes, "h2", 2026, 11) ==
          [("2026-11-10", "Watered the plants")])
    check("a habit with no notes this month gives []",
          notes_for_habit_this_month(notes, "h1", 2026, 12) == [])


def test_notes_in_month():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h2", "2026-11-03", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-10-31", "Too old to count")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes in the month are ordered by date then habit",
          notes_in_month(notes, 2026, 11) ==
          [("2026-11-03", "h1", "Read chapter 3"),
           ("2026-11-03", "h2", "Watered the plants"),
           ("2026-11-12", "h1", "Finished chapter 4")])
    check("notes outside the month do not count",
          notes_in_month(notes, 2026, 10) ==
          [("2026-10-31", "h1", "Too old to count")])
    check("a month with no notes gives []",
          notes_in_month({}, 2026, 11) == [])


def test_latest_note_text():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    check("the latest note text is the newest one",
          latest_note_text(notes, "h1") == "Finished chapter 4")
    check("another habit has its own latest text",
          latest_note_text(notes, "h2") == "Watered the plants")
    check("a habit with no notes has empty text",
          latest_note_text(notes, "h3") == "")


def test_notes_for_habit_this_week():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-01", "Too old to count")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes this week for h1 are the two in-window notes",
          notes_for_habit_this_week(notes, "h1", "2026-11-12") ==
          [("2026-11-10", "Read chapter 3"),
           ("2026-11-12", "Finished chapter 4")])
    check("another habit's notes do not leak in",
          notes_for_habit_this_week(notes, "h2", "2026-11-12") ==
          [("2026-11-10", "Watered the plants")])
    check("a habit with no notes this week gives []",
          notes_for_habit_this_week(notes, "h9", "2026-11-12") == [])


def test_notes_for_habit_last_7_days():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-01", "Too old to count")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes in the last 7 days for h1 are the two in-window notes",
          notes_for_habit_last_7_days(notes, "h1", "2026-11-12") ==
          [("2026-11-10", "Read chapter 3"),
           ("2026-11-12", "Finished chapter 4")])
    check("another habit's notes do not leak in",
          notes_for_habit_last_7_days(notes, "h2", "2026-11-12") ==
          [("2026-11-10", "Watered the plants")])
    check("a habit with no notes in the window gives []",
          notes_for_habit_last_7_days(notes, "h9", "2026-11-12") == [])


def test_total_notes_count():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-01", "Too old to count")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("total notes counts all four real notes",
          total_notes_count(notes) == 4)
    check("total notes is 0 with no notes",
          total_notes_count({}) == 0)
    check("total notes is 0 when only blanks exist",
          total_notes_count({"2026-11-11": {"h1": "   "}}) == 0)


def test_notes_count_this_week():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-01", "Too old to count")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes this week counts the 7-day window",
          notes_count_this_week(notes, "2026-11-12") == 3)
    check("notes this week skips blank notes",
          notes_count_this_week(notes, "2026-11-11") == 2)
    check("notes this week is 0 with no notes",
          notes_count_this_week({}, "2026-11-12") == 0)


def test_notes_count_last_7_days():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h1", "2026-11-01", "Too old to count")
    add_note(notes, "h1", "2026-11-11", "   ")
    check("notes in the last 7 days counts the window",
          notes_count_last_7_days(notes, "2026-11-12") == 3)
    check("notes in the last 7 days skips blank notes",
          notes_count_last_7_days(notes, "2026-11-11") == 2)
    check("notes in the last 7 days is 0 with no notes",
          notes_count_last_7_days({}, "2026-11-12") == 0)


def test_notes_for_habit_last_14_days():
    notes = {}
    add_note(notes, "h1", "2026-10-28", "Too old to count")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("notes in the last 14 days for h1 are the two in-window notes",
          notes_for_habit_last_14_days(notes, "h1", "2026-11-12") ==
          [("2026-11-03", "Read chapter 3"),
           ("2026-11-12", "Finished chapter 4")])
    check("another habit's notes do not leak in",
          notes_for_habit_last_14_days(notes, "h2", "2026-11-12") ==
          [("2026-11-12", "Watered the plants")])
    check("no notes in the window give []",
          notes_for_habit_last_14_days(notes, "h1", "2026-10-20") == [])


def test_notes_count_last_14_days():
    notes = {}
    add_note(notes, "h1", "2026-10-28", "Too old to count")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("counts the notes in the last 14 days",
          notes_count_last_14_days(notes, "2026-11-12") == 3)
    check("notes outside the window do not count",
          notes_count_last_14_days(notes, "2026-11-11") == 1)
    check("no notes give 0", notes_count_last_14_days({}, "2026-11-12") == 0)


def test_shortest_note_text():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h1", "2026-11-11", "Done")
    add_note(notes, "h2", "2026-11-10", "Only note")
    check("shortest note text is the shortest note",
          shortest_note_text(notes, "h1") == "Done")
    check("a habit with one note gives that note",
          shortest_note_text(notes, "h2") == "Only note")
    check("no notes give an empty text",
          shortest_note_text({}, "h1") == "")


def test_notes_on_date():
    notes = {}
    add_note(notes, "h1", "2026-11-10", "Read chapter 3")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    add_note(notes, "h1", "2026-11-11", "Finished chapter 4")
    check("notes on a date list that day's notes",
          notes_on_date(notes, "2026-11-10") ==
          [("h1", "Read chapter 3"), ("h2", "Watered the plants")])
    check("another date's notes do not leak in",
          notes_on_date(notes, "2026-11-11") ==
          [("h1", "Finished chapter 4")])
    check("a date with no notes gives []",
          notes_on_date(notes, "2026-11-12") == [])


def test_notes_for_habit_last_30_days():
    notes = {}
    add_note(notes, "h1", "2026-10-10", "Too old to count")
    add_note(notes, "h1", "2026-10-20", "In the window")
    add_note(notes, "h1", "2026-11-09", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("notes in the last 30 days for h1 are the two in-window notes",
          notes_for_habit_last_30_days(notes, "h1", "2026-11-09")
          == [("2026-10-20", "In the window"),
              ("2026-11-09", "Finished chapter 4")])
    check("another habit's notes are not included",
          notes_for_habit_last_30_days(notes, "h2", "2026-11-09")
          == [("2026-11-09", "Watered the plants")])
    check("an unknown habit has no notes",
          notes_for_habit_last_30_days(notes, "h9", "2026-11-09") == [])


def test_notes_count_last_30_days():
    notes = {}
    add_note(notes, "h1", "2026-10-28", "Too old for 14 days")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("counts the notes in the last 30 days",
          notes_count_last_30_days(notes, "2026-11-12") == 4)
    check("a note 15 days back counts in 30 days but not in 14",
          notes_count_last_14_days(notes, "2026-11-12") == 3)
    check("no notes means 0",
          notes_count_last_30_days({}, "2026-11-12") == 0)


def test_earliest_note_text():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    check("the earliest note text is the oldest one",
          earliest_note_text(notes, "h1") == "Read chapter 3")
    check("another habit's earliest note is separate",
          earliest_note_text(notes, "h2") == "Watered the plants")
    check("a habit with no notes has no text",
          earliest_note_text(notes, "h9") == "")


def test_earliest_note():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    check("the earliest note is the oldest one",
          earliest_note(notes, "h1") == ("2026-11-03", "Read chapter 3"))
    check("another habit's earliest note is separate",
          earliest_note(notes, "h2") == ("2026-11-10", "Watered the plants"))
    check("a habit with no notes has no earliest note",
          earliest_note(notes, "h9") == ("", ""))


def test_latest_note_date():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    check("the latest note date is the newest one",
          latest_note_date(notes, "h1") == "2026-11-12")
    check("another habit's latest note date is separate",
          latest_note_date(notes, "h2") == "2026-11-10")
    check("a habit with no notes has no latest note date",
          latest_note_date(notes, "h9") == "")


def test_notes_this_week():
    notes = {}
    add_note(notes, "h1", "2026-11-23", "Read chapter 3")
    add_note(notes, "h1", "2026-11-22", "Old note")
    add_note(notes, "h2", "2026-11-28", "Watered the plants")
    check("lists the notes of the calendar week",
          notes_this_week(notes, "2026-11-28")
          == [("2026-11-23", "h1", "Read chapter 3"),
              ("2026-11-28", "h2", "Watered the plants")])
    check("only Monday's note counts on a Monday",
          notes_this_week(notes, "2026-11-23")
          == [("2026-11-23", "h1", "Read chapter 3")])
    check("no notes this week means an empty list",
          notes_this_week({}, "2026-11-28") == [])


def test_notes_this_week_count():
    notes = {}
    add_note(notes, "h1", "2026-11-23", "Read chapter 3")
    add_note(notes, "h1", "2026-11-22", "Old note")
    add_note(notes, "h2", "2026-11-28", "Watered the plants")
    check("counts the notes of the calendar week",
          notes_this_week_count(notes, "2026-11-28") == 2)
    check("only Monday's note counts on a Monday",
          notes_this_week_count(notes, "2026-11-23") == 1)
    check("no notes this week means 0",
          notes_this_week_count({}, "2026-11-28") == 0)


def test_longest_note_for_habit():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Short")
    add_note(notes, "h1", "2026-11-12", "A much longer note here")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    check("reads the longest note for the habit",
          longest_note_for_habit(notes, "h1") == "A much longer note here")
    check("another habit's longest note is separate",
          longest_note_for_habit(notes, "h2") == "Watered the plants")
    check("a habit with no notes has no longest note",
          longest_note_for_habit(notes, "h9") == "")


def test_notes_for_habit_today():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("lists the habit's notes for the day",
          notes_for_habit_today(notes, "h1", "2026-11-12")
          == [("2026-11-12", "Finished chapter 4")])
    check("another day's notes are not listed",
          notes_for_habit_today(notes, "h1", "2026-11-03")
          == [("2026-11-03", "Read chapter 3")])
    check("a habit with no notes that day has none",
          notes_for_habit_today(notes, "h9", "2026-11-12") == [])


def test_notes_this_month():
    notes = {}
    add_note(notes, "h1", "2026-11-23", "Read chapter 3")
    add_note(notes, "h1", "2026-10-22", "Old note")
    add_note(notes, "h2", "2026-11-28", "Watered the plants")
    check("lists the notes of the calendar month",
          notes_this_month(notes, 2026, 11)
          == [("2026-11-23", "h1", "Read chapter 3"),
              ("2026-11-28", "h2", "Watered the plants")])
    check("notes from another month are listed for that month",
          notes_this_month(notes, 2026, 10)
          == [("2026-10-22", "h1", "Old note")])
    check("no notes this month means an empty list",
          notes_this_month({}, 2026, 11) == [])


def test_notes_this_month_count():
    notes = {}
    add_note(notes, "h1", "2026-11-23", "Read chapter 3")
    add_note(notes, "h1", "2026-10-22", "Old note")
    add_note(notes, "h2", "2026-11-28", "Watered the plants")
    check("counts the notes of the calendar month",
          notes_this_month_count(notes, 2026, 11) == 2)
    check("notes from another month count for that month",
          notes_this_month_count(notes, 2026, 10) == 1)
    check("no notes this month means 0",
          notes_this_month_count({}, 2026, 11) == 0)


def test_shortest_note_for_habit():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Short")
    add_note(notes, "h1", "2026-11-12", "A much longer note here")
    add_note(notes, "h2", "2026-11-10", "Watered the plants")
    check("reads the shortest note for the habit",
          shortest_note_for_habit(notes, "h1") == "Short")
    check("another habit's shortest note is separate",
          shortest_note_for_habit(notes, "h2") == "Watered the plants")
    check("a habit with no notes has no shortest note",
          shortest_note_for_habit(notes, "h9") == "")


def test_first_note_for_habit():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("reads the first note for the habit",
          first_note_for_habit(notes, "h1") == "Read chapter 3")
    check("another habit's first note is separate",
          first_note_for_habit(notes, "h2") == "Watered the plants")
    check("a habit with no notes has no first note",
          first_note_for_habit(notes, "h9") == "")


def test_notes_last_7_days():
    notes = {}
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 7 days",
          notes_last_7_days(notes, "2026-11-09")
          == [("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a note a week back is outside the window",
          notes_last_7_days(notes, "2026-11-08")
          == [("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4")])
    check("no notes in the window means an empty list",
          notes_last_7_days({}, "2026-11-09") == [])


def test_notes_last_7_days_count():
    notes = {}
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("counts the notes of the last 7 days",
          notes_last_7_days_count(notes, "2026-11-09") == 3)
    check("a window ending earlier counts fewer notes",
          notes_last_7_days_count(notes, "2026-11-02") == 1)
    check("no notes in the window means 0",
          notes_last_7_days_count({}, "2026-11-09") == 0)


def test_last_note_for_habit():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("reads the last note for the habit",
          last_note_for_habit(notes, "h1") == "Finished chapter 4")
    check("another habit's last note is separate",
          last_note_for_habit(notes, "h2") == "Watered the plants")
    check("a habit with no notes has no last note",
          last_note_for_habit(notes, "h9") == "")


def test_notes_last_30_days():
    notes = {}
    add_note(notes, "h1", "2026-10-09", "Very old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 30 days",
          notes_last_30_days(notes, "2026-11-09")
          == [("2026-11-01", "h1", "Old note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a note a month back is outside the window",
          notes_last_30_days(notes, "2026-11-08")
          == [("2026-11-01", "h1", "Old note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4")])
    check("no notes in the window means an empty list",
          notes_last_30_days({}, "2026-11-09") == [])


def test_notes_last_30_days_count():
    notes = {}
    add_note(notes, "h1", "2026-10-09", "Very old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("counts the notes of the last 30 days",
          notes_last_30_days_count(notes, "2026-11-09") == 4)
    check("a window ending earlier counts fewer notes",
          notes_last_30_days_count(notes, "2026-11-08") == 3)
    check("no notes in the window means 0",
          notes_last_30_days_count({}, "2026-11-09") == 0)


def test_last_note_date_for_habit():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-12", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-12", "Watered the plants")
    check("reads the latest note date for the habit",
          last_note_date_for_habit(notes, "h1") == "2026-11-12")
    check("another habit's latest note date is separate",
          last_note_date_for_habit(notes, "h2") == "2026-11-12")
    check("a habit with no notes has no last note date",
          last_note_date_for_habit(notes, "h9") == "")


def test_notes_last_60_days():
    notes = {}
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 60 days",
          notes_last_60_days(notes, "2026-11-09")
          == [("2026-09-11", "h1", "Old note"),
              ("2026-11-01", "h1", "Old note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a window ending in October only holds the September notes",
          notes_last_60_days(notes, "2026-10-20")
          == [("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note")])
    check("no notes in the window means an empty list",
          notes_last_60_days({}, "2026-11-09") == [])


def test_notes_last_60_days_count():
    notes = {}
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("counts the notes of the last 60 days",
          notes_last_60_days_count(notes, "2026-11-09") == 5)
    check("a window ending earlier counts fewer notes",
          notes_last_60_days_count(notes, "2026-10-20") == 2)
    check("no notes in the window means 0",
          notes_last_60_days_count({}, "2026-11-09") == 0)


def test_notes_this_year_count():
    notes = {}
    add_note(notes, "h1", "2025-12-31", "Last year's note")
    add_note(notes, "h1", "2026-01-05", "New year note")
    add_note(notes, "h1", "2026-11-09", "Watered the plants")
    check("counts the notes written this year",
          notes_this_year_count(notes, 2026) == 2)
    check("another year counts separately",
          notes_this_year_count(notes, 2025) == 1)
    check("no notes in the year means 0",
          notes_this_year_count({}, 2026) == 0)


def test_notes_last_90_days():
    notes = {}
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 90 days",
          notes_last_90_days(notes, "2026-11-09")
          == [("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note"),
              ("2026-11-01", "h1", "Old note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a window ending in October only holds the September notes",
          notes_last_90_days(notes, "2026-10-20")
          == [("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note")])
    check("no notes in the window means []",
          notes_last_90_days({}, "2026-11-09") == [])


def test_notes_last_90_days_count():
    notes = {}
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("counts the notes of the last 90 days",
          notes_last_90_days_count(notes, "2026-11-09") == 6)
    check("a window ending earlier counts fewer notes",
          notes_last_90_days_count(notes, "2026-10-20") == 2)
    check("no notes in the window means 0",
          notes_last_90_days_count({}, "2026-11-09") == 0)


def test_notes_last_120_days():
    notes = {}
    add_note(notes, "h1", "2026-07-20", "Summer note")
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 120 days",
          notes_last_120_days(notes, "2026-11-09")
          == [("2026-07-20", "h1", "Summer note"),
              ("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note"),
              ("2026-11-01", "h1", "Old note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a window ending in October holds the summer and September notes",
          notes_last_120_days(notes, "2026-10-20")
          == [("2026-07-20", "h1", "Summer note"),
              ("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note")])
    check("no notes in the window means []",
          notes_last_120_days({}, "2026-11-09") == [])


def test_notes_last_180_days():
    notes = {}
    add_note(notes, "h1", "2026-06-01", "Summer note")
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 180 days",
          notes_last_180_days(notes, "2026-11-09")
          == [("2026-06-01", "h1", "Summer note"),
              ("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note"),
              ("2026-11-01", "h1", "Old note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a window ending in October holds the summer and September notes",
          notes_last_180_days(notes, "2026-10-20")
          == [("2026-06-01", "h1", "Summer note"),
              ("2026-09-10", "h1", "Very old note"),
              ("2026-09-11", "h1", "Old note")])
    check("no notes in the window means []",
          notes_last_180_days({}, "2026-11-09") == [])


def test_notes_last_180_days_count():
    notes = {}
    add_note(notes, "h1", "2026-06-01", "Summer note")
    add_note(notes, "h1", "2026-09-10", "Very old note")
    add_note(notes, "h1", "2026-09-11", "Old note")
    add_note(notes, "h1", "2026-11-01", "Old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("counts the notes of the last 180 days",
          notes_last_180_days_count(notes, "2026-11-09") == 7)
    check("a window ending earlier counts fewer notes",
          notes_last_180_days_count(notes, "2026-10-20") == 3)
    check("no notes in the window means 0",
          notes_last_180_days_count({}, "2026-11-09") == 0)


def test_notes_last_365_days():
    notes = {}
    add_note(notes, "h1", "2025-12-01", "Last year note")
    add_note(notes, "h1", "2025-11-05", "Too old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 365 days",
          notes_last_365_days(notes, "2026-11-09")
          == [("2025-12-01", "h1", "Last year note"),
              ("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a window ending in October holds the November and December notes",
          notes_last_365_days(notes, "2026-10-20")
          == [("2025-11-05", "h1", "Too old note"),
              ("2025-12-01", "h1", "Last year note")])
    check("no notes in the window means []",
          notes_last_365_days({}, "2026-11-09") == [])


def test_notes_last_14_days():
    notes = {}
    add_note(notes, "h1", "2026-10-20", "Too old note")
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    check("lists the notes of the last 14 days",
          notes_last_14_days(notes, "2026-11-09")
          == [("2026-11-03", "h1", "Read chapter 3"),
              ("2026-11-08", "h1", "Finished chapter 4"),
              ("2026-11-09", "h2", "Watered the plants")])
    check("a window ending in October holds only the October note",
          notes_last_14_days(notes, "2026-10-25")
          == [("2026-10-20", "h1", "Too old note")])
    check("no notes in the window means []",
          notes_last_14_days({}, "2026-11-09") == [])


def test_notes_count_last_120_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-08-05", "Old summer note")
    add_note(notes, "h1", "2026-06-15", "Too old note")
    check("counts the notes of the last 120 days",
          notes_count_last_120_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes",
          notes_count_last_120_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0",
          notes_count_last_120_days({}, "2026-11-09") == 0)


def test_notes_count_last_180_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-06-15", "Old summer note")
    add_note(notes, "h1", "2026-05-01", "Too old note")
    check("counts the notes of the last 180 days",
          notes_count_last_180_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes",
          notes_count_last_180_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0",
          notes_count_last_180_days({}, "2026-11-09") == 0)


def test_notes_count_last_60_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-09-01", "Too old note")
    check("counts the notes of the last 60 days",
          notes_count_last_60_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes",
          notes_count_last_60_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0",
          notes_count_last_60_days({}, "2026-11-09") == 0)


def test_notes_count_last_90_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-08-01", "Too old note")
    check("counts the notes of the last 90 days",
          notes_count_last_90_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes",
          notes_count_last_90_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0",
          notes_count_last_90_days({}, "2026-11-09") == 0)


def test_notes_count_last_150_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 150 days",
          notes_count_last_150_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes",
          notes_count_last_150_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0",
          notes_count_last_150_days({}, "2026-11-09") == 0)


def test_notes_count_last_240_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 240 days",
          notes_count_last_240_days(notes, "2026-11-09") == 5)
    check("an earlier window end counts fewer notes",
          notes_count_last_240_days(notes, "2026-11-05") == 3)
    check("no notes in the window means 0",
          notes_count_last_240_days({}, "2026-11-09") == 0)


def test_notes_count_last_300_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 300 days",
          notes_count_last_300_days(notes, "2026-11-09") == 5)
    check("an earlier window end counts fewer notes",
          notes_count_last_300_days(notes, "2026-11-05") == 3)
    check("no notes in the window means 0",
          notes_count_last_300_days({}, "2026-11-09") == 0)


def test_notes_count_last_365_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 365 days",
          notes_count_last_365_days(notes, "2026-11-09") == 5)
    check("an earlier window end counts fewer notes",
          notes_count_last_365_days(notes, "2026-11-05") == 3)
    check("no notes in the window means 0",
          notes_count_last_365_days({}, "2026-11-09") == 0)


def test_notes_count_last_21_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 21 days",
          notes_count_last_21_days(notes, "2026-11-09") == 3)
    check("an earlier window end counts fewer notes",
          notes_count_last_21_days(notes, "2026-11-05") == 1)
    check("no notes in the window means 0",
          notes_count_last_21_days({}, "2026-11-09") == 0)


def test_notes_count_last_45_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 45 days",
          notes_count_last_45_days(notes, "2026-11-09") == 3)
    check("an earlier window end counts fewer notes",
          notes_count_last_45_days(notes, "2026-11-05") == 1)
    check("no notes in the window means 0",
          notes_count_last_45_days({}, "2026-11-09") == 0)


def test_notes_count_last_75_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 75 days",
          notes_count_last_75_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes",
          notes_count_last_75_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0",
          notes_count_last_75_days({}, "2026-11-09") == 0)


def test_notes_count_last_28_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 28 days", notes_count_last_28_days(notes, "2026-11-09") == 3)
    check("an earlier window end counts fewer notes", notes_count_last_28_days(notes, "2026-11-05") == 1)
    check("no notes in the window means 0", notes_count_last_28_days({}, "2026-11-09") == 0)


def test_notes_count_last_100_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 100 days", notes_count_last_100_days(notes, "2026-11-09") == 4)
    check("an earlier window end counts fewer notes", notes_count_last_100_days(notes, "2026-11-05") == 2)
    check("no notes in the window means 0", notes_count_last_100_days({}, "2026-11-09") == 0)


def test_notes_count_last_35_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 35 days", notes_count_last_35_days(notes, "2026-11-09") == 3)
    check("an earlier window end counts fewer notes", notes_count_last_35_days(notes, "2026-11-05") == 1)
    check("no notes in the window means 0", notes_count_last_35_days({}, "2026-11-09") == 0)


def test_notes_count_last_200_days():
    notes = {}
    add_note(notes, "h1", "2026-11-03", "Read chapter 3")
    add_note(notes, "h1", "2026-11-08", "Finished chapter 4")
    add_note(notes, "h2", "2026-11-09", "Watered the plants")
    add_note(notes, "h1", "2026-09-15", "Autumn note")
    add_note(notes, "h1", "2026-05-01", "Spring note")
    check("counts the notes of the last 200 days", notes_count_last_200_days(notes, "2026-11-09") == 5)
    check("an earlier window end counts fewer notes", notes_count_last_200_days(notes, "2026-11-05") == 3)
    check("no notes in the window means 0", notes_count_last_200_days({}, "2026-11-09") == 0)


if __name__ == "__main__":
    main()
    test_latest_note()
    test_notes_for_day()
    test_count_notes_for_day()
    test_find_notes()
    test_notes_for_habit()
    test_longest_note()
    test_longest_note_text()
    test_notes_in_range()
    test_notes_count_this_week()
    test_notes_count_last_7_days()
    test_notes_for_habit_this_week()
    test_notes_for_habit_last_7_days()
    test_notes_for_habit_this_month()
    test_notes_in_month()
    test_latest_note_text()
    test_total_notes_count()
    test_notes_for_habit_last_14_days()
    test_notes_count_last_14_days()
    test_shortest_note_text()
    test_notes_on_date()
    test_notes_for_habit_last_30_days()
    test_notes_count_last_30_days()
    test_earliest_note_text()
    test_earliest_note()
    test_latest_note_date()
    test_notes_this_week()
    test_notes_this_week_count()
    test_longest_note_for_habit()
    test_notes_for_habit_today()
    test_notes_this_month()
    test_notes_this_month_count()
    test_shortest_note_for_habit()
    test_first_note_for_habit()
    test_notes_last_7_days()
    test_notes_last_7_days_count()
    test_last_note_for_habit()
    test_notes_last_30_days()
    test_notes_last_30_days_count()
    test_last_note_date_for_habit()
    test_notes_last_60_days()
    test_notes_last_60_days_count()
    test_notes_this_year_count()
    test_notes_last_90_days()
    test_notes_last_90_days_count()
    test_notes_last_120_days()
    test_notes_last_180_days()
    test_notes_last_180_days_count()
    test_notes_last_365_days()
    test_notes_last_14_days()
    test_notes_count_last_120_days()
    test_notes_count_last_180_days()
    test_notes_count_last_60_days()
    test_notes_count_last_90_days()
    test_notes_count_last_150_days()
    test_notes_count_last_240_days()
    test_notes_count_last_300_days()
    test_notes_count_last_365_days()
    test_notes_count_last_21_days()
    test_notes_count_last_45_days()
    test_notes_count_last_75_days()
    test_notes_count_last_28_days()
    test_notes_count_last_100_days()
    test_notes_count_last_35_days()
    test_notes_count_last_200_days()
    print(f"{PASSED} tests passed")
