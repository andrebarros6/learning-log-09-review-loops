import pytest

from lume.money import fmt, to_cents


@pytest.mark.parametrize("text, cents", [("148", 14800), ("148.5", 14850), ("148.50", 14850), ("0", 0), (" 6 ", 600)])
def test_to_cents(text, cents):
    assert to_cents(text) == cents


@pytest.mark.parametrize("text", ["", "abc", "1.005"])
def test_to_cents_rejects(text):
    with pytest.raises(ValueError):
        to_cents(text)


@pytest.mark.parametrize("cents, text", [(14800, "€148.00"), (5, "€0.05"), (118700, "€1,187.00"), (-500, "-€5.00")])
def test_fmt(cents, text):
    assert fmt(cents) == text
