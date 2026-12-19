"""Dates and charges from the wholesale terms (docs/wholesale-terms.md)."""

from datetime import date, timedelta

from lume.store import Invoice, Line

PAYMENT_DAYS = 14
FREE_DELIVERY_OVER = 3000  # cents, Porto only
DELIVERY_CHARGE = 600  # cents


def due_date(inv: Invoice) -> date:
    return inv.issued + timedelta(days=PAYMENT_DAYS)


def is_overdue(inv: Invoice, today: date) -> bool:
    return not inv.is_paid and today > due_date(inv)


def days_overdue(inv: Invoice, today: date) -> int:
    """0 if it isn't overdue."""
    if not is_overdue(inv, today):
        return 0
    return (today - due_date(inv)).days


def subtotal(lines: tuple[Line, ...]) -> int:
    return sum(line.kg * line.price_per_kg for line in lines)


def delivery_charge(lines: tuple[Line, ...], in_porto: bool) -> int:
    if in_porto and subtotal(lines) > FREE_DELIVERY_OVER:
        return 0
    return DELIVERY_CHARGE
