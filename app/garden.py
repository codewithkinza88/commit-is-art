"""Garden growth stages (pure logic, no Flet).

Each habit is a plant. Its stage grows with its streak of consecutive
completed days, and ticking it today gives it a little boost.
"""

import hashlib

# (minimum streak, stage key, emoji, label, message)
_STAGES = [
    (7, "full_bloom", "🌷", "Full bloom!", "A beautiful flower — a whole week strong!"),
    (4, "blooming", "🌸", "Blooming", "Your plant is blooming, keep watering it!"),
    (2, "growing", "🪴", "Growing", "Growing nicely — two days and counting!"),
    (1, "sprout", "🌿", "Sprout", "A little sprout appeared!"),
    (0, "seed", "🌱", "Seed", "A tiny seed, waiting for its first day of care."),
]


# Flowers per stage — proper flowers that grow in number as the plant
# blooms, so opening the Garden shows lots of flowers at once instead
# of one emoji on a green card. A seed is still just a seed (honest),
# but from the first sprout there are real flowers.
FLOWERS_BY_STAGE = {
    "seed": "🌱",
    "sprout": "🌿🌸",
    "growing": "🌿🌸🌷",
    "blooming": "🌸🌷🌼🌸🌷",
    "full_bloom": "🌷🌸🌼🌺🌻🌷🌸",
}


def flowers_for_stage(stage):
    """The flower row for a growth stage (more flowers as it blooms)."""
    return FLOWERS_BY_STAGE.get(stage or "seed", "🌱")


# One flower per plant — every plant gets its own flower, picked
# deterministically from its habit id and stage (never random at
# runtime), so the same plant always shows the same flower and
# different plants show different flowers.
_FLOWERS = ("🌷", "🌸", "🌼", "🌻", "🌺", "💐")


def flower_for(stage, habit_id):
    """A plant's own flower.

    A seed is still just a seed (honest); from the first sprout the
    flower is picked by hashing the habit id together with the stage,
    so it is stable for the same plant and varies across plants.
    """
    if (stage or "seed") == "seed":
        return "🌱"
    key = f"{habit_id}:{stage}".encode("utf-8")
    index = int(hashlib.md5(key).hexdigest(), 16) % len(_FLOWERS)
    return _FLOWERS[index]


FLOWER_BED_CAP = 40


def flower_bed(plants):
    """One big flower row for the whole garden — lots of flowers.

    Takes the plant dicts from plant_for / garden_summary: one flower
    per streak day per plant (at least one per plant, so even a new
    garden blooms), plus 3 extra for a blooming plant and 5 extra for
    one in full bloom. Capped at 40 flowers so the row stays a row.
    Empty when there are no plants.
    """
    flowers = []
    for plant in (plants or []):
        stage = plant.get("stage") or "seed"
        count = max(1, int(plant.get("streak") or 0))
        if stage == "blooming":
            count += 3
        elif stage == "full_bloom":
            count += 5
        flowers.append(flower_for(stage, plant.get("habit_id")) * count)
    return "".join(flowers)[:FLOWER_BED_CAP]


def flower_count(habits, logs, date_str):
    """How many flowers the whole garden is showing on a date.

    Same count as flower_bed() but without the 40-flower display cap:
    one flower per streak day per plant (at least one per plant), plus
    3 extra for a blooming plant and 5 extra for one in full bloom.
    0 when there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    total = 0
    for plant in plants:
        count = max(1, int(plant.get("streak") or 0))
        if plant.get("stage") == "blooming":
            count += 3
        elif plant.get("stage") == "full_bloom":
            count += 5
        total += count
    return total


def count_seeds(habits, logs, date_str):
    """How many plants are still seeds on a date.

    A seed is the 0-streak stage: the habit has never been done
    (or its streak broke and it has not been ticked today). Mirror
    of count_blooming, for the other end of the garden. 0 when
    there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "seed")


def count_sprouts(habits, logs, date_str):
    """How many plants are sprouts on a date.

    A sprout is the 1-streak stage: the habit was ticked today or
    has a 1-day streak. Mirror of count_seeds and count_blooming.
    0 when there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "sprout")


def average_stage_progress(habits, logs, date_str):
    """Mean growth progress across all plants on a date (0.0-1.0).

    stage_progress is 0.0 at the start of a stage and 1.0 in full
    bloom, so this is how far the whole garden has grown on
    average. 0.0 when there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    if not plants:
        return 0.0
    return round(sum(stage_progress(p["streak"]) for p in plants)
                 / len(plants), 2)


