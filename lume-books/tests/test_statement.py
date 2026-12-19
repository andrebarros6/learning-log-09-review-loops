from datetime import date

from lume.cli import main
from lume.credits import applied
from lume.statement import open_invoices, statement

from conftest import make_credit_note, make_invoice

TODAY = date(2026, 12, 11)


def test_lists_open_invoices_oldest_first(cafes):
    newer = make_invoice("LUM-2026-0002", on=date(2026, 12, 2))
    older = make_invoice("LUM-2026-0001", on=date(2026, 11, 4))
    paid = make_invoice("LUM-2026-0003", on=date(2026, 11, 10), paid_on=date(2026, 11, 12))
    future = make_invoice("LUM-2026-0004", on=date(2026, 12, 12))
    other = make_invoice("LUM-2026-0005", on=date(2026, 11, 5), cafe="Mercado 23")
    got = open_invoices([newer, paid, future, other, older], cafes["Café Ponte"], TODAY)
    assert got == [older, newer]


def test_invoice_dated_today_is_listed(cafes):
    inv = make_invoice(on=TODAY)
    assert open_invoices([inv], cafes["Café Ponte"], TODAY) == [inv]


def test_overdue_marked_but_not_on_the_due_date(cafes):
    due_today = make_invoice("LUM-2026-0001", on=date(2026, 11, 27))  # due 11 December
    day_late = make_invoice("LUM-2026-0002", on=date(2026, 11, 26))  # due 10 December
    text = statement([due_today], cafes["Café Ponte"], TODAY)
    assert "due 11 December\n" in text and "OVERDUE" not in text
    assert "due 10 December (OVERDUE)" in statement([day_late], cafes["Café Ponte"], TODAY)


def test_credit_shown_and_deducted(cafes):
    a = make_invoice("LUM-2026-0001", on=date(2026, 11, 4), total=18400)
    b = make_invoice("LUM-2026-0002", on=date(2026, 11, 11), total=20600)
    cn = make_credit_note(on=date(2026, 11, 9), invoice=a.number, total=2600)
    text = statement([a, b], cafes["Café Ponte"], TODAY, applied([a, b], [cn]))
    assert "Total as issued: €206.00" in text
    assert "Less credit note LUM-NC-2026-0001: -€26.00" in text
    assert "Still owed: €180.00" in text
    assert "Total owed: €364.00" in text


def test_invoice_covered_by_credit_is_left_out(cafes):
    a = make_invoice("LUM-2026-0001", on=date(2026, 11, 4), total=2600)
    b = make_invoice("LUM-2026-0002", on=date(2026, 11, 11), total=2600)
    cn = make_credit_note(on=date(2026, 11, 9), invoice=a.number, total=2600)
    text = statement([a, b], cafes["Café Ponte"], TODAY, applied([a, b], [cn]))
    assert "LUM-2026-0002" not in text
    assert "LUM-2026-0001" in text


def test_layout_addressing_and_signature(cafes):
    text = statement([make_invoice(on=date(2026, 11, 4), cafe="Mercado 23")], cafes["Mercado 23"], TODAY)
    assert text.startswith("Mercado 23 Lda\n\nDear Rui,\n")
    assert "dated 4 November, due 18 November (OVERDUE)" in text
    assert "!" not in text
    assert "late fee" not in text.lower()
    lines = text.rstrip().splitlines()
    assert lines[-2:] == ["Inês", "Torrefação Lume"]
    assert lines[-4] == "Total owed: €184.00"


def test_nothing_owed(cafes):
    text = statement([make_invoice(paid_on=date(2026, 10, 20))], cafes["Café Ponte"], TODAY)
    assert text.startswith("Café Ponte\n\nDear João,\n")
    assert "don't owe us anything" in text
    assert text.rstrip().endswith("Inês\nTorrefação Lume")


def test_cli_statement(capsys):
    assert main(["statement", "Café Ponte", "--today", "2026-12-11"]) == 0
    out = capsys.readouterr().out
    assert "Dear João," in out and "Total owed:" in out and "(OVERDUE)" in out


def test_cli_unknown_cafe(capsys):
    assert main(["statement", "Café Nada", "--today", "2026-12-11"]) == 1
    captured = capsys.readouterr()
    assert "Café Nada" in captured.err and captured.out == ""
