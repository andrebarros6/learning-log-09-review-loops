"""Summarise one headless turn: session id, cost, tools used, plan text, closing message."""

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
transcript, session_file = Path(sys.argv[1]), Path(sys.argv[2])
plans, tools, result = [], [], None
for raw in transcript.read_text(encoding="utf-8").splitlines():
    try:
        ev = json.loads(raw)
    except json.JSONDecodeError:
        continue
    if ev.get("type") == "assistant":
        for block in ev["message"].get("content", []):
            if block.get("type") == "tool_use":
                name = block["name"]
                inp = block.get("input", {})
                if name == "ExitPlanMode":
                    plans.append(inp.get("plan", json.dumps(inp)))
                elif name == "Write" and str(inp.get("file_path", "")).replace("\\", "/").count("/.claude/plans/"):
                    plans.append(inp.get("content", ""))
                tools.append(f"{name} {inp.get('file_path') or inp.get('command') or inp.get('pattern') or ''}".strip())
    if ev.get("type") == "result":
        result = ev
if result and result.get("session_id"):
    session_file.write_text(result["session_id"], encoding="utf-8")
print(f"# Turn: {transcript.name}\n")
if result:
    print(f"cost ${result.get('total_cost_usd', 0):.3f} · {result.get('num_turns')} turns · "
          f"{result.get('duration_ms', 0) / 1000:.0f}s · {result.get('subtype')}\n")
print("## Tools\n")
for t in tools:
    print(f"- {t[:160]}")
for i, p in enumerate(plans, 1):
    print(f"\n## Plan {i}\n\n{p}")
print("\n## Closing message\n")
print((result or {}).get("result", "(none)"))
