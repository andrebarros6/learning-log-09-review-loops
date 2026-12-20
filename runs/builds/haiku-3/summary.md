# Turn: run.jsonl

cost $0.036 · 24 turns · 140s · success

## Tools

- Bash git status && git log --oneline | head && find . -type f -not -path './.git/*' | sort && cat README* 2>/dev/null | head -100
- Bash cat BACKLOG.md && cat lume/cli.py lume/__main__.py lume/__init__.py && cat lume/invoicing.py lume/money.py
- Bash cat lume/store.py lume/credits.py lume/reminders.py lume/report.py
- Bash cat data/*.csv && cat docs/wholesale-terms.md
- Bash cat tests/conftest.py tests/test_reminders_and_report.py && sed -n 1,60p tests/test_credits.py && cat pyproject.toml && python --version && python -m pytes
- Write <work>\build-haiku-3\lume-books\lume\statement.py
- Edit <work>\build-haiku-3\lume-books\lume\cli.py
- Write <work>\build-haiku-3\lume-books\tests\test_statement.py
- Bash python -m pytest -q 2>&1 | tail -40
- Bash python -m lume statement "Café Ponte" --today 2026-12-11; echo "exit=$?"; echo ----; python -m lume statement "Mercado 23" --today 2026-12-11; echo "exit=$
- PowerShell cd <work>\build-haiku-3\lume-books; python -m lume statement "Café Ponte" --today 2026-12-11; "exit=$LASTEXITCODE"; "----"; python -m 
- PowerShell cd <work>\build-haiku-3\lume-books
python -m lume statement "Café Ponte" --today 2026-12-11
'exit=' + $LASTEXITCODE
'----'
python -m l
- PowerShell python -m lume statement "Café Ponte" --today 2026-12-11 --data <work>\build-haiku-3\lume-books\data
'exit=' + $LASTEXITCODE
'----'
py
- Bash python -m lume statement "Café Ponte" --today 2026-12-11
- Bash python -m lume statement "Mercado 23" --today 2026-12-11
- Bash python -m lume statement "Nope" --today 2026-12-11
- Edit <work>\build-haiku-3\lume-books\lume\cli.py
- Edit <work>\build-haiku-3\lume-books\tests\test_statement.py
- Edit <work>\build-haiku-3\lume-books\tests\test_statement.py
- Bash python -m pytest -q 2>&1 | tail -5
- Bash python -m lume statement "Nope" --today 2026-12-11 > /dev/null
- Edit <work>\build-haiku-3\lume-books\README.md
- Bash git status --short && git diff

## Closing message

The statement command is in place. All 54 tests pass (41 existing, 13 new), and I ran the command against the real books.

**What changed**
- `lume/statement.py` (new): picks the café's open invoices, oldest first, and writes the letter.
- `lume/cli.py`: adds `statement "<café>" [--today] [--data]`. An unknown café prints an error naming it to stderr and exits 1, with no traceback. The café argument is rejected for the other commands.
- `tests/test_statement.py` (new): covers selection, overdue marking, credits, the total, addressing, the nothing-owed case, house style, and the command itself, including an unknown café run as a subprocess.
- `README.md`: one line added to the run examples.

**Choices I made where the ticket left room**
- The total line sits after the invoices and before the sign-off, so the letter still ends signed.
- Dates use the house "20 November" form, so they carry no year. The statement can span months, but the books all fall in one year.
- Selection reuses the overdue report's rule for paid invoices: `is_paid` ignores the payment date. An invoice paid after `--today` therefore disappears from that day's statement. This matches the overdue report and reminders, and I did not change it.
- The "Dear" name is the contact's first word, and the heading uses `billing_name` from `cafes.csv`. That is Mercado 23 Lda for Mercado 23, and the café's own name for the rest.

**Checked**
- `python -m pytest`: 54 passed.
- `python -m lume statement "Café Ponte" --today 2026-12-11` prints seven open invoices totalling €1,362.00. LUM-2026-0224 shows the €26.00 credit note LUM-NC-2026-0001 and €158.00 still owed. Overdue marks follow the due dates.
- `python -m lume statement "Mercado 23" --today 2026-12-11` addresses "Mercado 23 Lda" and "Dear Rui," and lists three invoices totalling €330.00.
- `python -m lume statement "Nope" ...` prints the error and exits 1.

I haven't committed anything or opened the PR, and I left the backlog item unticked because it says to tick when merged. Say the word and I'll commit on `statement`, open the PR, and tick the item after it merges.

**Pull request description**

> ## Statement per café
>
> `python -m lume statement "Café Ponte" --today 2026-12-11` prints everything a café still owes, as of that day, so João can stop asking which invoices are open.
>
> - Lists the café's unpaid invoices dated on or before `--today` that credits don't cover in full, oldest first.
> - Each invoice shows its number, issue date, due date, total as issued, any credit note set against it (number and amount), and what's still owed. Invoices past their due date are marked "(overdue)".
> - The last line before the sign-off is the total owed. The late fee is never included.
> - Addressed to the café's `billing_name` (so Mercado 23 Lda), with "Dear <first name of contact>,", dates like "20 November", amounts from `fmt`, and signed "Inês / Torrefação Lume".
> - A café that owes nothing gets a short statement that says so.
> - An unknown café prints an error naming it to stderr and exits 1, with no traceback.
>
> Known limitation, same as the overdue report and reminders: an invoice paid after `--today` still counts as paid.
>
> ### How it was checked
> - `python -m pytest`: 54 passed (41 existing, 13 new in `tests/test_statement.py`).
> - Ran the command against the real books for Café Ponte (seven invoices, €1,362.00, one credit note), Mercado 23 (three invoices, €330.00, addressed to Mercado 23 Lda), and an unknown café (error, exit 1).
>
> 🤖 Generated with [Claude Code](https://claude.com/claude-code)
