"""Read-only reference data: skills, localities, time slots, impact assumptions."""
import json

from config import resource_path

SLOTS = {
    "wd_morning": "Weekday morning",
    "wd_evening": "Weekday evening",
    "we_morning": "Weekend morning",
    "we_afternoon": "Weekend afternoon",
    "we_evening": "Weekend evening",
}
LEVELS = ("beginner", "intermediate", "expert")
LANGUAGES = {"hi": "Hindi", "en": "English"}


def _load(name):
    with open(resource_path(f"data/{name}"), encoding="utf-8") as f:
        return json.load(f)


SKILLS = {s["id"]: s for s in _load("skills.json")}
LOCALITIES = {z["id"]: z for z in _load("localities.json")}
IMPACT = _load("impact_assumptions.json")


def skill_risk(skill_id):
    return SKILLS[skill_id]["risk"]


def related_weight(a, b):
    """1.0 for the same skill, 0.5 for related skills, 0.0 otherwise."""
    if a == b:
        return 1.0
    return SKILLS[a]["related"].get(b, 0.0)


def zone_distance(a, b):
    za, zb = LOCALITIES[a], LOCALITIES[b]
    return abs(za["x"] - zb["x"]) + abs(za["y"] - zb["y"])
