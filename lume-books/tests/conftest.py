from datetime import date

import pytest

from lume.store import Cafe, CreditNote, Invoice, Line


def make_invoice(number="LUM-2026-0001", on=date(2026, 10, 7), cafe="Café Ponte", total=18400, paid_on=None):
    """A one-line invoice whose total matches its lines."""
    return Invoice(
        number=number,
        issued=on,
        cafe=cafe,
        lines=(Line(coffee="Casa", kg=1, price_per_kg=total),),
        delivery=0,
        total=total,
        paid_on=paid_on,
    )


def make_credit_note(number="LUM-NC-2026-0001", on=date(2026, 10, 9), invoice="LUM-2026-0001", total=2600):
    """A one-line credit note whose total matches its lines."""
    return CreditNote(
        number=number,
        issued=on,
        invoice=invoice,
        lines=(Line(coffee="Casa", kg=1, price_per_kg=total),),
        total=total,
    )


@pytest.fixture
def cafes():
    return {
        "Café Ponte": Cafe("Café Ponte", "João Sá", "joao@cafeponte.pt", "Café Ponte", "Ribeira", True),
        "Mercado 23": Cafe("Mercado 23", "Rui Costa", "rui@mercado23.pt", "Mercado 23 Lda", "Bolhão", True),
    }
