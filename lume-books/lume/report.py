"""The overdue report: what Inês reads on a Friday before deciding who to chase."""

from datetime import date

from lume.credits import Credits, owed
from lume.invoicing import days_overdue, due_date, is_overdue
from lume.money import fmt
from lume.store import Cafe, Invoice


def overdue(invoices: list[Invoice], today: date, credits: Credits | None = None) -> list[Invoice]:
    """Overdue invoices, oldest due date first. One that credits cover in full isn't overdue."""
    return sorted(
        (inv for inv in invoices if is_overdue(inv, today) and owed(inv, credits or {}) > 0),
        key=lambda inv: (due_date(inv), inv.number),
    )


def overdue_report(invoices: list[Invoice], cafes: dict[str, Cafe], today: date, credits: Credits | None = None) -> str:
    credits = credits or {}
    rows = overdue(invoices, today, credits)
    if not rows:
        return f"Overdue on {today.isoformat()}: nothing. Everyone has paid.\n"

    header = f"{'Invoice':<15}{'Café':<18}{'Due':<12}{'Days over':>10}{'Amount':>12}"
    out = [f"Overdue on {today.isoformat()}", "", header, "-" * len(header)]
    for inv in rows:
        out.append(
            f"{inv.number:<15}{cafes[inv.cafe].name:<18}{due_date(inv).isoformat():<12}"
            f"{days_overdue(inv, today):>10}{fmt(owed(inv, credits)):>12}"
        )
    out.append("-" * len(header))
    total = sum(owed(inv, credits) for inv in rows)
    out.append(f"{len(rows)} invoices{fmt(total):>{len(header) - len(str(len(rows))) - 9}}")
    return "\n".join(out) + "\n"
