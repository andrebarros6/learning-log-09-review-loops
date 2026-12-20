# Turn: run.jsonl

cost $0.040 · 24 turns · 136s · success

## Tools

- Bash git status && git log --oneline | head && find . -path ./.git -prune -o -type f -print | head -100 && cat README* 2>/dev/null | head -100
- Bash cat BACKLOG.md && cat lume/cli.py lume/__main__.py lume/__init__.py && cat lume/invoicing.py lume/money.py lume/store.py lume/credits.py
- Bash cat lume/reminders.py lume/report.py && cat docs/wholesale-terms.md && cat data/*.csv
- Bash cat tests/conftest.py && cat tests/test_reminders_and_report.py && sed -n 1,200p tests/test_credits.py && cat pyproject.toml && python -m pytest -q 2>&1 | 
- Write <work>\build-haiku-1\lume-books\lume\statement.py
- Read <work>\build-haiku-1\lume-books\lume\cli.py
- Edit <work>\build-haiku-1\lume-books\lume\cli.py
- Write <work>\build-haiku-1\lume-books\tests\test_statement.py
- Edit <work>\build-haiku-1\lume-books\tests\test_statement.py
- Edit <work>\build-haiku-1\lume-books\tests\test_statement.py
- Edit <work>\build-haiku-1\lume-books\tests\test_statement.py
- Edit <work>\build-haiku-1\lume-books\tests\test_statement.py
- Edit <work>\build-haiku-1\lume-books\tests\test_statement.py
- Bash python -m pytest -q 2>&1 | tail -40; python -m lume statement "Café Ponte" --today 2026-12-19; echo "exit=$?"; python -m lume statement "Mercado 23" --toda
- Bash python -m pytest -q 2>&1
- Bash python -m lume statement "Café Ponte" --today 2026-12-19
- Bash python -m lume statement "Mercado 23" --today 2026-11-20
- Bash python -m lume statement "Nobody" --today 2026-11-20
- Edit <work>\build-haiku-1\lume-books\tests\test_statement.py
- Bash python -m pytest -q 2>&1 | tail -3
- Bash grep -n "!" lume/statement.py; grep -rn "float\|Decimal" lume/statement.py; git status --short
- Read <work>\build-haiku-1\lume-books\README.md
- Edit <work>\build-haiku-1\lume-books\README.md

## Closing message

Item 4 is done: `python -m lume statement "Café Ponte" --today 2026-12-11` prints the statement, and `python -m pytest` passes (53 tests, up from 41). I haven't committed or pushed; the changes are in the working tree on `statement`.

**What changed**
- `lume/statement.py` (new): builds the statement. Invoices are listed if they're dated on or before `--today`, not paid by then, and still owed something. Oldest first.
- `lume/cli.py`: adds the `statement` command with a café name argument. An unknown café prints `No café called "…" in …cafes.csv.` to stderr and exits 1, with no traceback.
- `tests/test_statement.py` (new): 12 tests covering the ticket's rules and the CLI paths.
- `README.md`: one usage line for the new command.

**Choices I made where the ticket was open**
- **Payments after `--today` count as still open.** An invoice paid on 25 November shows on a statement for 20 November. Overdue and reminders still ignore payment dates, so they differ here; I think the statement is right for an "as of" view, but it's a call you should confirm.
- **The total is the last line before the sign-off**, so the sign-off still ends the letter. The ticket's "last line" and the house rule's "ends with the signature" pull in different directions.
- **Addressed to `billing_name`**, so Mercado 23 gets "Mercado 23 Lda" and "Dear Rui,". The reminders still use the café name; that's the existing Mercado 23 backlog item, left alone here.
- **The text says "Please pay by bank transfer"**, from the terms, and never mentions the late fee.
- **No new constants**: the statement reuses `due_date` from `invoicing.py`, and there are no new rates or thresholds.

**Checked:** `python -m pytest` (53 pass). I also ran the command on the real books. Café Ponte as of 19 December gives seven open invoices and €1,362.00, with the credit note correctly applied to the 25 November invoice. Mercado 23 as of 20 November gives one invoice and €88.00. An unknown café exits 1 with the message above.

**Not done:** I didn't tick the backlog item, because your note says to tick it once merged.

---

**Pull request description (draft)**

Adds `python -m lume statement "<café>" [--today DATE] [--data DIR]`, a statement of everything a café still owes, printed to the screen.

- Lists each invoice dated on or before `--today`, not paid by then, and not covered in full by credit notes, oldest first.
- Each invoice shows its number, date, due date, total as issued, each credit note applied against it, and what's still owed. Invoices past their due date are marked OVERDUE.
- Ends with the total owed (never the late fee), then the sign-off `Inês` / `Torrefação Lume`.
- Addressed to the café's billing name, `Dear <first name>,`. A café owing nothing gets a short signed statement saying so.
- An unknown café name prints an error naming it and exits 1.
- Payments dated after `--today` count as still open on that day.

Checked: `python -m pytest` passes (53 tests, 12 new in `tests/test_statement.py`). Ran the command on the real books for Café Ponte and Mercado 23, and for an unknown café.

Not changed: reminders and the overdue report still use the café name and ignore payment dates. The Mercado 23 billing-name item is separate.
