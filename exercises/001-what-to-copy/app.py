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
PLACES = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 7: None, 8: None}

found = [number for number, place in PLACES.items() if place]
print(f"Found: {len(found)}")
print(f"Invented by the agent: {len(PLACES) - len(found)}")
