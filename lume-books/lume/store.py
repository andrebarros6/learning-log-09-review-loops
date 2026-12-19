"""Reading the books. The CSVs in data/ are the real records: read them, never write them."""

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from lume.money import to_cents


@dataclass(frozen=True)
class Line:
    coffee: str
    kg: int
    price_per_kg: int  # cents


@dataclass(frozen=True)
class Invoice:
    number: str
    issued: date
    cafe: str
    lines: tuple[Line, ...]
    delivery: int  # cents
    total: int  # cents, ex VAT, delivery included
    paid_on: date | None

    @property
    def is_paid(self) -> bool:
        return self.paid_on is not None


@dataclass(frozen=True)
class Cafe:
    name: str
    contact: str
    email: str
    billing_name: str
    area: str
    in_porto: bool


def parse_lines(text: str) -> tuple[Line, ...]:
    """"Casa 6 kg @ 22; Ribeira 2 kg @ 26" -> two Lines."""
    lines = []
    for part in text.split(";"):
        part = part.strip()
        try:
            left, price = part.rsplit("@", 1)
            coffee, kg, unit = left.strip().rsplit(" ", 2)
            if unit != "kg":
                raise ValueError
            lines.append(Line(coffee=coffee, kg=int(kg), price_per_kg=to_cents(price)))
        except ValueError:
            raise ValueError(f"can't read invoice line: {part!r}") from None
    return tuple(lines)


def load_invoices(path: Path) -> list[Invoice]:
    invoices = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            inv = Invoice(
                number=row["invoice"],
                issued=date.fromisoformat(row["date"]),
                cafe=row["cafe"],
                lines=parse_lines(row["lines"]),
                delivery=to_cents(row["delivery_eur"]),
                total=to_cents(row["total_eur"]),
                paid_on=date.fromisoformat(row["paid_on"]) if row["paid_on"] else None,
            )
            check(inv)
            invoices.append(inv)
    return invoices


@dataclass(frozen=True)
class CreditNote:
    number: str
    issued: date
    invoice: str
    lines: tuple[Line, ...]
    total: int  # cents, ex VAT


def load_credit_notes(path: Path, invoices: list[Invoice]) -> list[CreditNote]:
    """No file, no credit notes."""
    if not path.exists():
        return []
    by_number = {inv.number: inv for inv in invoices}
    notes = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cn = CreditNote(
                number=row["credit_note"],
                issued=date.fromisoformat(row["date"]),
                invoice=row["invoice"],
                lines=parse_lines(row["lines"]),
                total=to_cents(row["total_eur"]),
            )
            check_credit_note(cn, by_number)
            notes.append(cn)
    return notes


def check_credit_note(cn: CreditNote, invoices: dict[str, Invoice]) -> None:
    """As strict as the invoice check: the coffee, the kg and the price have to be on the invoice it's for."""
    inv = invoices.get(cn.invoice)
    if inv is None:
        raise ValueError(f"{cn.number}: no invoice {cn.invoice}")
    for line in cn.lines:
        on_invoice = [ln for ln in inv.lines if ln.coffee == line.coffee and ln.price_per_kg == line.price_per_kg]
        if not on_invoice or line.kg > sum(ln.kg for ln in on_invoice):
            raise ValueError(f"{cn.number}: {inv.number} had no {line.kg} kg of {line.coffee} at that price")
    if cn.total != sum(ln.kg * ln.price_per_kg for ln in cn.lines):
        raise ValueError(f"{cn.number}: total {cn.total} doesn't match its lines")


def load_cafes(path: Path) -> dict[str, Cafe]:
    cafes = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cafes[row["cafe"]] = Cafe(
                name=row["cafe"],
                contact=row["contact"],
                email=row["email"],
                billing_name=row["billing_name"],
                area=row["area"],
                in_porto=row["in_porto"] == "yes",
            )
    return cafes


def check(inv: Invoice) -> None:
    """The total in the books has to match its lines. If it doesn't, stop: someone edited the CSV by hand."""
    expected = sum(line.kg * line.price_per_kg for line in inv.lines) + inv.delivery
    if inv.total != expected:
        raise ValueError(f"{inv.number}: total {inv.total} doesn't match its lines ({expected})")