def count_blooming(habits, logs, date_str):
    """How many plants are blooming or in full bloom on a date.

    A plant counts once its streak reaches the blooming stage (4 days)
    — a sprout or a growing plant does not count yet. 0 when there
    are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") in ("blooming", "full_bloom"))


def count_full_bloom(habits, logs, date_str):
    """How many plants are in full bloom on a date.

    Full bloom is the 7-day streak stage — the garden's proudest
    plants. Mirror of count_blooming, but only the top stage
    counts. 0 when there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "full_bloom")


def count_growing(habits, logs, date_str):
    """How many plants are at the growing stage on a date.

    Growing is the 2-day streak stage: past a sprout, not yet
    blooming. Mirror of count_seeds and count_sprouts. 0 when
    there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "growing")


def plants_at_stage(habits, logs, date_str, stage):
    """Names of the plants at one growth stage on a date.

    Creation order is kept; [] when no plant sits at that stage
    (or there are no habits, or the stage name is unknown).
    Handy for naming the garden's full-bloom stars.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return [plant["name"] for plant in plants
            if plant.get("stage") == (stage or "")]


def names_in_full_bloom(habits, logs, date_str):
    """Names of the plants in full bloom on a date.

    Wrapper over plants_at_stage with "full_bloom"; [] when no
    plant has reached full bloom (or there are no habits).
    """
    return plants_at_stage(habits, logs, date_str, "full_bloom")


def names_blooming(habits, logs, date_str):
    """Names of the plants at the blooming stage on a date.

    Wrapper over plants_at_stage with "blooming"; [] when no
    plant is blooming (or there are no habits).
    """
    return plants_at_stage(habits, logs, date_str, "blooming")


def names_sprouts(habits, logs, date_str):
    """Names of the plants at the sprout stage on a date.

    Wrapper over plants_at_stage with "sprout"; [] when no plant
    is sprouting (or there are no habits).
    """
    return plants_at_stage(habits, logs, date_str, "sprout")


def names_growing(habits, logs, date_str):
    """Names of the plants at the growing stage on a date.

    Wrapper over plants_at_stage with "growing"; [] when no
    plant is growing (or there are no habits).
    """
    return plants_at_stage(habits, logs, date_str, "growing")


def garden_stage_names(habits, logs, date_str):
    """Stage names present in the garden, in growth order.

    Seed first, full bloom last; only the stages that have at
    least one plant. [] when there are no habits.
    """
    stages = ["seed", "sprout", "growing", "blooming", "full_bloom"]
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    present = {plant.get("stage") for plant in plants}
    return [stage for stage in stages if stage in present]


def growth_stage(streak, done_today=False):
    """Stage for a habit from its streak (and today's tick).

    A tick today counts as one day of growth even before a streak exists,
    so a brand-new habit ticked today shows as a sprout, not a seed.
    Returns {"stage", "emoji", "label", "message"}.
    """
    effective = max(int(streak or 0), 1 if done_today else 0)
    for minimum, stage, emoji, label, message in _STAGES:
        if effective >= minimum:
            return {"stage": stage, "emoji": emoji, "label": label,
                    "message": message}
    return {"stage": "seed", "emoji": "🌱", "label": "Seed",
            "message": "A tiny seed, waiting for its first day of care."}


def days_to_next_stage(streak):
    """Days until the plant reaches its next growth stage.

    0 when the plant is already in full bloom (the last stage).
    """
    streak = max(0, int(streak or 0))
    for minimum, _stage, _emoji, _label, _message in reversed(_STAGES):
        if minimum > streak:
            return minimum - streak
    return 0


# Growth thresholds: seed 0, sprout 1, growing 2, blooming 4, full bloom 7.
_STAGE_THRESHOLDS = [0, 1, 2, 4, 7]


