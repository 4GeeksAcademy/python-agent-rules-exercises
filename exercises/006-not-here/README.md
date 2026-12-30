# `006` Not Here

Some rules talk about a project that isn't yours. Perhaps somebody copied them from another place, or perhaps the program changed and nobody updated the file.

They are the most dangerous ones. An agent that reads "use `sms_client.py`" looks for it, doesn't find it, and **can create it**.

There are others that are true in any project. The agent already knows them, and they only take up space.

## 📝 Instructions:

1. `project-files.txt` has all the files of Ruta Norte. In `old-rules.md`, find the **2** rules that talk about a file that doesn't exist. In `FALSE`, write the number of each one and the file that it mentions.

2. In `KNOWN`, write the numbers of the **2** rules that explain something that everybody who programs already knows.

## 📎 Expected result:

```text
False: 2
Everybody knows it: 2
```

## 💡 Hints:

+ Look for names of files in the rules, and check each one in the list. The majority exist.

+ A known rule doesn't ask for anything. It only explains.
