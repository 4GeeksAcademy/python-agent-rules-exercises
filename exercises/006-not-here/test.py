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


FALSE = {25: "db/queries.py", 37: "sms_client.py"}
KNOWN = {15, 40}


@pytest.mark.it("FALSE should have the two rules about files that don't exist")
def test_false():
    answer = load("FALSE")
    for rule, name in answer.items():
        assert rule in FALSE, f"Rule {rule}: look for {name} in project-files.txt. Is it there?"
        assert name.strip() == FALSE[rule], f"Rule {rule}: write the file as it appears in the rule"
    assert len(answer) == 2, "There are 2 rules about files that don't exist"


@pytest.mark.it("KNOWN should have the two rules that only explain something")
def test_known():
    answer = set(load("KNOWN"))
    wrong = sorted(answer - KNOWN)
    assert not wrong, f"Rule {wrong[0]} asks for something. It doesn't only explain"
    assert answer == KNOWN, "There are 2 rules that everybody who programs already knows"
