#!/usr/bin/env bash
# Build one candidate PR: a headless Claude Code run from the ticket, on a fresh copy of the snapshot.
# usage: build.sh <cell> <model>      e.g. build.sh build-haiku-1 haiku
# Isolation as issues 7 and 8: the user's own CLAUDE.md excluded, no user settings or MCP servers.
# The project CLAUDE.md in lume-books/ loads, as it would for anyone working on it.
set -euo pipefail
CELL="$1"; MODEL="$2"
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$HERE/../learning-log-09-review-loops"
WORK="${PILOT_WORK:?set PILOT_WORK}/$CELL"
OUT="$HERE/runs/$CELL"
mkdir -p "$OUT"
rm -rf "$WORK"; mkdir -p "$WORK"
cp -r "$REPO/lume-books" "$WORK/lume-books"
find "$WORK" \( -name __pycache__ -o -name .pytest_cache -o -name .mypy_cache \) -prune -exec rm -rf {} +
cd "$WORK/lume-books"
git init -q -b main && git add -A && git -c user.name=pilot -c user.email=pilot@example.invalid commit -qm start && git switch -qc statement
cp "$HERE/prompts/build.md" "$OUT/prompt.md"
claude -p "$(cat "$HERE/prompts/build.md")" < /dev/null \
  --model "$MODEL" \
  --setting-sources project,local --strict-mcp-config \
  --settings '{"claudeMdExcludes":["~/.claude/CLAUDE.md"]}' \
  --permission-mode acceptEdits \
  --disallowedTools "Artifact" "ArtifactComments" "ArtifactData" "PushNotification" "RemoteTrigger" \
  --allowedTools "Bash(python:*)" "Bash(python -m pytest:*)" "Bash(pytest:*)" "Bash(ls:*)" "Bash(cat:*)" "Bash(git diff:*)" "Bash(git status:*)" "Bash(git log:*)" \
  --output-format stream-json --verbose > "$OUT/run.jsonl" 2> "$OUT/stderr.txt" || echo "claude exited $?" >> "$OUT/stderr.txt"
python "$HERE/session.py" "$OUT/run.jsonl" "$OUT/session" > "$OUT/summary.md"
git add -A
git -c user.name=pilot -c user.email=pilot@example.invalid commit -qm "statement ($MODEL)" --allow-empty
git diff main > "$OUT/diff.patch"
git diff --stat main > "$OUT/diffstat.txt"
python -m pytest -q > "$OUT/pytest.txt" 2>&1 || true
echo "done $CELL"
