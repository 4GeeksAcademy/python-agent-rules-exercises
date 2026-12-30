PRACTICES = {
    1: "It opens a data file without the module that is there for that.",
    2: "It hides any error, and returns a normal value.",
    3: "An amount of money is a loose number, without a name.",
    4: "It writes the text of a message in two languages at the same time.",
    5: "The name of a function doesn't say what it calculates.",
    6: "It shows the phone of a member on the screen.",
    7: "The module that shows the results also decides who receives a reminder.",
    8: "It compares the status of a bike with a text written by hand.",
}

# Write ("file.py", line), or None if the practice doesn't exist
PLACES = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 7: None, 8: None}

LOANS_IN_MARCH = 0
WRONG_KEY = ""

found = [number for number, place in PLACES.items() if place]
print(f"Found: {len(found)}")
print(f"Invented by the agent: {len(PLACES) - len(found)}")
print(f"Loans in March: {LOANS_IN_MARCH}")
