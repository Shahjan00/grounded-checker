import pytest

from checker import check
from examples import EXAMPLES


@pytest.mark.parametrize("verdict", ["supported", "unsupported", "partly supported"])
def test_check(verdict):
    reference, answer, evidence = EXAMPLES[verdict]

    assert check(reference, answer) == [
        {"claim": answer, "verdict": verdict, "evidence": evidence}
    ]


def test_contradiction():
    reference, answer, evidence = EXAMPLES["contradiction"]

    assert check(reference, answer) == [
        {"claim": answer, "verdict": "unsupported", "evidence": evidence}
    ]
