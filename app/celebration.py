"""Milestone celebration messages (pure logic, no Flet).

Different from daily motivation messages: these fire when a streak
reaches a milestone number of days.
"""

MILESTONES = {7: "One whole week! 🌸",
              14: "Two weeks strong! 🌷",
              30: "A full month of blooming! 🌻",
              100: "One hundred days — a real garden! 🌳"}


# Milestones for current streaks across the whole garden.
STREAK_MILESTONES = (7, 30, 90, 365)


def milestone_message(streak):
    """Celebration text when streak hits a milestone, else ''."""
    return MILESTONES.get(int(streak or 0), "")


def is_milestone(streak):
    """True when the streak is a milestone day."""
    return int(streak or 0) in MILESTONES


def milestones_reached(streak):
    """Milestone streaks already reached, smallest first.

    The MILESTONES keys (7/14/30/100) at or below the streak —
    [] when the streak has not reached any milestone yet.
    """
    streak = max(0, int(streak or 0))
    return sorted(m for m in MILESTONES if m <= streak)


def days_to_next_milestone(streak):
    """(milestone, days_left) until the next milestone streak.

    Returns None when the streak is already past the last milestone
    (100 days). A streak sitting exactly on a milestone points at
    the next one.
    """
    streak = max(0, int(streak or 0))
    for milestone in sorted(MILESTONES):
        if milestone > streak:
            return milestone, milestone - streak
    return None


def next_milestone_streak(streak):
    """The next milestone streak above the current one.

    The smallest MILESTONES key above the streak (7/14/30/100);
    None when the streak is already past 100.
    """
    streak = max(0, int(streak or 0))
    for milestone in sorted(MILESTONES):
        if milestone > streak:
            return milestone
    return None


def celebration_for(streak):
    """{"emoji", "message"} celebrating a streak.

    A milestone streak (7/14/30/100) gets its milestone_message;
    any other streak gets "N days and growing!". The emoji is
    always the garden stage emoji for the streak, so a week-long
    streak blooms 🌷 and a fresh one sprouts 🌱.
    """
    from app.garden import growth_stage

    streak = max(0, int(streak or 0))
    emoji = growth_stage(streak)["emoji"]
    if is_milestone(streak):
        message = milestone_message(streak)
    else:
        message = (f"{streak} day{'s' if streak != 1 else ''} "
                   "and growing!")
    return {"emoji": emoji, "message": message}


def celebration_message(streak):
    """One-line celebration message for a streak.

    The milestone text on a milestone day, else "N days and
    growing!" — the message part of celebration_for, for places
    that only need the words.
    """
    return celebration_for(streak)["message"]


def next_milestone_message(streak):
    """A cheery line naming the next milestone and the days to go.

    "" (empty) when the streak is already at the highest milestone
    — there is nothing bigger to aim for.
    """
    streak = max(0, int(streak or 0))
    for milestone in sorted(MILESTONES):
        if streak < milestone:
            return (f"🎯 {milestone - streak} more day(s) to a "
                    f"{milestone}-day streak!")
    return ""

def milestones_count(streak):
    """How many milestones a streak has reached (0 when none yet).

    The count form of milestones_reached.
    """
    return len(milestones_reached(streak))

def streak_milestones_reached(logs, habits, end_date=None):
    """(name, milestone) pairs for streaks at 7/30/90/365 days.

    One pair per milestone a habit's current streak has reached,
    in creation order with milestones ascending; [] when no
    streak has reached a milestone (or there are no habits).
    """
    from app.tracker import current_streak

    reached = []
    for habit in (habits or []):
        streak = current_streak(logs, habit, end_date=end_date)
        for milestone in STREAK_MILESTONES:
            if streak >= milestone:
                reached.append((habit.get("name", ""), milestone))
    return reached
