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


# Any line that contains one of these texts is a good answer
PROOFS = {
    1: {"report.py": ['open("data/loans.json"', "json.load(file)"]},
    2: {"report.py": ["except Exception", "return 0"]},
    3: {"prices.py": ["c * 150"], "messages.py": ["late * 150"]},
    4: None,
    5: {"prices.py": ["def calc", '"""Calculate."""'], "main.py": ["calc("]},
    6: {"messages.py": ["loan.member_phone"]},
    7: {"main.py": ["if late > 2", "Two days of courtesy"]},
    8: None,
}


@pytest.mark.it("PLACES should have a real place for each practice, or None if it's invented")
@pytest.mark.parametrize("number", list(PROOFS))
def test_places(number):
    place = load("PLACES").get(number)
    if PROOFS[number] is None:
        assert place is None, f"Practice {number}: read {place} again. Does it really do that?"
        return
    assert place is not None, f"Practice {number} is in the code. Keep looking"
    file_name, line = place
    path = HERE / file_name
    assert path.exists(), f"Practice {number}: {file_name} doesn't exist"
    lines = path.read_text(encoding="utf-8").splitlines()
    assert 1 <= line <= len(lines), f"Practice {number}: {file_name} doesn't have a line {line}"
    text = lines[line - 1]
    assert any(proof in text for proof in PROOFS[number].get(file_name, [])), (
        f"Practice {number}: line {line} of {file_name} is '{text.strip()}'. It doesn't prove it"
    )


@pytest.mark.it("LOANS_IN_MARCH should be the real number of loans that started in March")
def test_march():
    assert load("LOANS_IN_MARCH") == 3, "Count them in data/loans.json. A returned loan also counts"


@pytest.mark.it("WRONG_KEY should be the key that isn't in the file")
def test_key():
    assert load("WRONG_KEY") == "start", "Look at the word in brackets in report.py. Is it in data/loans.json?"
