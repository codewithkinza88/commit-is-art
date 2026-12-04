"""Plain-script tests for the flower garden (app/garden.py + theme).

Kinza asked (17 Nov 2026, WhatsApp) for proper flowers that grow in
the garden — lots of them as soon as it opens — instead of every
completed habit turning the same parrot-green colour.

Run:  python3 tests/test_garden_flowers.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.garden import (  # noqa: E402
    average_stage_progress, count_blooming, count_full_bloom,
    count_growing, count_seeds, count_sprouts,
    flower_bed, flower_count, flower_for, flowers_for_stage,
    plant_for, plant_of_the_day, plant_with_longest_streak,
    plants_at_stage, names_in_full_bloom, names_blooming,
    names_sprouts, names_growing, names_seeds, total_flowers,
    average_flowers_per_plant, count_plants_at_stage,
    names_in_bloom, count_plants_in_bloom,
    names_at_seed_stage, count_blooming_plants,
    garden_bloom_percent,
    garden_sprout_percent,
    garden_growing_percent,
    count_sprout_plants,
    garden_blooming_percent,
    garden_full_bloom_percent,
    count_full_bloom_plants,
    garden_seed_percent,
    garden_blooming_count,
    garden_growing_count,
    garden_seed_count,
    garden_seed_count,
    garden_sprout_count,
    garden_sprout_count,
    garden_full_bloom_count,
    garden_stage_counts,
    garden_total_flowers,
    garden_stage_names,
)
from app.habits import new_habit  # noqa: E402
from app.theme import STAGE_COLOURS, stage_colour  # noqa: E402
from app.tracker import set_done  # noqa: E402

PASSED = 0


def check(name, condition):
    global PASSED
    assert condition, f"FAILED: {name}"
    PASSED += 1
    print(f"PASS {name}")


def test_garden_flowers():
    check("a seed is still just a seed",
          flowers_for_stage("seed") == "🌱")
    check("a sprout already has a flower",
          "🌸" in flowers_for_stage("sprout"))
    check("flowers grow in number as the plant blooms",
          len(flowers_for_stage("sprout"))
          < len(flowers_for_stage("growing"))
          < len(flowers_for_stage("blooming"))
          < len(flowers_for_stage("full_bloom")))
    check("full bloom is a whole bouquet, not one flower",
          len(flowers_for_stage("full_bloom")) >= 7)
    check("unknown stage falls back to a seed",
          flowers_for_stage("mystery") == "🌱")
    check("no stage colour is green (no parrot garden)",
          all(not c.upper().startswith("#C8E6")
              and c.upper() not in ("#E8F5E9", "#DCEDC8", "#C8E6C9")
              for c in STAGE_COLOURS.values()))
    check("every stage tint is a floral pastel (cream/blush/lilac/pink)",
          all(c.upper() in ("#FFF3D6", "#FDE7F3", "#EDE7FB",
                            "#FCE4EC", "#F8BBD0")
              for c in STAGE_COLOURS.values()))
    check("unknown stage falls back to the cream seed tint",
          stage_colour("mystery") == "#FFF3D6")

    habits = [new_habit("Study — DSA", "Study", 60, "📚", "#A5D8FF",
                        "2026-11-17"),
              new_habit("Read a book", "Books", 30, "📖", "#F9A8D4",
                        "2026-11-17")]
    logs = {}
    check("a plant carries its flowers",
          plant_for(habits[0], logs, "2026-11-17")["flowers"] == "🌱")
    set_done(logs, habits[0]["id"], "2026-11-17", True)
    set_done(logs, habits[1]["id"], "2026-11-17", True)
    check("a ticked plant shows flowers, not just a seed",
          "🌸" in plant_for(habits[0], logs, "2026-11-17")["flowers"])
    plants = [plant_for(h, logs, "2026-11-17") for h in habits]
    bed = flower_bed(plants)
    check("the flower bed shows lots of flowers on opening",
          len(bed) >= 2)
    check("the flower bed is empty with no habits",
          flower_bed([]) == "")
    check("each plant gets its own flower, stable per habit",
          flower_for("blooming", habits[0]["id"])
          == flower_for("blooming", habits[0]["id"]))
    check("different habits get different flowers",
          len({flower_for("blooming", f"habit-{i}")
               for i in range(10)}) > 1)
    check("a seed is still just a seed for its own flower",
          flower_for("seed", habits[0]["id"]) == "🌱")
    check("the flower bed grows with streaks",
          len(flower_bed([{"habit_id": "a", "stage": "sprout",
                           "streak": 1}]))
          < len(flower_bed([{"habit_id": "a", "stage": "sprout",
                             "streak": 5}])))
    check("blooming plants add extra flowers to the bed",
          len(flower_bed([{"habit_id": "a", "stage": "blooming",
                           "streak": 1}]))
          > len(flower_bed([{"habit_id": "a", "stage": "sprout",
                             "streak": 1}])))
    check("the flower bed caps at 40 flowers",
          len(flower_bed([{"habit_id": f"h{i}", "stage": "full_bloom",
                           "streak": 30} for i in range(10)])) == 40)


def test_plant_of_the_day():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    check("no habits means no plant of the day",
          plant_of_the_day([], {}, "2026-11-10") is None)
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    star = plant_of_the_day([h1, h2], logs, "2026-11-10")
    check("longest waiting streak is the star",
          star["habit_id"] == h1["id"])
    set_done(logs, h1["id"], "2026-11-10", True)
    star = plant_of_the_day([h1, h2], logs, "2026-11-10")
    check("a watered plant loses the spotlight",
          star["habit_id"] == h2["id"])
    set_done(logs, h2["id"], "2026-11-10", True)
    star = plant_of_the_day([h1, h2], logs, "2026-11-10")
    check("all watered falls back to longest streak",
          star["habit_id"] == h1["id"])


def test_plant_with_longest_streak():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#F9A8D4", "2026-11-01")
    check("no habits means no longest-streak plant",
          plant_with_longest_streak([], {}, "2026-11-09") is None)
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("longest current streak wins",
          plant_with_longest_streak([h1, h2], logs, "2026-11-09")["habit_id"]
          == h1["id"])
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("a tie goes to the first-created plant",
          plant_with_longest_streak([h1, h2], logs, "2026-11-09")["habit_id"]
          == h1["id"])


def test_flower_count():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    check("a full-bloom plant counts streak plus 5",
          flower_count([h1], logs, "2026-11-09") == 7 + 5)
    check("a fresh plant still counts one flower",
          flower_count([h2], logs, "2026-11-09") == 1)
    check("two plants add up",
          flower_count([h1, h2], logs, "2026-11-09") == 13)
    check("no habits means no flowers",
          flower_count([], logs, "2026-11-09") == 0)


def test_count_blooming():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    # h1 streak 4 -> blooming; h2 streak 1 -> sprout; h3 seed.
    check("one blooming plant counts as 1",
          count_blooming([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a sprout does not count as blooming",
          count_blooming([h2], logs, "2026-11-09") == 0)
    check("no habits means nothing blooming",
          count_blooming([], logs, "2026-11-09") == 0)


def test_count_seeds():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    # h1 streak 4 -> blooming; h2 streak 1 -> sprout; h3 seed.
    check("one seed waits for its first day",
          count_seeds([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a sprout is not a seed",
          count_seeds([h2], logs, "2026-11-09") == 0)
    check("no habits means no seeds",
          count_seeds([], logs, "2026-11-09") == 0)


def test_count_sprouts():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    # h1 streak 4 -> blooming; h2 streak 1 -> sprout; h3 seed.
    check("one sprout grows",
          count_sprouts([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a seed is not a sprout",
          count_sprouts([h3], logs, "2026-11-09") == 0)
    check("no habits means no sprouts",
          count_sprouts([], logs, "2026-11-09") == 0)


def test_count_full_bloom():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    # h1 streak 7 -> full bloom; h2 streak 4 -> blooming; h3 seed.
    check("one plant in full bloom counts as 1",
          count_full_bloom([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a blooming plant is not in full bloom yet",
          count_full_bloom([h2], logs, "2026-11-09") == 0)
    check("no habits means nothing in full bloom",
          count_full_bloom([], logs, "2026-11-09") == 0)


def test_count_growing():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    # h1 streak 2 -> growing; h2 streak 1 -> sprout; h3 seed.
    check("one growing plant counts as 1",
          count_growing([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a sprout is not growing yet",
          count_growing([h2], logs, "2026-11-09") == 0)
    check("no habits means nothing growing",
          count_growing([], logs, "2026-11-09") == 0)


def test_plants_at_stage():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    # h1 full bloom; h2 blooming; h3 seed.
    check("the full-bloom plant is named",
          plants_at_stage([h1, h2, h3], logs, "2026-11-09",
                          "full_bloom") == ["Study"])
    check("the blooming plant is named",
          plants_at_stage([h1, h2, h3], logs, "2026-11-09",
                          "blooming") == ["Read"])
    check("an unknown stage names nobody",
          plants_at_stage([h1, h2, h3], logs, "2026-11-09",
                          "mystery") == [])


def test_names_in_full_bloom():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    # h1 full bloom; h2 blooming; h3 seed.
    check("the full-bloom plant is named",
          names_in_full_bloom([h1, h2, h3], logs, "2026-11-09") == ["Study"])
    check("a blooming plant is not in full bloom yet",
          names_in_full_bloom([h2], logs, "2026-11-09") == [])
    check("no habits means nothing in full bloom",
          names_in_full_bloom([], logs, "2026-11-09") == [])


def test_names_blooming():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    # h1 full bloom; h2 blooming; h3 seed.
    check("the blooming plant is named",
          names_blooming([h1, h2, h3], logs, "2026-11-09") == ["Read"])
    check("a full-bloom plant is not just blooming",
          names_blooming([h1], logs, "2026-11-09") == [])
    check("no habits means nothing blooming",
          names_blooming([], logs, "2026-11-09") == [])


def test_garden_stage_names():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    # h1 full bloom; h2 blooming; h3 seed — in growth order.
    check("stages present list in growth order",
          garden_stage_names([h1, h2, h3], logs, "2026-11-09")
          == ["seed", "blooming", "full_bloom"])
    check("one plant gives one stage",
          garden_stage_names([h1], logs, "2026-11-09") == ["full_bloom"])
    check("no habits means no stages",
          garden_stage_names([], logs, "2026-11-09") == [])


def test_average_stage_progress():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Reading", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-04", "2026-11-05", "2026-11-06", "2026-11-07",
                "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    # Streaks 6, 3, 0 -> progress 0.67, 0.5, 0.0 -> mean 0.39.
    check("average stage progress is 0.39",
          average_stage_progress([h1, h2, h3], logs, "2026-11-09") == 0.39)
    check("no habits average 0.0 progress",
          average_stage_progress([], logs, "2026-11-09") == 0.0)


def test_names_sprouts():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    check("names the sprouting plant",
          names_sprouts([h1, h2], logs, "2026-11-09") == ["Study"])
    check("a seed is not sprouting yet",
          names_sprouts([h2], logs, "2026-11-09") == [])
    check("no habits give no names",
          names_sprouts([], logs, "2026-11-09") == [])


def test_names_growing():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-08", True)
    set_done(logs, h1["id"], "2026-11-09", True)
    check("names the growing plant",
          names_growing([h1, h2], logs, "2026-11-09") == ["Study"])
    check("a sprout is not growing yet",
          names_growing([h2], logs, "2026-11-09") == [])
    check("no habits give no names",
          names_growing([], logs, "2026-11-09") == [])


def test_names_seeds():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    check("names the plant still a seed",
          names_seeds([h1, h2], logs, "2026-11-09") == ["Read"])
    check("a sprout is not a seed",
          names_seeds([h1], logs, "2026-11-09") == [])
    check("no habits give no names",
          names_seeds([], logs, "2026-11-09") == [])


def test_total_flowers():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    # h1 streak 4 -> blooming (5 flowers); h2 sprout (2); h3 seed (1).
    check("counts every flower in the garden",
          total_flowers([h1, h2, h3], logs, "2026-11-09") == 8)
    check("a lone seed counts one flower",
          total_flowers([h3], logs, "2026-11-09") == 1)
    check("no habits means no flowers",
          total_flowers([], logs, "2026-11-09") == 0)


def test_average_flowers_per_plant():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    # 8 flowers over 3 plants -> 2.7.
    check("eight flowers over three plants average 2.7",
          average_flowers_per_plant([h1, h2, h3], logs, "2026-11-09") == 2.7)
    check("a lone seed averages one flower",
          average_flowers_per_plant([h3], logs, "2026-11-09") == 1.0)
    check("no habits means 0.0",
          average_flowers_per_plant([], logs, "2026-11-09") == 0.0)


def test_count_plants_at_stage():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    set_done(logs, h2["id"], "2026-11-09", True)
    check("counts the one plant still a seed",
          count_plants_at_stage([h1, h2, h3], logs, "2026-11-09", "seed") == 1)
    check("counts the one blooming plant",
          count_plants_at_stage([h1, h2, h3], logs, "2026-11-09", "blooming") == 1)
    check("no plant in full bloom counts 0",
          count_plants_at_stage([h1, h2, h3], logs, "2026-11-09", "full_bloom") == 0)


def test_names_in_bloom():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("names the blooming and full-bloom plants",
          names_in_bloom([h1, h2, h3], logs, "2026-11-09")
          == ["Study", "Read"])
    check("no habits means no names in bloom",
          names_in_bloom([], logs, "2026-11-09") == [])
    check("no blooming plant means no names",
          names_in_bloom([h3], logs, "2026-11-09") == [])


def test_count_plants_in_bloom():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts the blooming and full-bloom plants",
          count_plants_in_bloom([h1, h2, h3], logs, "2026-11-09") == 2)
    check("no blooming plant counts 0",
          count_plants_in_bloom([h3], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          count_plants_in_bloom([], logs, "2026-11-09") == 0)


def test_names_at_seed_stage():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h2["id"], "2026-11-09", True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h3["id"], day, True)
    check("names the plants still at the seed stage",
          names_at_seed_stage([h1, h2, h3], logs, "2026-11-09") == ["Study"])
    check("no habits means no names at seed stage",
          names_at_seed_stage([], logs, "2026-11-09") == [])
    check("no plant at seed stage means no names",
          names_at_seed_stage([h2, h3], logs, "2026-11-09") == [])


def test_count_blooming_plants():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts only the plants at the blooming stage",
          count_blooming_plants([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a full-bloom plant does not count as blooming",
          count_blooming_plants([h2], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          count_blooming_plants([], logs, "2026-11-09") == 0)


def test_garden_bloom_percent():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("two blooming plants of three is 66.7 percent",
          garden_bloom_percent([h1, h2, h3], logs, "2026-11-09") == 66.7)
    check("no habits means no bloom percent and 0.0",
          garden_bloom_percent([], logs, "2026-11-09") == 0.0)
    check("no blooming plant means 0.0",
          garden_bloom_percent([h3], logs, "2026-11-09") == 0.0)


def test_garden_sprout_percent():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("two sprout plants of three is 66.7 percent",
          garden_sprout_percent([h1, h2, h3], logs, "2026-11-09") == 66.7)
    check("no habits means no sprout percent and 0.0",
          garden_sprout_percent([], logs, "2026-11-09") == 0.0)
    check("no sprout plant means 0.0",
          garden_sprout_percent([h2], logs, "2026-11-09") == 0.0)


def test_garden_growing_percent():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("one growing plant of three is 33.3 percent",
          garden_growing_percent([h1, h2, h3], logs, "2026-11-09") == 33.3)
    check("no habits means no growing percent and 0.0",
          garden_growing_percent([], logs, "2026-11-09") == 0.0)
    check("no growing plant means 0.0",
          garden_growing_percent([h2, h3], logs, "2026-11-09") == 0.0)


def test_count_sprout_plants():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts only the plants at the sprout stage",
          count_sprout_plants([h1, h2, h3], logs, "2026-11-09") == 2)
    check("a blooming plant does not count as a sprout",
          count_sprout_plants([h2], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          count_sprout_plants([], logs, "2026-11-09") == 0)


def test_garden_blooming_percent():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h4 = new_habit("Meditate", "Health", 0, "🧘", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h3["id"], day, True)
    check("one blooming plant of four is 25.0 percent",
          garden_blooming_percent([h1, h2, h3, h4], logs, "2026-11-09") == 25.0)
    check("no habits means no blooming percent and 0.0",
          garden_blooming_percent([], logs, "2026-11-09") == 0.0)
    check("no blooming plant means 0.0",
          garden_blooming_percent([h1, h3], logs, "2026-11-09") == 0.0)


def test_garden_full_bloom_percent():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h4 = new_habit("Meditate", "Health", 0, "🧘", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h3["id"], day, True)
    check("one full-bloom plant of four is 25.0 percent",
          garden_full_bloom_percent([h1, h2, h3, h4], logs, "2026-11-09") == 25.0)
    check("no habits means no full-bloom percent and 0.0",
          garden_full_bloom_percent([], logs, "2026-11-09") == 0.0)
    logs2 = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs2, h2["id"], day, True)
    check("a blooming plant is not in full bloom",
          garden_full_bloom_percent([h2], logs2, "2026-11-09") == 0.0)


def test_count_full_bloom_plants():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h4 = new_habit("Meditate", "Health", 0, "🧘", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h3["id"], day, True)
    check("counts only the plants at the full-bloom stage",
          count_full_bloom_plants([h1, h2, h3, h4], logs, "2026-11-09") == 1)
    check("a blooming plant does not count as full bloom",
          count_full_bloom_plants([h1, h3, h4], logs, "2026-11-09") == 0)
    check("no habits count 0",
          count_full_bloom_plants([], logs, "2026-11-09") == 0)


def test_garden_seed_percent():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h4 = new_habit("Meditate", "Health", 0, "🧘", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h3["id"], day, True)
    check("one seed plant of four is 25.0 percent",
          garden_seed_percent([h1, h2, h3, h4], logs, "2026-11-09") == 25.0)
    check("no habits means no seed percent and 0.0",
          garden_seed_percent([], logs, "2026-11-09") == 0.0)
    check("no seed plant means 0.0",
          garden_seed_percent([h1, h2, h3], logs, "2026-11-09") == 0.0)


def test_garden_blooming_count():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts only the plants at the blooming stage",
          garden_blooming_count([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a full-bloom plant does not count as blooming",
          garden_blooming_count([h2], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          garden_blooming_count([], logs, "2026-11-09") == 0)


def test_garden_growing_count():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts only the plants at the growing stage",
          garden_growing_count([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a blooming plant does not count as growing",
          garden_growing_count([h2], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          garden_growing_count([], logs, "2026-11-09") == 0)


def test_garden_seed_count():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    h4 = new_habit("Meditate", "Health", 0, "🧘", "#BDE0FE", "2026-11-01")
    logs = {}
    set_done(logs, h1["id"], "2026-11-09", True)
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h3["id"], day, True)
    check("counts only the plants still at the seed stage",
          garden_seed_count([h1, h2, h3, h4], logs, "2026-11-09") == 1)
    check("a sprout does not count as a seed",
          garden_seed_count([h1, h2, h3], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          garden_seed_count([], logs, "2026-11-09") == 0)


def test_garden_sprout_count():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts only the plants at the sprout stage",
          garden_sprout_count([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a blooming plant does not count as a sprout",
          garden_sprout_count([h1], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          garden_sprout_count([], logs, "2026-11-09") == 0)


def test_garden_full_bloom_count():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts only the plants at the full-bloom stage",
          garden_full_bloom_count([h1, h2, h3], logs, "2026-11-09") == 1)
    check("a blooming plant does not count as full bloom",
          garden_full_bloom_count([h1], logs, "2026-11-09") == 0)
    check("no habits counts 0",
          garden_full_bloom_count([], logs, "2026-11-09") == 0)


def test_garden_stage_counts():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("counts one plant per stage, all stages present",
          garden_stage_counts([h1, h2, h3], logs, "2026-11-09")
          == {"seed": 0, "sprout": 1, "growing": 0,
              "blooming": 1, "full_bloom": 1})
    check("a single blooming plant leaves the other stages at 0",
          garden_stage_counts([h1], logs, "2026-11-09")
          == {"seed": 0, "sprout": 0, "growing": 0,
              "blooming": 1, "full_bloom": 0})
    check("no habits counts 0 for every stage",
          garden_stage_counts([], logs, "2026-11-09")
          == {"seed": 0, "sprout": 0, "growing": 0,
              "blooming": 0, "full_bloom": 0})


def test_garden_total_flowers():
    h1 = new_habit("Study", "Study", 0, "📚", "#A5D8FF", "2026-11-01")
    h2 = new_habit("Read", "Books", 0, "📖", "#FFC6FF", "2026-11-01")
    h3 = new_habit("Walk", "Health", 0, "🚶", "#BDE0FE", "2026-11-01")
    logs = {}
    for day in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h1["id"], day, True)
    for day in ("2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
                "2026-11-07", "2026-11-08", "2026-11-09"):
        set_done(logs, h2["id"], day, True)
    set_done(logs, h3["id"], "2026-11-09", True)
    check("blooming five plus full-bloom seven plus sprout two is 14",
          garden_total_flowers([h1, h2, h3], logs, "2026-11-09") == 14)
    check("a single blooming plant shows five flowers",
          garden_total_flowers([h1], logs, "2026-11-09") == 5)
    check("no habits shows no flowers",
          garden_total_flowers([], logs, "2026-11-09") == 0)


if __name__ == "__main__":
    test_garden_flowers()
    test_plant_of_the_day()
    test_plant_with_longest_streak()
    test_flower_count()
    test_count_blooming()
    test_count_full_bloom()
    test_count_growing()
    test_plants_at_stage()
    test_names_in_full_bloom()
    test_names_blooming()
    test_garden_stage_names()
    test_count_seeds()
    test_count_sprouts()
    test_average_stage_progress()
    test_names_sprouts()
    test_names_growing()
    test_names_seeds()
    test_total_flowers()
    test_average_flowers_per_plant()
    test_count_plants_at_stage()
    test_names_in_bloom()
    test_count_plants_in_bloom()
    test_names_at_seed_stage()
    test_count_blooming_plants()
    test_garden_bloom_percent()
    test_garden_sprout_percent()
    test_garden_growing_percent()
    test_count_sprout_plants()
    test_garden_blooming_percent()
    test_garden_full_bloom_percent()
    test_count_full_bloom_plants()
    test_garden_seed_percent()
    test_garden_blooming_count()
    test_garden_growing_count()
    test_garden_seed_count()
    test_garden_sprout_count()
    test_garden_full_bloom_count()
    test_garden_stage_counts()
    test_garden_total_flowers()
    print(f"{PASSED} tests passed")
