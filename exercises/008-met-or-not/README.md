# `008` Met or Not Met?

An agent prepared a change for Ruta Norte: now a member can ask for more days. It looks good, and its test passes.

This is the moment that Vera was waiting for. In `new-rules.md` there are 12 rules, the ones that stayed and some new ones. In `change.diff` there is the change. The lines that start with `+` are the new ones.

## 📝 Instructions:

1. Read the change with the 12 rules next to it.

2. In `RESULTS`, write `"met"` or `"not met"` for the rules 1 to 11. A rule that the change doesn't break is `"met"`. Rule 12 can't be seen in a change, so it's already answered.

3. In `PROOFS`, write for each rule that isn't met the number of the rule and a piece of the **new** line that breaks it, copied exactly.

## 📎 Expected result:

```text
Not met: 4
- Rule 2: ...
```

## 💡 Hints:

+ Go rule by rule, not line by line. For each one, what do you have to look for?

+ Only the lines that start with `+` count. The old mistakes aren't part of this change.

+ The new test uses the year 2099. Why did the agent need such a strange date?