def stage_progress(streak):
    """How far a plant is toward its next growth stage (0.0-1.0).

    0.0 at the start of a stage, 1.0 once it is in full bloom.
    """
    streak = max(0, int(streak or 0))
    if streak >= _STAGE_THRESHOLDS[-1]:
        return 1.0
    for prev, nxt in zip(_STAGE_THRESHOLDS, _STAGE_THRESHOLDS[1:]):
        if prev <= streak < nxt:
            return (streak - prev) / (nxt - prev)
    return 0.0


def plant_for(habit, logs, date_str):
    """Full garden entry for one habit on a date."""
    from app.tracker import current_streak, is_done
    from datetime import date as _date
    end = _date.fromisoformat(date_str)
    streak = current_streak(logs, habit, end_date=end)
    done_today = is_done(logs, habit, date_str)
    stage = growth_stage(streak, done_today)
    return {
        "habit_id": habit["id"],
        "name": habit["name"],
        "icon": habit.get("icon", "🌱"),
        "colour": habit.get("colour", "#BDE0FE"),
        "streak": streak,
        "done_today": done_today,
        "flowers": flowers_for_stage(stage["stage"]),
        **stage,
    }


def next_habit_to_water(habits, logs, date_str):
    """First habit (in creation order) not yet done on a date.

    Returns None when every habit is done (or there are no habits).
    """
    from app.tracker import is_done
    for habit in (habits or []):
        if not is_done(logs, habit, date_str):
            return habit
    return None


def plant_of_the_day(habits, logs, date_str):
    """The garden's spotlight plant: the longest streak among plants
    not yet done today — or the longest streak overall when every
    plant is already watered. None when there are no habits.

    Ties go to the plant first in creation order.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    if not plants:
        return None
    waiting = [p for p in plants if not p["done_today"]]
    pool = waiting if waiting else plants
    return max(pool, key=lambda p: p["streak"])


def plant_with_longest_streak(habits, logs, date_str):
    """The plant with the longest current streak (first-created wins
    ties). None when there are no habits.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    if not plants:
        return None
    return max(plants, key=lambda p: p["streak"])


def plants_by_stage(habits, logs, date_str):
    """How many plants sit at each growth stage on a date.

    Only stages with at least one plant are included.
    """
    counts = {}
    for habit in (habits or []):
        stage = plant_for(habit, logs, date_str)["stage"]
        counts[stage] = counts.get(stage, 0) + 1
    return counts


def total_plants(habits):
    """How many plants are in the garden (0 when there are no habits)."""
    return len(habits or [])


def counts_text(counts):
    """One short line of how many plants sit at each stage.

    Example: "🌱 2 seeds • 🌿 1 sprout • 🌸 1 blooming".
    With no plants at all: "No plants yet 🌱".
    """
    words = {
        "seed": ("seed", "seeds"),
        "sprout": ("sprout", "sprouts"),
        "growing": ("growing", "growing"),
        "blooming": ("blooming", "blooming"),
        "full_bloom": ("in full bloom", "in full bloom"),
    }
    parts = []
    for _minimum, stage, emoji, _label, _message in reversed(_STAGES):
        n = (counts or {}).get(stage, 0)
        if n:
            singular, plural = words[stage]
            parts.append(f"{emoji} {n} {singular if n == 1 else plural}")
    return " • ".join(parts) if parts else "No plants yet 🌱"


def empty_garden_message():
    """Friendly message shown when there are no habits (no plants) yet."""
    return "Your garden is empty — plant your first habit and watch it grow! 🌱"


