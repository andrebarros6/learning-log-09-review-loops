# lume-books

Torrefação Lume's books: the invoices, the payment reminders and the overdue report. Two people use it. Inês runs it on Fridays; Rui wrote most of it and fixes it when it breaks.

The rules it follows are the wholesale terms in [docs/wholesale-terms.md](docs/wholesale-terms.md). If the code and the terms disagree, the terms are right.

## Run it

Python 3.10 or newer. No dependencies outside the standard library.

```bash
python -m lume overdue                      # what's overdue today
python -m lume overdue --today 2026-11-20   # ...or on a given day
python -m lume reminders --today 2026-11-19 # the reminder emails due that day
```

The books are the CSVs in `data/`: `invoices.csv` (one row per invoice), `credit_notes.csv` (damaged coffee, credited against the next invoice) and `cafes.csv` (who we supply). Rui writes them by hand; the program only reads them.

## Test it

```bash
pip install pytest
python -m pytest
```

## Things to do

[BACKLOG.md](BACKLOG.md).
