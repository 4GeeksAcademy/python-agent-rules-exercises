PRACTICES = {
    1: "The money is an integer in cents, and its name says so.",
    2: "The status of a bike comes from a closed list, so a typing mistake fails.",
    3: "Only one module knows where the data is and how to read it.",
    4: "Each loan is saved in a backup file before it changes.",
    5: "The functions receive the date from outside, so the tests can choose it.",
    6: "A loan that can't be done has its own type of error, with the reason.",
    7: "Lending a bike checks first that the member has no late loans.",
    8: "The tests create their own data, and they don't read the real one.",
}

# Write ("file.py", line), or None if the practice doesn't exist
PLACES = {
    1: ("models.py", 23),
    2: ("models.py", 8),
    3: ("storage.py", 9),
    4: None,  # Nothing in these files writes on the disk
    5: ("loans.py", 31),
    6: ("loans.py", 10),
    7: None,  # lend_bike only looks at the status of the bike
    8: ("loans_tests.py", 13),
}

found = [number for number, place in PLACES.items() if place]
print(f"Found: {len(found)}")
print(f"Invented by the agent: {len(PLACES) - len(found)}")
