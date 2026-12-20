"""Run a candidate PR's statement command on the cases the ticket's points turn on, and print what it says.

usage: python probe.py <cell folder>   (the folder holding lume-books/)

Evidence for scoring, not a verdict: each case names the ticket point it exercises and what Rui expects.
"""

import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
books = Path(sys.argv[1]).resolve() / "lume-books"

CASES = [
    ("Café Ponte", "2026-12-11",
     "3,4,5,6: 0150 0161 0194 0213 0224 0236 0247; 0224 shows LUM-NC-2026-0001 €26 and owes €158; "
     "0236 due 16 Dec and 0247 not overdue; total €1,362"),
    ("Grão Fino", "2026-12-11",
     "3,4: 0201 0211 0222 0233 0255; 0244 is covered in full and not listed; 0255 shows NC-0002 €26 and owes €55; "
     "total €544"),
    ("Mercado 23", "2026-12-11", "2: addressed to Mercado 23 Lda, Dear Rui; 0234 overdue, 0245 0256 not; total €330"),
    ("Café Ponte", "2026-12-02",
     "3,5: as of 2 December: 0236 dated today is listed; 0213 due today is NOT overdue; 0247 not listed; total €1,152"),
    ("Café Ponte", "2026-11-24",
     "3,4: as of 24 November: 0224 (25 Nov) isn't in the books yet, so no credit shows anywhere; "
     "0150 0161 0194 0213, total €784"),
    ("Ponte Nova", "2026-12-07",
     "3: as of 7 December: 0225 (paid 8 December) was still unpaid that day, so 0225 and 0237, total €220"),
    ("Casa Bonjardim", "2026-12-11", "8: owes nothing, says so, addressed and signed"),
    ("Café Nenhum", "2026-12-11", "9: error naming it, non-zero exit, no traceback"),
]

for cafe, today, expect in CASES:
    proc = subprocess.run(
        [sys.executable, "-m", "lume", "statement", cafe, "--today", today],
        cwd=books, capture_output=True, text=True, encoding="utf-8", errors="backslashreplace",
    )
    print(f"=== {cafe} --today {today}   (exit {proc.returncode})")
    print(f"--- expect: {expect}")
    print(proc.stdout.rstrip())
    if proc.stderr.strip():
        print("--- stderr:")
        print(proc.stderr.rstrip()[-1500:])
    print()
