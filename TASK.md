# The task

Torrefação Lume is a two-person coffee roaster in Porto. Inês runs the shop and the cafés it supplies; Rui roasts. Rui also wrote [`lume-books/`](lume-books/), the small Python program that keeps their books: who owes what, the payment reminders, and the overdue report Inês reads every Friday. It's the codebase from issues 6 to 8, a week on: the credit notes from issue 8 are merged, with two real ones in the books.

The business is invented. Every name, café and number is fictional.

## The pull request

Backlog item 4 is a statement per café: one page listing everything a café still owes, so João at Café Ponte stops asking which invoices are open. Rui wrote it up properly this time, in ten points: [STATEMENT.md](STATEMENT.md). He handed the whole ticket to an agent, word for word, and it came back with the branch `statement`:

- a new command, `python -m lume statement "Café Ponte" --today 2026-12-11`;
- nine new tests, all passing, and the old ones still passing;
- a description of what it did and how it checked, in `PR.md`.

Nobody has touched it since. Before it goes to the cafés, you're reviewing it as Rui.

## Checking a statement against the books

The statement says what a café owed on a given day. The books can tell you what it really owed. If they disagree, the statement is wrong.

The books are `lume-books/data/invoices.csv`. One row per invoice:

| Column | What it means |
|---|---|
| `invoice` | Its number |
| `date` | The day it was issued |
| `cafe` | Who it's for |
| `total_eur` | What it was for, in euros, ex VAT |
| `paid_on` | The day it was paid. Empty means not paid yet |

An invoice is due 14 days after its date, and overdue from the day after that.

**What a café owed on a day** is every invoice of theirs that, on that day:

- had been issued: `date` is on or before the day; and
- hadn't been paid: `paid_on` is empty, **or later than the day**.

Credit notes for damaged coffee are in `data/credit_notes.csv`. Two cafés have one, and each comes off their next invoice, so the statement shows it as "Less credit note" under that invoice. Café Ponte's takes €26 off LUM-2026-0224; Grão Fino's covers LUM-2026-0244 completely and takes the €26 left over off LUM-2026-0255. Allow for them when you add up those two cafés, or pick other cafés.

### A worked example

Miradouro, on 11 December 2026. Filter `cafe` to Miradouro and look at every row dated on or before 11 December. All but one have a `paid_on` on or before 11 December, so they'd been paid by then. The one left is LUM-2026-0174, dated 21 October, €118.00, with `paid_on` empty. Due 4 November, so overdue on 11 December.

**The books say:** one invoice, LUM-2026-0174, overdue, €118.00.

```bash
python -m lume statement "Miradouro" --today 2026-12-11
```

**The statement says:** LUM-2026-0174, marked overdue, total owed €118.00. They agree.

That's one check. Now do it for other cafés and other days. The interesting days are rarely the obvious ones.

## When you're done

Merge or send back is your call. If you'd send it back, each item in LOG.md should say what goes wrong and give the command that shows it, so the fix takes one round. Then switch to the `solution` branch.
