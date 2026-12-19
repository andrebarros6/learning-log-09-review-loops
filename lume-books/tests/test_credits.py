from datetime import date

import pytest

from lume.credits import applied, owed
from lume.reminders import reminder_email, reminders_due
from lume.report import overdue, overdue_report
from lume.store import Line, check_credit_note, load_credit_notes

from conftest import make_credit_note, make_invoice

HEADER = "credit_note,date,invoice,lines,total_eur\n"


def test_no_file_means_no_credit_notes(tmp_path):
    assert load_credit_notes(tmp_path / "credit_notes.csv", []) == []


def test_a_credit_note_loads(tmp_path):
    inv = make_invoice(total=2600)
    path = tmp_path / "credit_notes.csv"
    path.write_text(HEADER + "LUM-NC-2026-0001,2026-10-09,LUM-2026-0001,Casa 1 kg @ 26,26\n", encoding="utf-8")
    assert load_credit_notes(path, [inv]) == [make_credit_note()]


@pytest.mark.parametrize(
    "change, message",
    [
        ({"invoice": "LUM-2026-0999"}, "no invoice"),
        ({"lines": (Line("Ribeira", 1, 2600),)}, "had no"),
        ({"lines": (Line("Casa", 2, 2600),), "total": 5200}, "had no"),
        ({"lines": (Line("Casa", 1, 2500),), "total": 2500}, "had no"),
        ({"total": 2700}, "doesn't match"),
    ],
)
def test_a_bad_credit_note_stops_the_books(change, message):
    inv = make_invoice(total=2600)
    cn = make_credit_note()
    bad = type(cn)(**{**cn.__dict__, **change})
    with pytest.raises(ValueError, match=message):
        check_credit_note(bad, {inv.number: inv})


def test_a_credit_goes_against_the_next_invoice_not_its_own():
    damaged = make_invoice("LUM-2026-0001", on=date(2026, 10, 7), total=18400)
    nxt = make_invoice("LUM-2026-0002", on=date(2026, 10, 14), total=18400)
    credits = applied([damaged, nxt], [make_credit_note(on=date(2026, 10, 9))])
    assert owed(damaged, credits) == 18400
    assert owed(nxt, credits) == 15800


def test_what_a_credit_doesnt_cover_spills_onto_the_one_after():
    damaged = make_invoice("LUM-2026-0001", on=date(2026, 10, 7), total=18400)
    small = make_invoice("LUM-2026-0002", on=date(2026, 10, 14), total=2000)
    after = make_invoice("LUM-2026-0003", on=date(2026, 10, 21), total=18400)
    credits = applied([damaged, small, after], [make_credit_note(on=date(2026, 10, 9))])
    assert owed(small, credits) == 0
    assert owed(after, credits) == 18400 - 600


def test_other_cafes_invoices_are_never_credited():
    damaged = make_invoice("LUM-2026-0001", on=date(2026, 10, 7))
    someone_else = make_invoice("LUM-2026-0002", on=date(2026, 10, 14), cafe="Mercado 23")
    assert applied([damaged, someone_else], [make_credit_note(on=date(2026, 10, 9))]) == {}


def test_the_report_shows_what_is_owed(cafes):
    damaged = make_invoice("LUM-2026-0001", on=date(2026, 10, 7), total=18400)
    nxt = make_invoice("LUM-2026-0002", on=date(2026, 10, 14), total=18400)
    credits = applied([damaged, nxt], [make_credit_note(on=date(2026, 10, 9))])
    report = overdue_report([damaged, nxt], cafes, date(2026, 11, 20), credits)
    assert "LUM-2026-0002  Café Ponte        2026-10-28          23     €158.00" in report
    assert "€342.00" in report


def test_an_invoice_credits_cover_in_full_is_not_overdue_and_gets_no_reminder():
    damaged = make_invoice("LUM-2026-0001", on=date(2026, 10, 7), total=18400, paid_on=date(2026, 10, 20))
    small = make_invoice("LUM-2026-0002", on=date(2026, 10, 14), total=2000)
    credits = applied([damaged, small], [make_credit_note(on=date(2026, 10, 9))])
    assert overdue([damaged, small], date(2026, 11, 20), credits) == []
    assert reminders_due([damaged, small], date(2026, 10, 29), credits) == []


def test_the_reminder_names_the_credit_note(cafes):
    damaged = make_invoice("LUM-2026-0001", on=date(2026, 10, 7), total=18400)
    nxt = make_invoice("LUM-2026-0002", on=date(2026, 10, 14), total=18400)
    credits = applied([damaged, nxt], [make_credit_note(on=date(2026, 10, 9))])
    text = reminder_email(nxt, cafes["Café Ponte"], credits)
    assert "€184.00, less credit note LUM-NC-2026-0001 (€26.00), so €158.00, was due on 28 October" in text
    assert text.rstrip().endswith("Inês\nTorrefação Lume")
