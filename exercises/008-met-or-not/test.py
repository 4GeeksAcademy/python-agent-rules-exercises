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


NOT_MET = {
    2: "data/bikes.json",
    3: "date.today()",
    4: "IN_REPAIR",
    8: "150",
}


def new_lines():
    text = (HERE / "change.diff").read_text(encoding="utf-8")
    return [line[1:].strip() for line in text.splitlines() if line.startswith("+") and not line.startswith("+++")]


@pytest.mark.it("RESULTS should have the right result for each rule")
@pytest.mark.parametrize("number", range(1, 12))
def test_results(number):
    answer = str(load("RESULTS").get(number, "")).strip().lower()
    assert answer in ("met", "not met"), f"Rule {number}: write 'met' or 'not met'"
    right = "not met" if number in NOT_MET else "met"
    message = (
        f"Rule {number}: a new line breaks it. Look for it"
        if number in NOT_MET
        else f"Rule {number}: which new line breaks it? If it's an old one, it doesn't count"
    )
    assert answer == right, message


@pytest.mark.it("PROOFS should have a new line for each rule that isn't met")
def test_proofs():
    proofs = load("PROOFS")
    assert set(proofs) == set(NOT_MET), "PROOFS needs one proof for each rule that isn't met, and no other"
    for rule, proof in proofs.items():
        assert proof.strip() and any(proof.strip() in line for line in new_lines()), (
            f"Rule {rule}: that text isn't in a line that starts with +. Copy it exactly"
        )
        assert NOT_MET[rule] in proof, f"Rule {rule}: that line is new, but it doesn't break this rule"
