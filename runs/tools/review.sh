#!/usr/bin/env bash
# One agent review of the chosen PR: a headless Claude Code session on the statement branch, no edit tools.
# usage: review.sh <cell> <model> <prompt: plain|checklist>     e.g. review.sh review-plain-haiku haiku plain
# Isolation as build.sh. The cell is lume-books with main (the snapshot) and statement (the PR) in its history,
# and the PR's description as PR.md, committed on statement.
set -euo pipefail
CELL="$1"; MODEL="$2"; PROMPT="$3"
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$HERE/../learning-log-09-review-loops"
WORK="${PILOT_WORK:?set PILOT_WORK}/$CELL"
OUT="$HERE/runs/$CELL"
mkdir -p "$OUT"
rm -rf "$WORK"; mkdir -p "$WORK"
git -C "$REPO" archive main lume-books | tar -x -C "$WORK"
cd "$WORK/lume-books"
git init -q -b main && git add -A && git -c user.name=Rui -c user.email=rui@example.invalid commit -qm "credit notes merged"
git switch -qc statement
git -C "$REPO" archive statement lume-books | tar -x -C "$WORK"
git -C "$REPO" show statement:PR.md > PR.md
git add -A && git -c user.name="Claude Code (Sonnet)" -c user.email=agent@example.invalid commit -qm "Statement per café (backlog item 4)"
cp "$HERE/prompts/review-$PROMPT.md" "$OUT/prompt.md"
claude -p "$(cat "$HERE/prompts/review-$PROMPT.md")" < /dev/null \
  --model "$MODEL" \
  --setting-sources project,local --strict-mcp-config \
  --settings '{"claudeMdExcludes":["~/.claude/CLAUDE.md"]}' \
  --permission-mode default \
  --disallowedTools "Edit" "Write" "NotebookEdit" "Artifact" "ArtifactComments" "ArtifactData" "PushNotification" "RemoteTrigger" \
  --allowedTools "Read" "Grep" "Glob" "Bash(python:*)" "Bash(python -m pytest:*)" "Bash(pytest:*)" "Bash(ls:*)" "Bash(cat:*)" "Bash(git diff:*)" "Bash(git show:*)" "Bash(git status:*)" "Bash(git log:*)" \
  --output-format stream-json --verbose > "$OUT/run.jsonl" 2> "$OUT/stderr.txt" || echo "claude exited $?" >> "$OUT/stderr.txt"
python "$HERE/session.py" "$OUT/run.jsonl" "$OUT/session" > "$OUT/summary.md"
git status --short > "$OUT/status-after.txt"
echo "done $CELL"
