# Turn: run.jsonl

cost $0.228 · 21 turns · 62s · success

## Tools

- Bash git ls-files && cat lume/*.py && ls; cat BACKLOG* 2>/dev/null | head -50
- Bash cat data/cafes.csv; cat tests/conftest.py; head -30 tests/test_reminders_and_report.py; grep -n -i "paid\|credit" docs/wholesale-terms.md | head -20
- Bash cat > lume/statement.py <<'EOF'
"""The statement per café: everything they still owe, on one page."""

from datetime import date

from lume.credits import 
- Bash git status --short; ls lume tests
- Write <work>\build-sonnet-1\lume-books\lume\statement.py
- Write <work>\build-sonnet-1\lume-books\tests\test_statement.py
- Edit <work>\build-sonnet-1\lume-books\lume\cli.py
- Edit <work>\build-sonnet-1\lume-books\lume\cli.py
- Edit <work>\build-sonnet-1\lume-books\lume\cli.py
- Edit <work>\build-sonnet-1\lume-books\lume\cli.py
- Bash python -m pytest -q 2>&1 | tail -15; python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement Nope; echo "exit $?"
- PowerShell python -m pytest -q; python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement Nope; "exit $LASTEXITCODE"
- PowerShell python -m pytest -q
- PowerShell python -m lume statement "Café Ponte" --today 2026-12-11
- PowerShell python -m lume statement Nope; Write-Output $LASTEXITCODE
- Bash python -m pytest -q
- Bash python -m lume statement "Café Ponte" --today 2026-12-11
- Bash python -m lume statement Nope
- Edit <work>\build-sonnet-1\lume-books\lume\cli.py
- Bash python -m pytest -q

## Closing message

`python -m lume statement "Café Ponte" --today 2026-12-11` now works, and `python -m pytest` passes (47 tests, 6 of them new). I haven't committed anything or ticked item 4 on the backlog, since the backlog says to tick when merged.

## Pull request description

**What changed**
- **New `lume/statement.py`:**
  - `open_invoices` picks the café's invoices that are unpaid, dated on or before `--today`, and not fully covered by credit notes, oldest first.
  - `statement` prints the page. It's addressed to the billing name (Mercado 23 Lda for Mercado 23) and opens `Dear <first name>,`.
  - Each invoice shows its number, date, due date, total as issued, each credit note with the amount that went against it, and what's still owed.
  - Overdue invoices are marked `OVERDUE`. One due on `--today` isn't marked.
  - The last line is `Total owed:`, the sum of what's still owed on the listed invoices. The late fee isn't used or mentioned.
  - A café that owes nothing gets a short "you owe us nothing" statement, still addressed and signed.
  - The statement is signed `Inês` and `Torrefação Lume` on two lines. Dates are written "20 November", amounts use `fmt`, and there are no exclamation marks.
- **`lume/cli.py`:**
  - There's a new `statement` command with an optional café argument. `--today` and `--data` work as they do for the other commands, and nothing is written to a file.
  - A café that isn't in the books prints `No café called 'X' in the books.` to stderr and exits 1, with no traceback.
  - I also set stderr to UTF-8, because the error text with "café" came out garbled on a Windows console.
- **New `tests/test_statement.py`:**
  - Ordering and total, and the overdue boundary on the due date.
  - Exclusions: paid, dated after `--today`, another café's, fully credited.
  - The credit line and the total owed, the billing name, and the "owes nothing" case.
  - The CLI, including the unknown café and its exit code.

**How it was checked**
- `python -m pytest` passes.
- I ran the command on the real data for Café Ponte on 2026-12-11. It listed 7 invoices, and the one carrying credit note LUM-NC-2026-0001 showed €184.00 less €26.00, so €158.00 still owed. The total owed was €1,362.00.
- `python -m lume statement Nope` exits 1 and prints only the error line.

**Things for review**
- "Unpaid" means no `paid_on` date at all. An invoice paid after `--today` is left off, even though it was still open on that date.
- The ticket didn't say what the layout should look like, so I used a plain block per invoice rather than a table.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
