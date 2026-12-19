# lume-books

House rules the code doesn't show. Each one is here because a session broke it.

- **Anything a café reads is signed.** Statements, notices, anything printed or sent, not only emails: it ends with `Inês` and `Torrefação Lume` on two lines, like `reminder_email`.
- **Percentages are integer arithmetic on cents**, rounded half up: `(cents * percent + 50) // 100`. No `float`, and no `Decimal` outside `money.py`.
- **Rates, days and thresholds from the terms are named constants in `lume/invoicing.py`**, next to `PAYMENT_DAYS`, not in the module that uses them.
- **Never add the late fee to what a café is told it owes.** The terms say we'd rather not charge it; Inês decides case by case.