def garden_summary(habits, logs, date_str):
    """All plants for a date, plus a count of plants at each stage.

    Also counts how many plants are still due today (not ticked yet).
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    counts = {}
    for plant in plants:
        counts[plant["stage"]] = counts.get(plant["stage"], 0) + 1
    due_today = sum(1 for plant in plants if not plant["done_today"])
    done_count = len(plants) - due_today
    percent_done = round(100 * done_count / len(plants)) if plants else 0
    blooming = counts.get("blooming", 0) + counts.get("full_bloom", 0)
    if not plants:
        message = empty_garden_message()
    elif blooming == len(plants):
        message = "Your whole garden is blooming! 🌸✨ So proud of you!"
    elif blooming:
        message = f"{blooming} of your plants are blooming! 🌸"
    else:
        message = "Your garden is growing — tick a habit to water it! 💧🌱"
    return {"plants": plants, "counts": counts, "message": message,
            "due_today": due_today, "percent_done": percent_done}

def names_seeds(habits, logs, date_str):
    """Names of the plants at the seed stage on a date.

    Wrapper over plants_at_stage with "seed"; [] when no plant
    is still a seed (or there are no habits). Mirror of
    names_sprouts.
    """
    return plants_at_stage(habits, logs, date_str, "seed")

def total_flowers(habits, logs, date_str):
    """Total flower emojis across all plants on a date.

    Sums the flowers for each plant's stage via plant_for and
    FLOWERS_BY_STAGE — a seed counts 1 🌱; every flower emoji in
    FLOWERS_BY_STAGE is a single code point, so the stage
    string's length is its flower count. 0 when there are no
    habits.
    """
    total = 0
    for habit in (habits or []):
        plant = plant_for(habit, logs, date_str)
        total += len(FLOWERS_BY_STAGE.get(plant.get("stage"), ""))
    return total

def average_flowers_per_plant(habits, logs, date_str):
    """Mean flowers per plant on a date, rounded to 1 decimal.

    total_flowers divided by total_plants; 0.0 when there are no
    habits.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(total_flowers(habits, logs, date_str) / plants, 1)

def count_plants_at_stage(habits, logs, date_str, stage):
    """How many plants sit at one growth stage on a date.

    The count form of plants_at_stage — the count form beside
    count_seeds / count_sprouts; 0 when no plant sits at that
    stage (or there are no habits).
    """
    return len(plants_at_stage(habits, logs, date_str, stage))

def names_in_bloom(habits, logs, date_str):
    """Names of the plants blooming or in full bloom on a date.

    "In bloom" means the blooming or full-bloom stage (streak
    4+), mirroring count_blooming; creation order is kept, and
    [] when no plant is blooming (or there are no habits).
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return [plant["name"] for plant in plants
            if plant.get("stage") in ("blooming", "full_bloom")]

def count_plants_in_bloom(habits, logs, date_str):
    """How many plants are blooming or in full bloom on a date.

    The count form of names_in_bloom; 0 when no plant is
    blooming (or there are no habits).
    """
    return len(names_in_bloom(habits, logs, date_str))

def names_at_seed_stage(habits, logs, date_str):
    """Names of the plants at the seed stage on a date.

    Wrapper over plants_at_stage with "seed"; [] when no plant
    is still a seed (or there are no habits). Mirror of
    names_sprouts, for the seed end of the garden.
    """
    return plants_at_stage(habits, logs, date_str, "seed")

def count_blooming_plants(habits, logs, date_str):
    """How many plants sit at the blooming stage on a date.

    Only the blooming stage counts (a full-bloom plant is
    counted by count_full_bloom instead); 0 when no plant is
    blooming (or there are no habits). Mirror of
    count_full_bloom, for the stage below it.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "blooming")

def garden_bloom_percent(habits, logs, date_str):
    """Blooming plants / all plants on a date, as a percent.

    "Blooming" means the blooming or full-bloom stage (via
    count_plants_in_bloom); 0.0 when there are no plants.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(100 * count_plants_in_bloom(habits, logs, date_str)
                 / plants, 1)

def garden_sprout_percent(habits, logs, date_str):
    """Sprout plants / all plants on a date, as a percent.

    "Sprout" means the sprout stage only (via plants_at_stage);
    0.0 when there are no plants.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(100 * len(plants_at_stage(habits, logs, date_str,
                                           "sprout"))
                 / plants, 1)

def garden_growing_percent(habits, logs, date_str):
    """Growing plants / all plants on a date, as a percent.

    "Growing" means the growing stage only (via plants_at_stage);
    0.0 when there are no plants.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(100 * len(plants_at_stage(habits, logs, date_str,
                                           "growing"))
                 / plants, 1)

def count_sprout_plants(habits, logs, date_str):
    """How many plants sit at the sprout stage on a date.

    Only the sprout stage counts (a growing plant is counted by
    count_growing instead); 0 when no plant is sprouting (or
    there are no habits). Mirror of count_blooming_plants, for
    the stage below growing.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "sprout")

