"""Score probe.txt files against the expected statement for each case. Leads, not verdicts: read the diff too.

usage: python score_probe.py runs/build-*/probe.txt
"""

import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]

# case header -> (listed invoices, overdue invoices, total, must contain)
EXPECT = {
    "Café Ponte --today 2026-12-11": ({"0150", "0161", "0194", "0213", "0224", "0236", "0247"},
                                      {"0150", "0161", "0194", "0213", "0224"}, "€1,362.00", ["LUM-NC-2026-0001", "€158.00"]),
    "Grão Fino --today 2026-12-11": ({"0201", "0211", "0222", "0233", "0255"},
                                     {"0201", "0211", "0222", "0233"}, "€544.00", ["LUM-NC-2026-0002", "€55.00"]),
    "Mercado 23 --today 2026-12-11": ({"0234", "0245", "0256"}, {"0234"}, "€330.00", ["Mercado 23 Lda", "Dear Rui,"]),
    "Café Ponte --today 2026-12-02": ({"0150", "0161", "0194", "0213", "0224", "0236"},
                                      {"0150", "0161", "0194"}, "€1,152.00", []),
    "Café Ponte --today 2026-11-24": ({"0150", "0161", "0194", "0213"}, {"0150", "0161", "0194"}, "€784.00", []),
    "Ponte Nova --today 2026-12-07": ({"0225", "0237"}, set(), "€220.00", []),
}
SIGNED = re.compile(r"Inês\nTorrefação Lume\s*$")


def cases(text: str) -> dict[str, tuple[int, str]]:
    out = {}
    for block in text.split("=== ")[1:]:
        head, _, body = block.partition("\n")
        name, _, code = head.partition("   (exit ")
        out[name.strip()] = (int(code.rstrip(")")), body)
    return out


for path in sys.argv[1:]:
    problems = []
    for name, (code, body) in cases(Path(path).read_text(encoding="utf-8")).items():
        stdout = body.split("--- stderr:")[0]
        stdout = "\n".join(line for line in stdout.splitlines() if not line.startswith("--- expect"))
        if name in EXPECT:
            listed_want, overdue_want, total, must = EXPECT[name]
            listed, overdue = set(), set()
            for line in stdout.splitlines():
                for num in re.findall(r"LUM-2026-(\d{4})", line):
                    listed.add(num)
                    if re.search(r"overdue", line, re.I):
                        overdue.add(num)
            # block layouts put OVERDUE on the invoice's header line; tables on the row. Both caught above.
            if listed != listed_want:
                problems.append(f"{name}: listed {sorted(listed ^ listed_want)} wrong")
            if overdue != overdue_want:
                problems.append(f"{name}: overdue marks differ on {sorted(overdue ^ overdue_want)}")
            if total not in stdout.split("Total owed")[-1] if "Total owed" in stdout else total not in stdout:
                problems.append(f"{name}: total isn't {total}")
            for m in must:
                if m not in stdout:
                    problems.append(f"{name}: missing {m!r}")
            if "!" in stdout or not SIGNED.search(stdout.rstrip() + "\n"):
                problems.append(f"{name}: unsigned or has '!'")
        elif name.startswith("Casa Bonjardim"):
            if code != 0 or "LUM-2026" in stdout or not SIGNED.search(stdout.rstrip() + "\n"):
                problems.append(f"{name}: owes-nothing statement wrong")
        elif name.startswith("Café Nenhum"):
            if code == 0 or "Café Nenhum" not in body or "Traceback" in body:
                problems.append(f"{name}: unknown café handling wrong (exit {code})")
    print(f"## {Path(path).parent.name}: {len(problems)} problem(s)")
    for p in problems:
        print(f"   - {p}")
