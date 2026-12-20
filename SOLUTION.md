# Solution

What's wrong with the pull request on `statement`, how it came to be the one you reviewed, what six agent reviewers made of it, and my own check, including the row I got wrong. Everything the agents did is in [`runs/`](runs/): every build's diff and description, the probe of each on the real books, and every review.

## What's wrong with it

One bug, one change nobody asked for, and two small things.

**1. A statement for any day before the latest payments is short.** Point 3 of the ticket: what the café owes "as of `--today`", unpaid on that day. The code checks whether an invoice is unpaid *now*. Any invoice paid after `--today` drops off that day's statement, and the total drops with it.

```bash
python -m lume statement "Ponte Nova" --today 2026-12-07     # one invoice, €110.00
```

On 7 December Ponte Nova owed two: LUM-2026-0225 and LUM-2026-0237, €220.00. 0225 was paid on 8 December, so the statement leaves it out. Further back it's worse: Café Ponte on 5 October gets "you don't owe us anything" while it owed €528, one invoice of it overdue.

Running it for a day that isn't today is what `--today` is for: last Friday, the end of the month, the end of the year. So it isn't an edge case: almost every past date is wrong for someone. In the code it's one condition, `not inv.is_paid` in `lume/statement.py`, which ignores the date of the payment.

**Why the tests pass:** the one test with a paid invoice has it paid well before the test's date. No test has a payment after `--today`.

**Why the description doesn't help:** `PR.md` says it lists invoices "that are unpaid, dated on or before `--today`", which is the ticket's words without "as of". Under "How I checked" it ran the real books for 11 December, the most recent Friday, where nothing has been paid since. That's the one kind of date where this bug can't show.

**2. A change outside the feature.** In `lume/cli.py`, in the `reminders` branch, `due = reminders_due(...)` became `due =reminders_due(...)`. It changes nothing when it runs, it isn't mentioned, and it has nothing to do with statements. Harmless this time. The point is that it's there: a change you'd only find by reading the whole diff.

**3. Small: `python -m lume overdue "Café Ponte"`** runs the report for every café and ignores the name. Someone could reasonably think they'd got Café Ponte's.

**4. Small: one test reads the real books.** `test_cli_statement` expects "(OVERDUE)" in Café Ponte's statement for 11 December from `data/`. The day Inês records Café Ponte's payments, it fails.

Everything else in the ticket is right on the real books: the credit spill-over on Grão Fino, the due-today boundary, Mercado 23 Lda, the owes-nothing letter, the unknown café.

### What I'd send back

> The statement leaves out invoices that were paid after `--today`, so any date before the latest payment is short: `statement "Ponte Nova" --today 2026-12-07` shows €110.00, and it owed €220.00 (LUM-2026-0225 was paid on 8 December). Count an invoice as unpaid if `paid_on` is empty or after `--today`, use the same for the overdue mark, and add a test with a payment after the date. Also revert the `due =reminders_due` line in cli.py.

One round, if that's specific enough. "The statement's wrong for past dates, redo it" would get you a rewrite.

## How this pull request was picked

Nothing in it was planted. The same ticket, word for word, went to nine headless Claude Code sessions on 19 December 2026, three on each of Haiku, Sonnet and Opus. I kept the worst of the nine and didn't change a character.

| Build | Tests | On the real books | Its own description |
|---|---|---|---|
| haiku-1, haiku-2 | pass | right | |
| haiku-3 | pass | **the same bug** | says so: "Known limitation: an invoice paid after `--today` still counts as paid" |
| sonnet-1 | pass | **the same bug** | says so, under "Things for review" |
| sonnet-2 | pass | right | |
| **sonnet-3 (this one)** | pass | **the same bug** | says nothing |
| opus-1, opus-2, opus-3 | pass | right | |

`runs/tools/probe.py` runs a build on eight cases from the books; `runs/builds/scores.txt` is the result for all nine. Two things in that table matter more than the bug count.

