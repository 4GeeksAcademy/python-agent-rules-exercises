# Write the numbers of the rules, such as {3, 27}
VAGUE = set()
PERSONAL = set()

print(f"Vague: {len(VAGUE)}")
print(f"Personal: {len(PERSONAL)}")
print(f"Rules left: {40 - len(VAGUE | PERSONAL)}")
