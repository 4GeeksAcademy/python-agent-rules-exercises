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
CAN_BE_CHECKED = {1: True, 2: False, 3: True, 4: False, 5: True, 6: False, 7: False, 8: True}

PHONE_RULE = (
    "Never show or save the phone of a member: not on the screen, not in a file, not in an error."
)
LOOK_FOR = "member_phone"

print(f"Rules that can be checked: {list(CAN_BE_CHECKED.values()).count(True)}")
print(f"Your rule has {len(PHONE_RULE.split())} words")
