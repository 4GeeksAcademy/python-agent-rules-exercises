# `005` Already Said

Two reasons to remove a rule that is true:

- **Another rule already says it.** If one of them changes, the other one doesn't, and then they contradict each other.
- **A tool does it better.** `ruff` finds an import that nobody uses in less than a second, and it never gets tired. A person shouldn't check it, and the agent can run the tool.

## 📝 Instructions:

1. In `old-rules.md`, find the **5** rules that repeat another one. In `REPEATED`, write the number of the rule that you remove and the number of the one that already says it: `{40: 15}` would mean "I remove 40, because 15 already says it".

2. When two rules say the same, keep the one that says **more**.

3. In `TOOL`, write the numbers of the **4** rules that `ruff` checks or fixes on its own.

## 📎 Expected result:

```text
Repeated: 5
A tool does it: 4
```

## 💡 Hints:

+ Look for subjects: money, tests, status and files. In each one, how many rules are there?

+ Three rules talk about running the tests. Only one says the command.

+ Rule 22 is vague, so you have already removed it.
