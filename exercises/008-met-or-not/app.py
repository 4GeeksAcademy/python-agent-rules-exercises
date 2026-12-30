# Write "met" or "not met"
RESULTS = {
    1: "",
    2: "",
    3: "",
    4: "",
    5: "",
    6: "",
    7: "",
    8: "",
    9: "",
    10: "",
    11: "",
    12: "run the tests",
}

# {number of the rule: "a piece of the new line that breaks it"}
PROOFS = {}

print(f"Not met: {list(RESULTS.values()).count('not met')}")
for rule, proof in PROOFS.items():
    print(f"- Rule {rule}: {proof}")
