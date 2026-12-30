import importlib.util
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


GROUPS = [{6, 9}, {19, 20}, {23, 24, 36}, {3, 31}]
SAYS_MORE = {
    23: "the command",
    3: "how the money is saved, and not only how it isn't",
    19: "what to use, and not only what to avoid",
}
TOOL = {10, 13, 27, 32}


def repeated():
    # Rule 22 is vague, but it also repeats 21: it isn't a mistake
    return {rule: other for rule, other in load("REPEATED").items() if (rule, other) != (22, 21)}


@pytest.mark.it("Each rule of REPEATED should say the same as its pair")
def test_pairs():
    for rule, other in repeated().items():
        assert rule != other, f"Rule {rule} can't repeat itself"
        assert any({rule, other} <= group for group in GROUPS), f"Rules {rule} and {other} don't say the same"


@pytest.mark.it("REPEATED should keep the rule that says more")
def test_keep():
    for rule in repeated():
        assert rule not in SAYS_MORE, f"Rule {rule} is the one that says {SAYS_MORE[rule]}. Remove the other one"


@pytest.mark.it("REPEATED should leave exactly one rule for each subject")
def test_all():
    removed = set(repeated())
    for group in GROUPS:
        left = group - removed
        assert left, f"You removed {sorted(group)}, and now nobody says it"
        assert len(left) == 1, "There are still two rules that say the same. Look at the four subjects of the hint"


@pytest.mark.it("TOOL should have the rules that ruff checks or fixes")
def test_tool():
    answer = set(load("TOOL"))
    wrong = sorted(answer - TOOL)
    assert not wrong, f"Can ruff check rule {wrong[0]} without knowing the project?"
    assert answer == TOOL, f"{len(TOOL - answer)} rule(s) are missing"