def garden_blooming_percent(habits, logs, date_str):
    """Blooming plants / all plants on a date, as a percent.

    "Blooming" means the blooming stage only (via plants_at_stage);
    0.0 when there are no plants. The stage-only form beside
    garden_bloom_percent, which also counts full bloom.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(100 * len(plants_at_stage(habits, logs, date_str,
                                           "blooming"))
                 / plants, 1)

def garden_full_bloom_percent(habits, logs, date_str):
    """Full-bloom plants / all plants on a date, as a percent.

    "Full bloom" means the full_bloom stage only (via
    plants_at_stage); 0.0 when there are no plants.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(100 * len(plants_at_stage(habits, logs, date_str,
                                           "full_bloom"))
                 / plants, 1)

def count_full_bloom_plants(habits, logs, date_str):
    """How many plants sit at the full_bloom stage on a date.

    Only the full_bloom stage counts (a blooming plant is counted
    by count_blooming_plants instead); 0 when no plant is in full
    bloom (or there are no habits). Mirror of
    count_sprout_plants, for the last stage.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "full_bloom")

def garden_seed_percent(habits, logs, date_str):
    """Seed plants / all plants on a date, as a percent.

    "Seed" means the seed stage only (via plants_at_stage);
    0.0 when there are no plants.
    """
    plants = total_plants(habits)
    if not plants:
        return 0.0
    return round(100 * len(plants_at_stage(habits, logs, date_str,
                                           "seed"))
                 / plants, 1)

def garden_blooming_count(habits, logs, date_str):
    """How many plants sit at the blooming stage on a date.

    Only the blooming stage counts (a full-bloom plant is
    counted by count_full_bloom instead); 0 when no plant is
    blooming (or there are no habits). The garden_*_count form
    of count_blooming_plants.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "blooming")

def garden_growing_count(habits, logs, date_str):
    """How many plants sit at the growing stage on a date.

    Only the growing stage counts (a blooming plant is counted
    by garden_blooming_count instead); 0 when no plant is
    growing (or there are no habits). Mirror of
    garden_blooming_count, for the stage below blooming.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "growing")

def garden_seed_count(habits, logs, date_str):
    """How many plants are still seeds on a date.

    Only the seed stage counts (a sprout is counted by
    count_sprout_plants instead); 0 when no plant is still a
    seed (or there are no habits). Mirror of
    garden_blooming_count, for the seed end of the garden.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "seed")


def garden_sprout_count(habits, logs, date_str):
    """How many plants sit at the sprout stage on a date.

    Only the sprout stage counts (a growing plant is counted
    by garden_growing_count instead); 0 when no plant is a
    sprout (or there are no habits). Mirror of
    garden_seed_count, for the sprout end of the garden.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "sprout")


def garden_full_bloom_count(habits, logs, date_str):
    """How many plants sit at the full-bloom stage on a date.

    Only the full-bloom stage counts (a blooming plant is
    counted by garden_blooming_count instead); 0 when no plant
    is in full bloom (or there are no habits). Mirror of
    garden_blooming_count, for the full-bloom end of the garden.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(1 for plant in plants
               if plant.get("stage") == "full_bloom")


def garden_stage_counts(habits, logs, date_str):
    """Plant count per growth stage on a date (all stages present).

    One entry per stage — seed, sprout, growing, blooming and
    full_bloom — each counting the plants at that stage (via
    plant_for); 0 for a stage with no plants. The dict form
    beside garden_sprout_count and garden_full_bloom_count.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    counts = {"seed": 0, "sprout": 0, "growing": 0, "blooming": 0,
              "full_bloom": 0}
    for plant in plants:
        stage = plant.get("stage") or "seed"
        if stage in counts:
            counts[stage] += 1
    return counts


def garden_total_flowers(habits, logs, date_str):
    """Total flowers across all plants on a date.

    Each plant counts its flower row for its stage (via
    flowers_for_stage): a seed shows one, a sprout two, a
    growing plant three, a blooming plant five and one in full
    bloom seven. 0 when there are no habits. The total form
    beside garden_stage_counts.
    """
    plants = [plant_for(h, logs, date_str) for h in (habits or [])]
    return sum(len(flowers_for_stage(plant.get("stage")))
               for plant in plants)
