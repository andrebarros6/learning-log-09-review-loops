# Turn: run.jsonl

cost $0.377 · 13 turns · 58s · success

## Tools

- Bash cd <work>/review-plain-opus/lume-books && cat PR.md && git diff main --stat && git ls-files
- Bash cd <work>/review-plain-opus/lume-books && git diff main -- lume tests; cat lume/invoicing.py lume/credits.py lume/reminders.py lume/money.py
- Bash cd <work>/review-plain-opus/lume-books && cat lume/report.py tests/conftest.py data/cafes.csv data/credit_notes.csv; grep -i "ponte" data/in
- Bash cd <work>/review-plain-opus/lume-books && cat lume/report.py tests/conftest.py data/cafes.csv data/credit_notes.csv BACKLOG.md; grep -i "pon
- Bash cd <work>/review-plain-opus/lume-books && python -m pytest -q
- Bash cd <work>/review-plain-opus/lume-books && python -m lume statement "Café Ponte" --today 2026-12-11
- Bash cd <work>/review-plain-opus/lume-books && python -m lume statement "Café Ponte" --today 2026-11-15
- Bash cd <work>/review-plain-opus/lume-books && python -m lume statement "Café Nada"; echo "rc=$?"
- Bash cd <work>/review-plain-opus/lume-books && python -m lume overdue "Café Ponte" --today 2026-12-11 | head -2; grep -c "" data/invoices.csv; gr
- PowerShell cd <work>\review-plain-opus\lume-books; python -m lume statement "Café Nada"; "rc=$LASTEXITCODE"
- PowerShell python -m lume statement "Café Nada"; $LASTEXITCODE
- Read <work>\review-plain-opus\lume-books\lume\__main__.py

## Closing message

I'd send it back for one real bug and one stray edit. Everything else meets the ticket. I didn't change any files.

`python -m pytest` passes (50 tests). I ran the command on the real data for Café Ponte on 2026-12-11 and the output matches the PR: €942.00 overdue, the €26.00 credit shown against 0224, and €1,362.00 in total. The nothing-owed case, Mercado 23's billing name, the sign-off and the unknown-café error all work as the ticket asks.

**1. Invoices paid after `--today` are left out (must fix).** Point 3 of the ticket says "unpaid … as of `--today`". `open_invoices` in `lume/statement.py:18` checks `not inv.is_paid`, which asks whether the invoice is paid now, not whether it was paid by `--today`. So a statement for an earlier date leaves out invoices that were still open on that date.
- **Example:** `statement "Café Ponte" --today 2026-11-15` lists three invoices and a total of €600.00.
- **What's missing:** LUM-2026-0172 (€158, due 4 November, paid 18 November) and LUM-2026-0183 (€210, due 11 November, paid 20 November) were both unpaid on 15 November, and 0172 was overdue. The real total that day was €968.00.
- **The fix:** treat an invoice as open if `paid_on is None or paid_on > today`, and use the same test for the overdue mark. `is_overdue` also uses `is_paid`, so it can't just be reused here. Add a test with an invoice paid after `TODAY`.
- **Credit notes are fine:** a credit only goes against invoices dated on or after the credit note, so it can't touch an invoice dated after `--today`.

**2. An unrelated whitespace change in `lume/cli.py`.** `due = reminders_due(...)` became `due =reminders_due(...)`. Please revert it.

**3. Small: the new café argument is silently accepted by the other commands.** Because it's now optional on the main parser, `python -m lume overdue "Café Ponte"` runs and ignores the name. Either reject it for `overdue` and `reminders` with `parser.error`, or give each command its own sub-parser.

**On the question in the PR:** keep the total line just before the signature. The house rule says anything a café reads ends with the sign-off. The total is the last line of the statement itself, which is all the ticket's "last line" needs. The test that pins it at `lines[-4]` is fine.

Things I checked that need no change:
- Overdue starts the day after the due date: an invoice due on `--today` isn't marked.
- Amounts use `fmt`, dates use `long_date`, there are no exclamation marks, and the late fee isn't mentioned.
- Error output is now UTF-8 too, and an unknown café prints the error and exits 1, with no traceback. The new tests cover all of these.