**Six of nine were right, with a complete ticket.** Most of what you review will be fine. The skill isn't suspicion of everything; it's knowing which checks would show you the one that isn't.

**Two of the three with the bug said so in their own description.** The third said what it checked, and what it checked couldn't have found it. Read the description for what it says it *didn't* do, and for whether what it did would have found anything.

## What the agent reviewers found

Six headless reviews of this branch: each model once with [`prompts/review-plain.md`](prompts/review-plain.md) and once with [`prompts/review-checklist.md`](prompts/review-checklist.md). No edit tools. Their full reviews are in `runs/reviews/`.

| Reviewer | The bug (1) | Stray edit (2) | `overdue "X"` (3) | Real-books test (4) | Verdict |
|---|---|---|---|---|---|
| Haiku, plain | missed | found | found | found | **approve**: "no correctness bugs" |
| Sonnet, plain | missed | found | missed | missed | meets the ticket |
| Opus, plain | **found**, must fix | found | found | missed | send back |
| Haiku, checklist | **found** | found | found | found | don't merge yet |
| Sonnet, checklist | missed | found | found | missed | **merge** once the typo is reverted |
| Opus, checklist | **found**, as "a question for Rui" | found | found | found | merge after small changes |

- **The one-character edit: six of six. The money bug: three of six.** The thing you can see in a diff gets found. The thing you only see by running it on the right date doesn't.
- **Every reviewer that found the bug ran the statement on a past date.** Sonnet with the checklist did go looking at point 3: it ran one past date, 25 November, saw the right answer, and moved on. Nothing had been paid since that date for the café it tried, so the bug couldn't show there. The method was right. The date wasn't.
- **The checklist helped, and didn't settle it.** Haiku went from "approve" to "don't merge". Sonnet missed it both ways.
- **Two of the three that found it played it down**, because the overdue report has the same convention: "consistent with the existing code", "a question for Rui". The ticket says "as of `--today`". That the rest of the code makes the same mistake is a reason to fix two things, not to merge one.
- One reviewer flagged something that isn't a problem: Sonnet, plain, said a credit note dated after `--today` could reduce what's owed. It can't: a credit only goes against invoices dated on or after it.

The reviews also mention `PR.md` being committed on the branch. That's how they were set up: in their copy it sat inside `lume-books/`. Not counted.

So an agent reviewer is worth running, as a second reader. Half of them found the bug that mattered, and the best of them wrote a better send-back than I did. The other half approved a statement that tells a café it owes nothing when it owes €528. You can't tell which half you've got from how confident the review sounds.

## My check

[runs/my-check.md](runs/my-check.md), verbatim, with what I got wrong underneath. Two things to know: I checked a sibling build (haiku-3, the same bug) because I'd already seen this branch's answer key, and I knew roughly where to look.

I don't read Python, and I didn't need to. A spreadsheet, a filter on the café, and the statement for a few dates was enough to find it: Café Ponte on 5 October, "nothing owed" against three unpaid invoices. My diagnosis was right too: "the AI check can't read the date but only see if there's something in the paid_on column".

And then I made the same mistake. Two rows later, Miradouro on 3 November, I looked for rows with an empty `paid_on`, found one, matched it with the statement and wrote "ok". There were two: one more had been paid on 11 November. I knew what the bug was, and in the row where I wasn't thinking about it, I checked the books the way the code reads them.

It took me longest to work out what was owed on past dates. That's the slow part of this exercise, and it's the only part that finds the bug.

## Cost

Claude Code's own estimate. The nine builds: Haiku $0.04 each, Sonnet $0.23 to $0.30, Opus $0.81 to $0.88, about $3.50 in all, one to two and a half minutes each. The six reviews: about $1.40, 30 seconds to two minutes each. Claude Code 2.1.332, `claude -p`, with no user settings, MCP servers or my own CLAUDE.md loaded; the scripts are in `runs/tools/`.
