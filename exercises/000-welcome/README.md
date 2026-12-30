# `000` Welcome to Agent Rules

We are very excited to have you here! 🎉

**Ruta Norte** is a library of bikes: its members take one for a week and then bring it back. Volunteers write its program, and since last month a coding agent helps them.

An agent starts each conversation knowing nothing about the project. That's why there is a file called `AGENTS.md`, which the agent reads before it works. Every time the agent did something strange, somebody added a rule. Now there are **40**, and Vera, who coordinates the volunteers, has a problem:

> "Rule 3 says that the prices go in cents. Rule 8 says that they go in euros. There's one that asks the agent to call somebody Captain. And the agent still does things that we don't want!
>
> I don't need more rules. I need **a few that are true, and that I can check**. If a change arrives, I want to read the rule, look at the change and say: met, or not met."

| | Rule | Can you check it? |
| --- | --- | --- |
| ❌ | Write clean code | No. Each person understands something different |
| ❌ | Handle dates well | No. What is "well"? |
| ✅ | The loans receive the date as `today`. They never call `date.today()` | Yes. You look for `date.today()` in the change |

The third one doesn't come from somebody's imagination. It comes from **reading the code**: something that the project already does well and has to continue, or something that it does badly and shouldn't be repeated.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Read a program, and check what an agent says about it |
| `003` | Tell a rule that can be checked from one that can't |
| `004-007` | Go from 40 rules to the few that are worth it |
| `008` | Apply the rules to a change that an agent prepared |

## How to work on each exercise

1. Read the instructions and look at the expected result.
2. Open the files of Ruta Norte that are in the folder of the exercise. **Don't change them.**
3. Write your answer in `app.py`.
4. Click **Run** to execute it, and **Test** to check it. Iterate until every test passes.

You don't need a key or the Internet. When an exercise asks you for a rule, you can write it in English or in Spanish. The tests check its form, but they don't know if it's good. The solution shows one good answer, not the only one.

⚠️ **IMPORTANT:** The agent can propose and write. You decide, read each change, check it and answer for it. Write your answer first, and then ask it to question your answer.

Click **Next →** in the top right corner when you are ready.
