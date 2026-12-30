RULES = {
    1: "A recipe has 10 steps at most.",
    2: "Write recipes that are easy to follow.",
    3: "The amounts are saved in grams, never in cups.",
    4: "Handle the allergies with care.",
    5: "Only recipes.py opens the folder recipes/.",
    6: "Avoid unnecessary code.",
    7: "Think about the person who cooks.",
    8: "The functions that calculate calories receive the number of people as people.",
}

# Write True or False
CAN_BE_CHECKED = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 7: None, 8: None}

PHONE_RULE = "Be careful with the personal data."
LOOK_FOR = ""

print(f"Rules that can be checked: {list(CAN_BE_CHECKED.values()).count(True)}")
print(f"Your rule has {len(PHONE_RULE.split())} words")
