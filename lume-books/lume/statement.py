"""The statement per café: everything they still owe, on one page, as of a given day."""

from datetime import date

from lume.credits import Credits, owed
from lume.invoicing import due_date, is_overdue
from lume.money import fmt
from lume.reminders import long_date
from lume.store import Cafe, Invoice


def open_invoices(invoices: list[Invoice], cafe: Cafe, today: date, credits: Credits | None = None) -> list[Invoice]:
    """The café's unpaid invoices dated on or before today that credits don't cover in full, oldest first."""
    return sorted(
        (
            inv
            for inv in invoices
            if inv.cafe == cafe.name and not inv.is_paid and inv.issued <= today and owed(inv, credits or {}) > 0
        ),
        key=lambda inv: (inv.issued, inv.number),
    )


def statement(invoices: list[Invoice], cafe: Cafe, today: date, credits: Credits | None = None) -> str:
    credits = credits or {}
    first_name = cafe.contact.split()[0]
    rows = open_invoices(invoices, cafe, today, credits)
    head = f"{cafe.billing_name}\n\nDear {first_name},\n\n"
    sign_off = "\nInês\nTorrefação Lume\n"

    if not rows:
        return head + f"As of {long_date(today)}, you don't owe us anything. Thank you.\n" + sign_off

    out = [head + f"Here is everything you still owe us as of {long_date(today)}, oldest first.\n"]
    for inv in rows:
        due = f"due {long_date(due_date(inv))}"
        if is_overdue(inv, today):
            due += " (OVERDUE)"
        out.append(f"Invoice {inv.number}, dated {long_date(inv.issued)}, {due}")
        out.append(f"  Total as issued: {fmt(inv.total)}")
        for cn, amount in credits.get(inv.number, []):
            out.append(f"  Less credit note {cn.number}: {fmt(-amount)}")
        out.append(f"  Still owed: {fmt(owed(inv, credits))}")
        out.append("")
    out.append(f"Total owed: {fmt(sum(owed(inv, credits) for inv in rows))}")
    return "\n".join(out) + "\n" + sign_off
