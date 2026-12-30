DECISIONS = [
    {"keep": 3, "remove": 8, "proof": ("models.py", 23)},
    {"keep": 11, "remove": 18, "proof": ("loans.py", 31)},
]

NEW_RULE = (
    "An amount that has a meaning, such as the fee for each late day, is a constant in prices.py. "
    "It's written only once."
)

LEFT = {3, 6, 8, 11, 18, 19, 21, 23, 29, 35, 38}
rules = LEFT - {decision["remove"] for decision in DECISIONS}
for decision in DECISIONS:
    print(f"Keep {decision['keep']} and remove {decision['remove']}")
print(f"Rules: {len(rules) + 1}")
