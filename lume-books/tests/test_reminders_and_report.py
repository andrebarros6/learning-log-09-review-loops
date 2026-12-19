from datetime import date

from lume.reminders import reminder_email, reminders_due
from lume.report import overdue, overdue_report

from conftest import make_invoice


def test_one_reminder_the_day_after_the_due_date():
    inv = make_invoice(on=date(2026, 11, 4))  # due 18 November
    assert reminders_due([inv], date(2026, 11, 18)) == []
    assert reminders_due([inv], date(2026, 11, 19)) == [inv]
    assert reminders_due([inv], date(2026, 11, 20)) == []


def test_no_reminder_once_paid():
    inv = make_invoice(on=date(2026, 11, 4), paid_on=date(2026, 11, 18))
    assert reminders_due([inv], date(2026, 11, 19)) == []


def test_reminder_email(cafes):
    text = reminder_email(make_invoice(on=date(2026, 11, 4), total=21000), cafes["Café Ponte"])
    assert text.startswith("To: joao@cafeponte.pt\n")
    assert "Dear João," in text
    assert "€210.00, was due on 18 November" in text
    assert "!" not in text
    assert text.rstrip().endswith("Inês\nTorrefação Lume")


def test_overdue_oldest_first():
    newer = make_invoice("LUM-2026-0002", on=date(2026, 10, 14))
    older = make_invoice("LUM-2026-0001", on=date(2026, 10, 7))
    paid = make_invoice("LUM-2026-0003", on=date(2026, 9, 30), paid_on=date(2026, 10, 1))
    assert overdue([newer, paid, older], date(2026, 11, 20)) == [older, newer]


def test_report(cafes):
    invoices = [make_invoice(on=date(2026, 10, 7), total=18400), make_invoice("LUM-2026-0002", on=date(2026, 10, 14), total=20600)]
    report = overdue_report(invoices, cafes, date(2026, 11, 20))
    assert "LUM-2026-0001  Café Ponte        2026-10-21          30     €184.00" in report
    assert "2 invoices" in report and "€390.00" in report


def test_report_when_nothing_is_overdue(cafes):
    assert "nothing" in overdue_report([], cafes, date(2026, 11, 20))
