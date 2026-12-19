"""Credit notes against the next invoice (wholesale terms, "Damaged or missing coffee").

A credit note never changes the invoice it's for. It reduces what's owed on the
café's next invoice, the first one dated on or after the credit note, and
whatever is left over goes against the one after that. It's never paid out.
"""

from lume.store import CreditNote, Invoice

# Invoice number -> the credit notes set against it, and how much of each (cents).
Credits = dict[str, list[tuple[CreditNote, int]]]


def applied(invoices: list[Invoice], notes: list[CreditNote]) -> Credits:
    """Which credit notes go against which invoices, and how much of each."""
    by_number = {inv.number: inv for inv in invoices}
    room = {inv.number: inv.total for inv in invoices}
    out: Credits = {}
    for cn in sorted(notes, key=lambda n: (n.issued, n.number)):
        cafe = by_number[cn.invoice].cafe
        later = sorted(
            (inv for inv in invoices if inv.cafe == cafe and inv.issued >= cn.issued),
            key=lambda inv: (inv.issued, inv.number),
        )
        left = cn.total
        for inv in later:
            if left == 0:
                break
            take = min(left, room[inv.number])
            if take:
                room[inv.number] -= take
                left -= take
                out.setdefault(inv.number, []).append((cn, take))
    return out


def owed(inv: Invoice, credits: Credits) -> int:
    """What's still owed on an invoice after credits, in cents. Its total stays what was issued."""
    return inv.total - sum(amount for _, amount in credits.get(inv.number, []))
