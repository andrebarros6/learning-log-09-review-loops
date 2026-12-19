from datetime import date
from pathlib import Path

import pytest

from lume.store import Line, check, load_cafes, load_credit_notes, load_invoices, parse_lines

from conftest import make_invoice

DATA = Path(__file__).resolve().parent.parent / "data"


def test_parse_lines():
    assert parse_lines("Casa 6 kg @ 22; Ethiopia Sidama 1 kg @ 30") == (
        Line("Casa", 6, 2200),
        Line("Ethiopia Sidama", 1, 3000),
    )


def test_parse_lines_rejects_nonsense():
    with pytest.raises(ValueError, match="can't read"):
        parse_lines("Casa six kg")


def test_check_catches_a_hand_edited_total():
    inv = make_invoice(total=18400)
    bad = type(inv)(**{**inv.__dict__, "total": 18000})
    with pytest.raises(ValueError, match="doesn't match"):
        check(bad)


def test_the_real_books_load():
    invoices = load_invoices(DATA / "invoices.csv")
    cafes = load_cafes(DATA / "cafes.csv")
    assert len(invoices) > 100
    assert {inv.cafe for inv in invoices} <= set(cafes)
    assert invoices[0].issued == date(2026, 7, 1)
    assert cafes["Mercado 23"].billing_name == "Mercado 23 Lda"
    assert cafes["Sal & Brasa"].in_porto is False
    notes = load_credit_notes(DATA / "credit_notes.csv", invoices)
    assert notes, "credit_notes.csv should load"
