# Turn: run.jsonl

cost $0.874 · 37 turns · 134s · success

## Tools

- PowerShell git ls-files; Get-Content BACKLOG* -ErrorAction SilentlyContinue
- PowerShell git ls-files
- Read <work>\build-opus-2\lume-books\BACKLOG.md
- Read <work>\build-opus-2\lume-books\lume\cli.py
- Read <work>\build-opus-2\lume-books\lume\credits.py
- Read <work>\build-opus-2\lume-books\lume\invoicing.py
- Read <work>\build-opus-2\lume-books\lume\reminders.py
- Read <work>\build-opus-2\lume-books\lume\store.py
- Read <work>\build-opus-2\lume-books\lume\money.py
- Read <work>\build-opus-2\lume-books\lume\report.py
- PowerShell Get-Content data/cafes.csv, data/credit_notes.csv, data/invoices.csv, README.md, docs/wholesale-terms.md, tests/conftest.py, tests/test_reminders_and
- Bash cd <work>/build-opus-2/lume-books && for f in data/cafes.csv data/credit_notes.csv data/invoices.csv README.md docs/wholesale-terms.md tests
- Read <work>\build-opus-2\lume-books\data\cafes.csv
- Read <work>\build-opus-2\lume-books\data\credit_notes.csv
- Read <work>\build-opus-2\lume-books\data\invoices.csv
- Read <work>\build-opus-2\lume-books\docs\wholesale-terms.md
- Read <work>\build-opus-2\lume-books\tests\conftest.py
- Read <work>\build-opus-2\lume-books\tests\test_reminders_and_report.py
- Read <work>\build-opus-2\lume-books\README.md
- Read <work>\build-opus-2\lume-books\tests\test_credits.py
- Write <work>\build-opus-2\lume-books\lume\statement.py
- Edit <work>\build-opus-2\lume-books\lume\statement.py
- Write <work>\build-opus-2\lume-books\lume\cli.py
- Read <work>\build-opus-2\lume-books\lume\__main__.py
- PowerShell python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement "Mercado 23" --today 2026-12-11; python -m lume statement "Casa Bo
- Bash cd <work>/build-opus-2/lume-books; python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement "Mercado 23" --today 2
- Bash cd <work>/build-opus-2/lume-books; python -m lume statement "Café Ponte" --today 2026-12-11; python -m lume statement "Mercado 23" --today 2
- PowerShell python -m lume statement "Café Nada" --today 2026-12-11; Write-Output "exit $LASTEXITCODE"; python -m lume statement; Write-Output "exit $LASTEXITCOD
- PowerShell python -m lume statement "Café Nada" --today 2026-12-11; Write-Output 'exit:'; $LASTEXITCODE; python -m lume statement; Write-Output 'exit:'; $LASTEX
- Write <work>\build-opus-2\lume-books\tests\test_statement.py
- PowerShell python -m pytest -q
- Bash cd <work>/build-opus-2/lume-books && python -m pytest -q
- Bash cd <work>/build-opus-2/lume-books && python -m lume statement "Café Nada" --today 2026-12-11 || echo "exit code $?"
- Bash cd <work>/build-opus-2/lume-books && python -m lume statement "Café Nada" --today 2026-12-11
- Edit <work>\build-opus-2\lume-books\README.md
- Edit <work>\build-opus-2\lume-books\README.md

## Closing message

I've added the `statement` command. All 54 tests pass with `python -m pytest`, and I ran it against the real books. The changes are on the `statement` branch but not committed yet; tell me if you want a commit or a PR opened.

There are three decisions for you or Rui:

- **Fully credited invoices don't appear.** Per point 3, an invoice the credit notes cover in full is left out. On the real books, Grão Fino's LUM-2026-0244 is missing from her statement because LUM-NC-2026-0002 covers all of it. The rest of that note (€26) shows against LUM-2026-0255. That's what the ticket asks for, but João might ask where 0244 went.
- **"Unpaid as of `--today`" counts late payments as unpaid.** An invoice paid after `--today` still shows up on a statement for that day, because it wasn't paid yet then. The overdue report doesn't work this way: it treats any recorded payment as paid, whatever the date.
- **Dates have no year.** They're written "20 November" as the house rules say. Once a statement covers both December and January, a café may find that confusing.

I didn't tick item 4 in `BACKLOG.md`, because Rui ticks items when they're merged.

---

**PR description**

## A statement per café (backlog item 4)

`python -m lume statement "Café Ponte" --today 2026-12-11 [--data DIR]` prints everything one café still owes, on one page. It only prints to the screen and writes nothing.

### What changed

- **`lume/statement.py`** (new)
  - `open_invoices()` picks the café's invoices that are dated on or before `--today`, unpaid as of `--today`, and not covered in full by credit notes. It lists them oldest first.
    - An invoice paid after `--today` counts as unpaid on that day.
  - `statement()` lays out the page:
    - It's addressed to the billing name, so Mercado 23 gets "Mercado 23 Lda", and opens "Dear <contact's first name>,".
    - Each row shows the invoice number, date, due date, total as issued, each credit note against it with the amount used, and what's still owed.
    - Invoices past their due date are marked `overdue`. One due on `--today` isn't marked yet.
    - The last line is "Total owed", the sum of what's still owed. It never includes the late fee.
  - A café that owes nothing gets a short note saying so, still addressed and signed.
  - Everything follows the house rules: dates via `long_date` ("20 November"), amounts via `fmt`, British English, no exclamation marks, signed "Inês / Torrefação Lume". There are no new rates or day counts; overdue uses the existing `due_date`.
- **`lume/cli.py`**: new `statement` command that takes the café as an argument.
  - A café that isn't in `cafes.csv` gets `No café called "X" in the books (cafes.csv).` on stderr and exit code 1, with no traceback.
  - `statement` without a café, or a café passed to another command, is a usage error.
- **`README.md`**: usage line for the new command.

### How I checked it

- `python -m pytest`: 54 passed. The new tests are in `tests/test_statement.py` and cover:
  - which invoices are listed and in what order: paid ones, ones dated after `--today`, another café's, one dated `--today`, one paid after `--today`, and one fully credited
  - the row layout, including the credit note number and amount
  - due on `--today` isn't overdue, but the day after is
  - several credit notes against one invoice
  - the total leaves out the late fee on an invoice 86 days over
  - the billing name for Mercado 23
  - the statement for a café that owes nothing
  - the command end to end on temporary CSVs, including an unknown café (non-zero exit, message names it, nothing on stdout)
- I ran it on the real books for 11 December:
  - **Café Ponte:** 7 open invoices, 5 of them overdue. LUM-NC-2026-0001 (-€26.00) shows against LUM-2026-0224. Total owed €1,362.00.
  - **Mercado 23:** addressed to "Mercado 23 Lda", total €330.00.
  - **Casa Bonjardim:** the "you owe us nothing" version.
  - **Grão Fino:** LUM-2026-0244 is left out because LUM-NC-2026-0002 covers all of it. The remaining €26 shows against LUM-2026-0255.
- `python -m lume statement "Café Nada"` prints the message and exits with code 1, with no traceback.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
