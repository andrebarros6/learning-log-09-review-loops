"""Money is integer cents everywhere. Convert at the edges only."""

from decimal import Decimal, InvalidOperation


def to_cents(euros: str) -> int:
    """Parse a euro amount from the books ("148", "148.5", "148.50") into cents."""
    try:
        value = Decimal(euros.strip())
    except InvalidOperation:
        raise ValueError(f"not an amount: {euros!r}") from None
    cents = value * 100
    if cents != cents.to_integral_value():
        raise ValueError(f"more than two decimal places: {euros!r}")
    return int(cents)


def fmt(cents: int) -> str:
    """€148.00, or -€5.00 for a credit."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}€{cents // 100:,}.{cents % 100:02d}"
