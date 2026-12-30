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


RIGHT = {3: 8, 11: 18}
SUBJECT = {3: "the money", 11: "the date"}
PROOFS = {
    3: {"models.py": ["day_price_cents"], "prices.py": ["cents"], "messages.py": ["show_price"]},
    11: {"loans.py": ["today"], "loans_tests.py": ["TODAY"]},
}


@pytest.mark.it("DECISIONS should solve the two pairs that contradict each other")
def test_pairs():
    decisions = load("DECISIONS")
    pairs = [{decision["keep"], decision["remove"]} for decision in decisions]
    for keep, remove in RIGHT.items():
        assert {keep, remove} in pairs, f"The contradiction about {SUBJECT[keep]} is missing"
    assert len(pairs) == 2, "There are only two pairs"


@pytest.mark.it("DECISIONS should keep the rule that the code already follows")
def test_keep():
    for decision in load("DECISIONS"):
        assert decision["keep"] in RIGHT, f"Rule {decision['keep']}: open the code. Does the project do that today?"


@pytest.mark.it("Each proof should be a line of the project that shows it")
def test_proof():
    for decision in load("DECISIONS"):
        file_name, line = decision["proof"]
        path = HERE / file_name
        assert file_name and path.is_file(), f"Rule {decision['keep']}: write a file that exists"
        lines = path.read_text(encoding="utf-8").splitlines()
        assert 1 <= line <= len(lines), f"{file_name} doesn't have a line {line}"
        proofs = PROOFS.get(decision["keep"], {}).get(file_name, [])
        assert any(proof in lines[line - 1] for proof in proofs), (
            f"Line {line} of {file_name} is '{lines[line - 1].strip()}'. It doesn't prove rule {decision['keep']}"
        )


@pytest.mark.it("NEW_RULE should say where the amounts are written")
def test_new_rule():
    rule = load("NEW_RULE").lower()
    assert 6 <= len(rule.split()) <= 40, f"It has {len(rule.split())} words"
    assert re.search(r"amount|fee|price|number|cantidad|importe|recargo|tarifa|precio|número|multa", rule), (
        "What is the rule about?"
    )
    assert "prices.py" in rule, "In which file does an amount have to be?"
    assert re.search(r"constant|name|once|only|constante|nombre|una vez|solo|sólo", rule), (
        "How do you avoid writing it twice?"
    )
