from datetime import date

from lume.invoicing import days_overdue, delivery_charge, due_date, is_overdue
from lume.store import Line

from conftest import make_invoice


def test_due_14_days_after_the_invoice():
    assert due_date(make_invoice(on=date(2026, 10, 7))) == date(2026, 10, 21)


def test_not_overdue_on_the_due_date():
    inv = make_invoice(on=date(2026, 10, 7))
    assert not is_overdue(inv, date(2026, 10, 21))
    assert is_overdue(inv, date(2026, 10, 22))


def test_days_overdue():
    inv = make_invoice(on=date(2026, 10, 7))
    assert days_overdue(inv, date(2026, 10, 21)) == 0
    assert days_overdue(inv, date(2026, 11, 20)) == 30


def test_paid_is_never_overdue():
    inv = make_invoice(on=date(2026, 10, 7), paid_on=date(2026, 11, 10))
    assert days_overdue(inv, date(2026, 11, 20)) == 0


def test_delivery_free_in_porto_over_30():
    lines = (Line("Casa", 2, 2200),)  # €44
    assert delivery_charge(lines, in_porto=True) == 0
    assert delivery_charge(lines, in_porto=False) == 600


def test_delivery_charged_at_exactly_30():
    lines = (Line("Casa", 1, 3000),)
    assert delivery_charge(lines, in_porto=True) == 600
