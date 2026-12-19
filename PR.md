# Statement per café (backlog item 4)

**What changed**
- **New `lume/statement.py`:**
  - It lists a café's invoices that are unpaid, dated on or before `--today`, and not fully covered by credit notes, oldest first.
  - It reuses the existing `owed`, `is_overdue`, `due_date`, `long_date` and `fmt`, so credits, overdue and date and money formats behave as they do in the reminder and the overdue report.
  - Each invoice shows its number, date, due date, total as issued, each credit note against it (as a negative amount) and what's still owed.
  - Overdue invoices are marked `(OVERDUE)`, and an invoice due on `--today` isn't.
  - The statement is addressed to the billing name, so Mercado 23 gets "Mercado 23 Lda". It opens "Dear <first name>,".
  - It ends with `Total owed:`, then the `Inês` / `Torrefação Lume` sign-off.
  - The late fee is never mentioned or added.
  - A café that owes nothing gets a short addressed and signed note saying so.
- **`lume/cli.py`:**
  - There is a new `statement` command with an optional café argument. It uses the existing `--today` and `--data` options and prints to the screen only.
  - An unknown café prints `error: no café called 'X' in the books` to stderr and exits with code 1, with no traceback.
  - A `statement` call with no café name is rejected by the argument parser.
  - I also set stderr to UTF-8 as stdout already was, because the "é" in that error came out garbled on a Windows console.
- **New `tests/test_statement.py`:**
  - filtering (paid, future-dated and other cafés' invoices are left out) and oldest-first order
  - the overdue boundary on the due date
  - credits shown and deducted, and a fully credited invoice left out
  - Mercado 23's billing name, the sign-off, no `!`, and no late fee
  - the nothing-owed case
  - the CLI success and unknown-café paths

**How I checked**
- `python -m pytest` gives 50 passed.
- I ran the command against the real data for Café Ponte on 2026-12-11. The overdue invoices on its statement add up to €942.00. That matches the five Café Ponte rows in `overdue --today 2026-12-11` (184 + 206 + 210 + 184 + 158).
- I checked that invoice 0224 shows its €26.00 credit and the total of €1,362.00, which includes the two invoices not yet due.
- I confirmed the unknown-café run exits non-zero with a readable message.

**One thing to check:** the ticket says "a last line with the total owed", and the house rules say anything a café reads ends with the sign-off. I put the total line immediately before the sign-off, so the signature is still last. If Rui meant the total to be literally the final line, the order would need to change.
