"""ARA 1938 Food Waste Rescue Planner — core logic (local, offline, stdlib)."""

PORT = 19380
ACCENT = "#22d3ee"
NAME_EN = "Food Waste Rescue Planner"
KINDS = ("veg", "protein", "grain", "dairy", "fruit", "herb", "bread")

# Rescue recipe catalog: name -> kinds it can absorb.
RECIPES = [
    ("Chicken fried rice", ("protein", "grain", "veg")),
    ("Rescue soup", ("veg", "grain")),
    ("Frittata", ("dairy", "veg", "protein")),
    ("Smoothie", ("fruit", "dairy")),
    ("Herb pesto", ("herb",)),
    ("Bread pudding", ("bread", "dairy")),
    ("Croutons", ("bread",)),
    ("Stir-fry", ("veg", "protein")),
]


def tag_of(item):
    if item["days_left"] < 0:
        return "discard"
    if item["days_left"] <= 1:
        return "urgent"
    return "ok_status"


def validate(leftovers):
    if not isinstance(leftovers, list) or not leftovers:
        raise ValueError("no leftovers")
    for it in leftovers:
        if not str(it.get("name", "")).strip():
            raise ValueError("leftover name is empty")
        if it.get("kind") not in KINDS:
            raise ValueError("%s kind must be one of %s" % (it["name"], ", ".join(KINDS)))
        if not isinstance(it.get("grams"), (int, float)) or it["grams"] <= 0:
            raise ValueError("%s grams must be > 0" % it["name"])
        if not isinstance(it.get("days_left"), (int, float)):
            raise ValueError("%s days_left is required" % it["name"])


def plan(leftovers):
    validate(leftovers)
    items = sorted(leftovers, key=lambda it: (it["days_left"], it["name"]))
    usable = [it for it in items if it["days_left"] >= 0]
    kinds_present = {it["kind"] for it in usable}
    # Rank recipes by how many present kinds they absorb (catalog order breaks ties).
    ranked = sorted(
        RECIPES,
        key=lambda r: -len([k for k in r[1] if k in kinds_present]),
    )
    assignment = {name: [] for name, _ in RECIPES}
    for it in usable:
        for name, kinds in ranked:
            if it["kind"] in kinds:
                assignment[name].append(it["name"])
                break
    recipes = [
        {"name": name, "items": assignment[name]}
        for name, _ in ranked
        if assignment[name]
    ]
    rows = [
        {
            "name": it["name"],
            "detail": "%s · %g g · %g day(s) left" % (it["kind"], it["grams"], it["days_left"]),
            "value": it["grams"],
            "tag": tag_of(it),
        }
        for it in items
    ]
    return {
        "rescued_grams": sum(it["grams"] for it in usable),
        "urgent": sum(1 for it in items if tag_of(it) == "urgent"),
        "discard": sum(1 for it in items if tag_of(it) == "discard"),
        "rows": rows,
        "recipes": recipes,
    }


def demo_leftovers():
    return [
        {"name": "Roast chicken", "kind": "protein", "grams": 450, "days_left": 1},
        {"name": "Cooked rice", "kind": "grain", "grams": 600, "days_left": 2},
        {"name": "Wilting spinach", "kind": "veg", "grams": 180, "days_left": 0},
        {"name": "Stale bread", "kind": "bread", "grams": 300, "days_left": 3},
        {"name": "Yogurt", "kind": "dairy", "grams": 250, "days_left": 1},
        {"name": "Herb stems", "kind": "herb", "grams": 60, "days_left": 2},
        {"name": "Old fish", "kind": "protein", "grams": 200, "days_left": -1},
    ]


def summary_json(s):
    return {
        "kpis": ["%g" % s["rescued_grams"], str(s["urgent"]), str(s["discard"])],
        "rows": s["rows"],
        "recipes": s["recipes"],
    }


def show(s, lang="en"):
    titles = {
        "en": "ARA 1938 — Food Waste Rescue Planner (demo, 2026-12-18)",
        "pt": "ARA 1938 — Planejador de Resgate de Alimentos (demo, 2026-12-18)",
        "es": "ARA 1938 — Planificador de Rescate de Alimentos (demo, 2026-12-18)",
    }
    print(titles.get(lang, titles["en"]))
    for r in s["rows"]:
        print("- %-18s %6g g  %-8s %s" % (r["name"], r["value"], r["tag"], r["detail"]))
    for rec in s["recipes"]:
        print("Recipe: %s <- %s" % (rec["name"], ", ".join(rec["items"])))
    print("%g g rescued · %d urgent · %d to discard" % (s["rescued_grams"], s["urgent"], s["discard"]))
    print("Note: never rescue food that smells off or is slimy/moldy; when in doubt, throw it out.")
