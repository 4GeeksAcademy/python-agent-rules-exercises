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
PLACES = {
    1: ("report.py", 10),
    2: ("report.py", 13),
    3: ("messages.py", 11),  # Also in line 6 of prices.py
    4: None,
    5: ("prices.py", 4),
    6: ("messages.py", 17),
    7: ("main.py", 28),
    8: None,
}

LOANS_IN_MARCH = 3
WRONG_KEY = "start"  # The file has "start_date"

found = [number for number, place in PLACES.items() if place]
print(f"Found: {len(found)}")
print(f"Invented by the agent: {len(PLACES) - len(found)}")
print(f"Loans in March: {LOANS_IN_MARCH}")
