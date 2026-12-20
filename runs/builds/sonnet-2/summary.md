# Turn: run.jsonl

cost $0.296 · 32 turns · 89s · success

## Tools

- Bash git ls-files && wc -l lume/*.py && cat lume/__main__.py lume/invoicing.py lume/money.py
- Bash git ls-files
- Read <work>\build-sonnet-2\lume-books\lume\cli.py
- Read <work>\build-sonnet-2\lume-books\lume\invoicing.py
- Read <work>\build-sonnet-2\lume-books\lume\credits.py
- Read <work>\build-sonnet-2\lume-books\lume\reminders.py
- Read <work>\build-sonnet-2\lume-books\lume\store.py
- Read <work>\build-sonnet-2\lume-books\lume\money.py
- Read <work>\build-sonnet-2\lume-books\lume\report.py
- Bash cat BACKLOG.md docs/wholesale-terms.md data/cafes.csv data/credit_notes.csv tests/conftest.py README.md; head -50 data/invoices.csv; sed -n 1,60p tests/tes
- Bash cat > lume/statement.py <<'EOF'
"""A statement per café: everything they still owe, on one page."""

from datetime import date

from lume.credits import Cr
- Write <work>\build-sonnet-2\lume-books\lume\statement.py
- Edit <work>\build-sonnet-2\lume-books\lume\cli.py
- Edit <work>\build-sonnet-2\lume-books\lume\cli.py
- Edit <work>\build-sonnet-2\lume-books\lume\cli.py
- Edit <work>\build-sonnet-2\lume-books\lume\cli.py
- Edit <work>\build-sonnet-2\lume-books\lume\cli.py
- PowerShell python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement "Mercado 23" --today 2026-12-11; python -m lume statement Nope; "r
- PowerShell python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement "Mercado 23" --today 2026-12-11; python -m lume statement Nope; "r
- PowerShell python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement "Mercado 23" --today 2026-12-11; python -m lume statement Nope; ec
- PowerShell python -m lume statement 'Café Ponte' --today 2026-12-11
- PowerShell python -m lume statement 'Mercado 23' --today 2026-12-11
- PowerShell python -m lume statement Nope; python -c "print('ok')"
- Bash python -m lume statement "Café Ponte" --today 2026-12-11
- Bash python -m lume statement "Mercado 23" --today 2026-12-11 | head -12; python -m lume statement Nope; echo rc=$?; python -m lume statement "Grão Fino" --toda
- Bash python -m lume statement Nope
- Bash python -m lume statement "Mercado 23" --today 2026-12-11
- Edit <work>\build-sonnet-2\lume-books\lume\cli.py
- Write <work>\build-sonnet-2\lume-books\tests\test_statement.py
- Bash python -m pytest -q
- Edit <work>\build-sonnet-2\lume-books\README.md

## Closing message

Item 4 is built: `python -m lume statement "Café Ponte" --today 2026-12-11` now prints the statement, and `python -m pytest` passes (52 tests). I haven't committed anything, and I left the backlog item unticked since the backlog says to tick it when merged.

Here is the pull request description:

---

## Statement per café (backlog item 4)

**What changed**
- New `lume/statement.py` builds the statement. It's printed to the screen and nothing is written to a file.
- `lume/cli.py` gets a `statement` command that takes the café name, `--today` and `--data`. `overdue` and `reminders` are unchanged.
- The statement is addressed to the café's billing name (Mercado 23 Lda for Mercado 23) and opens `Dear <first name>,`.
- It lists every invoice the café still owes something on, oldest first. For each one it shows:
  - the number, the date and the due date
  - the total as issued
  - each credit note's number and the amount that went against that invoice
  - what's still owed
- Invoices past their due date are marked `- OVERDUE`. One due on `--today` is not.
- A `Total owed:` line follows the list. It's the sum of what's still owed on the listed invoices and never includes the late fee.
- The statement ends with `Inês` and `Torrefação Lume` on two lines. Dates are written "20 November", amounts use `fmt`, and there are no exclamation marks.
- A café that owes nothing gets a short "Nothing is owed" statement, still addressed and signed.
- An unknown café prints `No café called 'X' in the books.` to stderr and exits with code 1, with no traceback.
- The CLI now also sets stderr to UTF-8, so that message displays correctly on a Windows console.
- The README has a line for the new command.

**Judgement calls**
- **Credit notes are counted as of `--today`.** A credit note dated after `--today` is ignored, so a past statement shows what the café was told then. Credits are still set against the next invoice, as in `credits.py`.
- **"Unpaid" is also as of `--today`.** An invoice paid after `--today` still counts as open.
- **The total is the last line of the invoice list, with the sign-off after it.** Every other thing a café reads ends with the signature, so I kept that. If you'd rather the total were literally the final line, it's a one-line move.
- **A credit note's number is shown on the invoice it was set against.** That is the invoice after the one it was raised for. For example, credit note 0001 was raised for LUM-2026-0213 and shows up under LUM-2026-0224.
- The command needs a café, and the other commands refuse one.

**How I checked it**
- `python -m pytest` gives 52 passed. The 11 new tests in `tests/test_statement.py` cover:
  - ordering and the total
  - the due-today boundary
  - exclusions: paid, future-dated, another café, and fully credited invoices
  - an invoice paid after `--today`
  - credit display, and a credit note dated after `--today`
  - the Mercado 23 billing name
  - no late fee
  - the empty statement
  - the command's output, the unknown café exit code, and a missing café argument
- I ran the real data for Café Ponte (€1,362.00 over 7 invoices, one with a credit) and for Mercado 23 (addressed to Mercado 23 Lda, 3 invoices). I also ran an unknown café, which exited 1 with the error on stderr.

---
