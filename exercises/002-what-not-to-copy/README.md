# `002` What Not to Copy

In March 2027, Ruta Norte had several loans. The program says:

```text
Loans this month: 0
```

There is no error on the screen. Somebody wrote code that hides it, and an agent that reads that code will learn to do the same. **An agent copies what it sees**, good and bad.

This time, the agent listed eight bad practices. Two of them are invented again.

## 📝 Instructions:

1. Open `prices.py`, `messages.py`, `report.py`, `main.py` and `data/loans.json`.

2. In `PLACES`, write where each bad practice is, such as `("report.py", 5)`, or `None` if it doesn't exist.

3. Find out why the program says 0. In `LOANS_IN_MARCH`, write how many loans really started in March. In `WRONG_KEY`, write the key that the code looks for and that isn't in the file.

## 📎 Expected result:

```text
Found: 6
Invented by the agent: 2
Loans in March: 3
```

## 💡 Hints:

+ Compare the keys of `data/loans.json` with the word in brackets in `report.py`.

+ What does Python do when a key doesn't exist? And what does `report.py` do with that?
