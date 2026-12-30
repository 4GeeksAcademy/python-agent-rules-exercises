import importlib.util
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


ANSWERS = {1: True, 2: False, 3: True, 4: False, 5: True, 6: False, 7: False, 8: True}
VAGUE = r"\b(careful|care|well|properly|correctly|appropriate|good|cuidado|bien|correctamente|adecuad\w+|buen\w*)\b"


@pytest.mark.it("CAN_BE_CHECKED should have the right answer for each rule")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_rules(number):
    answer = load("CAN_BE_CHECKED").get(number)
    assert answer in (True, False), f"Write True or False for rule {number}"
    assert answer == ANSWERS[number], f"Rule {number}: imagine a change. Would another person say the same as you?"


@pytest.mark.it("PHONE_RULE should forbid something exact about the phone")
def test_phone_rule():
    rule = load("PHONE_RULE").lower()
    assert re.search(r"phone|teléfono", rule), "Which data is it about? Name it"
    assert re.search(r"\b(never|not|don't|only|no|nunca|solo|sólo)\b", rule), (
        "Say what is forbidden, or the only case that is allowed"
    )
    assert re.search(
        r"show|print|display|appear|save|write|log|send|mostr|muestr|imprim|aparec|guard|escrib|envi", rule
    ), "What can't be done with the phone?"


@pytest.mark.it("PHONE_RULE should have between 6 and 40 words, and none that is vague")
def test_form():
    rule = load("PHONE_RULE")
    assert 6 <= len(rule.split()) <= 40, f"It has {len(rule.split())} words"
    found = re.search(VAGUE, rule.lower())
    assert found is None, f"Two people understand '{found.group()}' in different ways"


@pytest.mark.it("LOOK_FOR should be a text that is in the line of messages.py")
def test_look_for():
    text = load("LOOK_FOR").strip().lower()
    assert "member_phone" in text, "How is the phone called in the code?"
    assert text in "loan.member_phone", "Write only the name, so the search finds it in any line"
