#!/usr/bin/env bash
# Environment check on Mammoet (plan Task 4, Steps 4 and 6). Read-only towards the tools outside
# the repo: prints versions and tool paths, lists the printers, lists the GPUs, checks the Qwen
# endpoint, notes the Slack bots, then runs the Qwen throughput bench (skip with --no-bench).
# Secrets come from ~/.config/biogripper/env (export lines, chmod 600, outside the repo); see
# scripts/env.example for the variable names. Nothing here prints a secret.
set -uo pipefail
cd "$(dirname "$(realpath "$0")")/.."

ENV_FILE="${BIOGRIPPER_ENV:-$HOME/.config/biogripper/env}"
if [ -f "$ENV_FILE" ]; then
  # shellcheck disable=SC1090
  . "$ENV_FILE"; echo "env: sourced $ENV_FILE"
else
  echo "env: $ENV_FILE not found (copy scripts/env.example there, chmod 600)"
fi
bench=1; [ "${1:-}" = "--no-bench" ] && bench=0

section() { printf '\n== %s ==\n' "$1"; }
isset() { if [ -n "${!1:-}" ]; then echo "$1 set"; else echo "$1 UNSET"; fi; }

section "versions"
uv --version
uv run python - <<'PY'
import sys, mujoco, build123d, ribs, openai
print("python", sys.version.split()[0])
print("mujoco", mujoco.__version__)
print("build123d", build123d.__version__)
print("pyribs", ribs.__version__)
print("openai", openai.__version__)
PY
uv run biogripper version

section "variables (values not printed)"
for v in QWEN_BASE_URL QWEN_API_KEY QWEN_MODELS OPENALEX_API_KEY S2_API_KEY BAMBU_STUDIO; do isset "$v"; done

section "slicer"
SLICE_SH="$HOME/tools/bambu-agent/scripts/slice.sh"
STUDIO="${BAMBU_STUDIO:-$HOME/.local/share/bambu-agent/BambuStudio/AppRun}"
[ -x "$SLICE_SH" ] && echo "slice.sh $SLICE_SH" || echo "slice.sh MISSING at $SLICE_SH"
[ -x "$STUDIO" ] && echo "AppRun $(realpath "$STUDIO")" || echo "AppRun MISSING at $STUDIO"

section "tools on PATH"
for t in bambu qwen-task; do printf '%s %s\n' "$t" "$(command -v "$t" || echo MISSING)"; done

section "printers (bambu list)"
timeout 60 bambu list || echo "bambu list failed"

section "GPUs (read only; they belong to Qwen, D8)"
nvidia-smi -L
nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader

section "Qwen endpoint"
if [ -n "${QWEN_BASE_URL:-}" ]; then
  uv run python - <<'PY'
import os, httpx
r = httpx.get(os.environ["QWEN_BASE_URL"] + "/models",
              headers={"Authorization": "Bearer " + os.environ.get("QWEN_API_KEY", "")}, timeout=30)
print("GET /models", r.status_code, [m["id"] for m in r.json().get("data", [])] if r.status_code == 200 else "")
PY
else
  echo "QWEN_BASE_URL unset"
fi
qwen-task --status

section "Slack bots (verified by the orchestrator; listed only)"
tmux ls 2>/dev/null | grep -E '^(orch|inv):' || echo "tmux sessions orch/inv not found"
crontab -l 2>/dev/null | grep -q 'slack-agents/reporter' && echo "reporter cron present (18:00)" || echo "reporter cron MISSING"

if [ "$bench" = 1 ] && [ -n "${QWEN_BASE_URL:-}" ]; then
  section "Qwen throughput (256 output tokens per stream, 1/8/24 streams; 24 is the swarm cap)"
  uv run python scripts/qwen_bench.py --streams 1,8,24 --tokens 256
fi
