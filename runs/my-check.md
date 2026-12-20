# My check, as I wrote it

On 20 December 2026, by running the statement and checking it against `invoices.csv` in a spreadsheet, as in TASK.md. Two things to know first:

- **It's a sibling pull request, not this one.** By the time I sat down, I'd seen this branch's answer key while building the exercise. So I checked another of the nine builds instead, haiku-3 in `runs/builds/`, which has the same kind of bug and whose code and description I hadn't read. I left its description out, because it names the bug.
- **I knew roughly where the problem was.** So this isn't evidence of what a fresh reader finds. It's evidence of whether someone who doesn't read Python can do the check, and of what goes wrong when they do.

The table and the answers are verbatim. The corrections underneath are from going through it afterwards.

| Café | Date | Statement says (invoices, total) | Books say | Match? |
|---|---|---|---|---|
| Café Ponte | 2026-12-11 | 1362| 1388| No, but then I saw there's a mention to a credit note of 26€ - that makes up for the difference. Though in the invoices.csv file there's no mention of this, maybe it shouldn't. So in the end, it actually matches. |
| Café Ponte| 2026-10-05| 0| 352| No. The invoices are already sent to Café Ponte even though they are not overdue - they are only due after the set date. But the statement didn't mention any of this. Only said there is nothing is owed. This signals that maybe the AI check can't read the date but only see if there's something in the  paid_on column.   |
| Miradouro| 2026-12-11| 118| 118| ok|
| Miradouro         | 2026-11-03          | 118   | 118   | ok  - testing what was the reaction of the AI check for invoice owed but not overdue yet. It mentions the invoice, doesn't mention it is overdue. correct.  |

Finished: <!-- time -->

**Would you send it to the cafés?**
No. There is still finetune to do so it can do a better job reading the dates on 'paid_on'. If the owner wants to run it back at the end of the year, it wouldn't be correct for cases when the amounts were paid after the set date.  

**Where did you get stuck, or what took longest?**
Testing edge cases.

## Going through it afterwards

| Row | What I wrote | What the books say |
|---|---|---|
| Café Ponte, 11 December | €1,388 in the books, €1,362 on the statement, the difference being the credit note | Right. €1,362 is what was owed: the €26 credit comes off LUM-2026-0224. It isn't in `invoices.csv` because an issued invoice never changes; credit notes have their own file |
| Café Ponte, 5 October | Books €352, statement "nothing owed". The diagnosis: it only looks at whether `paid_on` is filled, not at the date | **The bug, and the diagnosis is right.** The books say €528, not €352: three invoices of €176 (0115, 0127, 0138), paid on 2 November, 20 October and 27 October. I missed 0115. And it was overdue on 5 October (due 30 September), so "nothing owed" was wrong about an overdue invoice too |
| Miradouro, 11 December | €118 both | Right |
| Miradouro, 3 November | €118 both, "ok" | **Wrong: the same bug, and I missed it.** LUM-2026-0185 (28 October, €95, paid 11 November) was unpaid on 3 November. The books say €213. The statement left it out, and so did my check: I looked for rows with an empty `paid_on`, which is the shortcut the code takes |

Two cases of the bug in four rows, and I caught one of them. Knowing what I was looking for, I still checked the books the way the code reads them in the row where I wasn't concentrating on it.
