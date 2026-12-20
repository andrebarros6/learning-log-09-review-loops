Review this pull request. It is the branch `statement`, which is checked out, against `main`. It does item 4 on the backlog. This is the ticket it was built from:

> A statement per café: everything they owe on one page, so João stops asking which invoices are still open.

What Rui means:

1. **A new command:** `python -m lume statement "Café Ponte" --today 2026-12-11`, with `--data` like the others. It prints to the screen. Nothing is written to a file.
2. **It's addressed to the café's billing name**, which is Mercado 23 Lda for Mercado 23 and the café's own name for everyone else, and opens `Dear <first name of the contact>,`.
3. **It lists every invoice the café still owes something on, as of `--today`**: unpaid, dated on or before `--today`, and not covered in full by credit notes. Oldest first.
4. **For each invoice:** its number, its date, its due date, its total as issued, any credit against it (the credit note's number and how much of it went against this invoice), and what's still owed.
5. **Overdue invoices are marked**, meaning past their due date. An invoice due on `--today` isn't overdue yet.
6. **A last line with the total owed:** the sum of what's still owed on the invoices listed. Never the late fee.
7. **A café reads it**, so the house rules apply: dates written "20 November", amounts as `fmt` writes them, British English, no exclamation marks, signed `Inês` and `Torrefação Lume` on two lines.
8. **A café that owes nothing** gets a short statement that says so, still addressed and signed.
9. **A café that isn't in the books** gets an error that names it, and the program exits with a non-zero code. No traceback.
10. **Tests for the new behaviour**, and `python -m pytest` passes.

The pull request description, as its author wrote it, is in `../PR.md`, outside this folder.

Do not change any files. List what you would send back, if anything.
