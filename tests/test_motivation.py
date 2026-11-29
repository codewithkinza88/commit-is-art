"""Plain-script tests for app.motivation (pytest is not installed here).

Run:  python3 tests/test_motivation.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.motivation import (comeback_message, evening_message,  # noqa: E402
                            afternoon_message, message_for_percent,
                            morning_message,
                            nightly_message, streak_message, weekly_cheer,
                            welcome_message)

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def test_message_for_percent():
    check("100% is perfect", "Perfect" in message_for_percent(100))
    check("80% is close to perfect", "close" in message_for_percent(80))
    check("50% is halfway", "Halfway" in message_for_percent(50))
    check("0% is a fresh seed", "fresh seed" in message_for_percent(0))
    check("percent over 100 is clamped", "Perfect" in message_for_percent(150))


def test_nightly_message():
    summary = {"percent": 100, "total_minutes": 90}
    check("nightly perfect day mentions minutes",
          "90 minutes" in nightly_message(summary))
    check("nightly empty day still has a message",
          len(nightly_message({"percent": 0, "total_minutes": 0})) > 0)


def test_streak_message():
    check("7-day streak mentions a week", "week" in streak_message(7))
    check("3-day streak mentions streak", "streak" in streak_message(3))
    check("0 streak encourages starting", "start" in streak_message(0))


def test_morning_message():
    check("morning with no habits suggests planting one",
          "plant" in morning_message(0, 0))
    check("morning all done celebrates",
          "All done" in morning_message(3, 3))
    check("morning none done counts the habits to water",
          "3 habits" in morning_message(0, 3))
    check("morning partly done shows the count",
          "1 of 3" in morning_message(1, 3))


def test_evening_message():
    check("evening all done celebrates the garden",
          "blooming" in evening_message(3, 3))
    check("evening none done looks to tomorrow",
          "fresh start" in evening_message(0, 3))
    check("evening partly done shows the count",
          "1 of 3" in evening_message(1, 3))
    check("evening with no habits mentions a fresh seed",
          "fresh seed" in evening_message(0, 0))


def test_comeback_message():
    check("comeback with no days away is a fresh start",
          "fresh start" in comeback_message(0))
    check("comeback after one day missed you",
          "missed you" in comeback_message(1))
    check("comeback after three days names the count",
          "3 days away" in comeback_message(3))
    check("comeback after a week waits patiently",
          "7 days away" in comeback_message(7)
          and "waiting" in comeback_message(7))


def test_weekly_cheer():
    check("a met weekly goal celebrates",
          "met" in weekly_cheer(300, 300))
    check("over halfway mentions halfway",
          "halfway" in weekly_cheer(180, 300))
    check("a little progress mentions the minutes",
          "60" in weekly_cheer(60, 300))
    check("no minutes yet mentions the goal",
          "300" in weekly_cheer(0, 300))
    check("no goal set still cheers the minutes",
          "45" in weekly_cheer(45, 0))


def test_welcome_message():
    check("a new habit is welcomed by name",
          welcome_message("Study") == "Welcome to the garden, Study! 🌱")
    check("a name with spaces is trimmed",
          welcome_message("  Read  ") == "Welcome to the garden, Read! 🌱")
    check("a blank name gets a plain welcome",
          welcome_message("   ") == "Welcome to the garden — a new seed is planted! 🌱")


def test_afternoon_message():
    check("no habits yet gets the fresh-seed message",
          afternoon_message(0, 0)
          == "No habits yet — the afternoon is a fresh seed. 🌱")
    check("all done gets the blooming-afternoon message",
          afternoon_message(2, 2)
          == "Every habit done — enjoy a blooming afternoon! 🌸")
    check("none done yet gets the grow message",
          afternoon_message(0, 3)
          == "Nothing ticked yet — the afternoon is yours to grow! 🌱")
    check("part done names the count",
          afternoon_message(1, 3)
          == "1 of 3 done — a lovely afternoon's growing! 🪴")


if __name__ == "__main__":
    test_message_for_percent()
    test_nightly_message()
    test_streak_message()
    test_morning_message()
    test_evening_message()
    test_comeback_message()
    test_weekly_cheer()
    test_welcome_message()
    test_afternoon_message()
    print(f"{PASSED} tests passed")
