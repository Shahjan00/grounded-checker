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


def test_number_in_unrelated_reference_sentence():
    evidence = "Applicants must submit the form within 14 days of receiving the notice."
    reference = f"{evidence} The office has 30 employees."
    answer = "Applicants must submit the form within 30 days of receiving the notice."

    assert check(reference, answer) == [
        {"claim": answer, "verdict": "unsupported", "evidence": evidence}
    ]
