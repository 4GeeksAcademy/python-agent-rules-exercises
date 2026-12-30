DECISIONS = [
    {"keep": None, "remove": None, "proof": ("models.py", 0)},
    {"keep": None, "remove": None, "proof": ("", 0)},
]

NEW_RULE = "Don't write strange numbers."

LEFT = {3, 6, 8, 11, 18, 19, 21, 23, 29, 35, 38}
rules = LEFT - {decision["remove"] for decision in DECISIONS}
for decision in DECISIONS:
    print(f"Keep {decision['keep']} and remove {decision['remove']}")
print(f"Rules: {len(rules) + 1}")
