# Write the numbers of the rules, such as {3, 27}
VAGUE = {1, 2, 5, 7, 14, 17, 22, 26, 28, 30, 34, 39}
PERSONAL = {4, 12, 16, 33}

print(f"Vague: {len(VAGUE)}")
print(f"Personal: {len(PERSONAL)}")
print(f"Rules left: {40 - len(VAGUE | PERSONAL)}")
