# Learning Log · Exercise 09: Review loops

**Issue 9 of 30 · Coding with agents** · [Read the issue](https://barrosbuilds.com/log) · [All exercises](https://github.com/andrebarros6/learning-log)

**Kind:** inside Claude (checking what an agent built; Claude Code itself only in the optional last step) · **Needs:** Python 3.10+, git, a spreadsheet (Excel, Numbers or Google Sheets). Claude Code only for the optional last step · **Cost:** nothing; the optional step is about $0.50 on Sonnet on an API key, or covered by a Pro plan

An agent's pull request with passing tests and a confident description. Decide whether it goes to the customers, by checking what it does against the books.

---

## The theory

Code an agent writes reads well. It's tidy, it's named sensibly, it comes with tests that pass and a description that says what it does. None of that is evidence that it does what was asked. Fluency is not accuracy, and plausible code is exactly the code you stop checking.

So review it the way you'd review a stranger's first pull request, in this order:

- **Does it do what was asked?** Not what the description says it does: what the ticket asked for, point by point. And find out by running it on real cases, not by reading it and nodding.
- **Does it handle the cases you care about?** The boundaries, the awkward records, the dates that aren't today. The tests passing tells you the tests passed. Look at what they actually check.
- **What did it change that nobody asked for?** Read the whole change, including the files that have nothing to do with the feature.

When you find something, send back the problem, not a verdict. "Mercado 23's statement is addressed to Mercado 23, and the ticket says Mercado 23 Lda; `statement "Mercado 23"` shows it" gets fixed in one round. "This is wrong, redo it" gets you a different version with different problems.

And know when to stop correcting. If the approach is wrong, not the details, four rounds of patches won't save it. The rounds you've already spent are not a reason to spend a fifth: start again with what you now know.

## What you'll do

1. **Read the ticket and the pull request.** What was asked, and what the agent says it did.
2. **Check it against the books.** Run the new statement for a few cafés and dates, and work out from the spreadsheet what each café really owed. No code reading needed.
3. **Read the change** for anything it touched that it wasn't asked to. Optional, and you don't need to know Python.
4. **Write what you'd send back**, or say you'd merge it.
5. **Optional: ask Claude Code to review it**, once plainly and once with the checklist, and compare with yours.

## When this is not the right tool

**Don't accept output you don't understand because the tests pass.** Tests passing means the tests passed. If you can't check a change, by reading it or by running it against something you trust, you can't review it, and an agent's confidence doesn't stand in for yours. Hand it to someone who can, or keep the change small enough that you can.

---

## Setup

```bash
git clone https://github.com/andrebarros6/learning-log-09-review-loops
cd learning-log-09-review-loops
git switch statement                 # the pull request
cd lume-books
python -m pip install pytest
python -m pytest                     # 50 passed
python -m lume statement "Café Ponte" --today 2026-12-11
```

On some systems `python` is `python3` (or `py` on Windows).

Then open `lume-books/data/invoices.csv` in your spreadsheet and turn on a filter for the `cafe` column.

What's in the repo:

| Path | What it is |
|---|---|
| [`TASK.md`](TASK.md) | The business, the pull request, and how to check a statement against the books. **Read it first** |
| [`STATEMENT.md`](STATEMENT.md) | Rui's ticket. The agent had every word of it |
| `PR.md` | The agent's description of what it did. On the `statement` branch |
| [`LOG.md`](LOG.md) | Your log: the dates you checked, what you'd send back |
| [`prompts/`](prompts/) | The two review prompts for step 5 |
| [`lume-books/`](lume-books/) | The codebase: a coffee roaster's books, as in issues 6 to 8 |

## Run it

### 1. Read the ticket and the pull request

[STATEMENT.md](STATEMENT.md) is what Rui asked for. `PR.md`, on the `statement` branch, is what the agent says it built. Read both. Note anything the description says it checked.

### 2. Check it against the books

[TASK.md](TASK.md) has the method and one worked example. Pick a café and a date, run the statement, and work out from the spreadsheet what the café really owed that day. Fill in table 1 of LOG.md. Do at least three dates for at least two cafés, and don't only use recent ones: the books go back to July.

This is the review. Everything else is a bonus.

### 3. Read the change

```bash
git diff main -- lume-books
```

You don't need to follow the Python. Look at *where* it changed things: which files, which parts of them. Is anything changed that has nothing to do with statements? Table 2 of LOG.md.

### 4. Write what you'd send back

One item per problem: what goes wrong, and the command that shows it. Or "merge", if you'd send it to the cafés as it is. LOG.md, section 3.

### 5. Optional: ask Claude Code

From `lume-books/`, on the `statement` branch, start `claude` and paste [`prompts/review-plain.md`](prompts/review-plain.md). In a fresh session, paste [`prompts/review-checklist.md`](prompts/review-checklist.md). Both tell it not to change anything. Compare what each found with your table 1.

## Checking your work

```bash
git switch solution
```

`SOLUTION.md` has what's wrong with this pull request, how I picked it (nine agents built the same ticket; this is the worst of them, unedited), what six agent reviewers found, and my own check, including the row I got wrong.

## Bring your own repo

`lume-books` is scaffolding. **The exercise is the last agent-written change you merged.**

1. Find the ticket, or write down what you'd asked for. Go through it point by point.
2. Run it on cases you pick, not the ones its tests pick: an old date, an empty record, the customer who's always the exception.
3. Read the whole diff for what it changed that you didn't ask for.

If you'd send any of it back now, you merged it too soon. That's worth knowing about your own review.

---

## Questions, corrections, things that broke

[Discussions on the hub repo](https://github.com/andrebarros6/learning-log/discussions) are one place for all exercises.

Found a step that's gone stale because a tool changed? Open an issue here. Corrections are genuinely welcome; things breaking in public is the format.

## Licence

MIT. See [LICENSE](LICENSE). The exercise is yours to keep.
