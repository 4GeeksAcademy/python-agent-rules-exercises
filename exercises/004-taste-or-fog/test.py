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


VAGUE = {1, 2, 5, 7, 14, 17, 22, 26, 28, 30, 34, 39}
PERSONAL = {4, 12, 16, 33}
# Other people can put them in another place, and they have a point
DOUBTFUL_VAGUE = {2, 22, 24}
DOUBTFUL_PERSONAL = {2}


def compare(name, right, doubtful):
    answer = set(load(name))
    wrong = sorted(answer - right - doubtful)
    assert not wrong, f"{name}: read rule {wrong[0]} again. Is it really {name.lower()}?"
    missing = right - doubtful - answer
    assert not missing, f"{name}: {len(missing)} rule(s) are missing"


@pytest.mark.it("VAGUE should have the rules that two people understand in different ways")
def test_vague():
    compare("VAGUE", VAGUE, DOUBTFUL_VAGUE)


@pytest.mark.it("PERSONAL should have the rules that are the taste of one person")
def test_personal():
    compare("PERSONAL", PERSONAL, DOUBTFUL_PERSONAL)


@pytest.mark.it("Each rule should be in one group only")
def test_one_group():
    both = set(load("VAGUE")) & set(load("PERSONAL"))
    assert not both, f"Rule {sorted(both)[0]} is in the two groups. Choose one"
