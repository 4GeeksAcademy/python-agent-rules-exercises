# `003` Can You Check It?

A rule is useful if you can look at a change and say "met" or "not met", and another person would say the same. Ask three questions:

| Question | ❌ | ✅ |
| -------- | --- | --- |
| Can two people reach the same answer? | Use good names | The functions that save something start with `save_` |
| Does it name something of the project? | Organize the files well | The recipes are only read in `recipes.py` |
| Does a person have to check it? | Sort the imports: a tool does it | The name of a cook never appears in a recipe |

## 📝 Instructions:

1. The eight rules of `RULES` are from a program of recipes. In `CAN_BE_CHECKED`, write `True` if two people would reach the same answer in front of a change, or `False` if they could argue.

2. Now write a rule for Ruta Norte. This line of `messages.py` shows the phone of a member to anybody who looks at the screen:

   ```python
   print(f"SMS to {loan.member_name} ({loan.member_phone}): {reminder(loan, late)}")
   ```

   In `PHONE_RULE`, write one that avoids it, in one or two sentences. In `LOOK_FOR`, write the exact text that a person has to look for in a change.

## 📎 Expected result:

```text
Rules that can be checked: 4
Your rule has 21 words
```

Your number of words will be different.

## 💡 Hints:

+ "Be careful with the personal data" is an intention. Which data? What is forbidden, exactly?

+ To write `LOOK_FOR`, look at the code. What is the name of the phone there?
