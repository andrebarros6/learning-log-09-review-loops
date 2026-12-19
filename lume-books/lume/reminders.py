"""Payment reminders. The terms promise one, the day after the due date, and no more."""

from datetime import date, timedelta

from lume.credits import Credits, owed
from lume.invoicing import due_date
from lume.money import fmt
from lume.store import Cafe, Invoice

REMINDER_AFTER_DAYS = 1


def reminders_due(invoices: list[Invoice], today: date, credits: Credits | None = None) -> list[Invoice]:
    """Unpaid invoices whose due date was exactly REMINDER_AFTER_DAYS ago, unless credits cover them."""
    return [
        inv
        for inv in invoices
        if not inv.is_paid
        and owed(inv, credits or {}) > 0
        and today - due_date(inv) == timedelta(days=REMINDER_AFTER_DAYS)
    ]


def long_date(d: date) -> str:
    """20 November. Customers read this, so no ISO dates."""
    return f"{d.day} {d:%B}"


def reminder_email(inv: Invoice, cafe: Cafe, credits: Credits | None = None) -> str:
    credits = credits or {}
    less = "".join(f", less credit note {cn.number} ({fmt(a)})" for cn, a in credits.get(inv.number, []))
    still = f", so {fmt(owed(inv, credits))}" if less else ""
    first_name = cafe.contact.split()[0]
    return (
        f"To: {cafe.email}\n"
        f"Subject: Invoice {inv.number}\n"
        f"\n"
        f"Dear {first_name},\n"
        f"\n"
        f"A quick reminder that invoice {inv.number} for {cafe.name}, "
        f"{fmt(inv.total)}{less}{still}, was due on {long_date(due_date(inv))}. "
        f"We'd be grateful if you could kindly remit payment by bank transfer.\n"
        f"\n"
        f"If you've already paid, thank you, and please ignore this.\n"
        f"\n"
        f"Inês\n"
        f"Torrefação Lume\n"
    )
