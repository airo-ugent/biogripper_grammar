#!/usr/bin/env bash
# Genesis GPU runs of the Task 5 spike: one command for the booked night window.
#
#   scripts/spike/genesis_night.sh --qwen-stopped [--gpu 0]
#
# Preconditions (ops spec, D8): a human has stopped Qwen after the orchestrator's #request
# message; the clock is inside 20:00 to 07:00. The script never touches Qwen or its
# processes; it only reads nvidia-smi and refuses to start when the window, the flag or the free
# VRAM say no. Runs are sequential, each with its own timeout, so the window is bounded
# (worst case 2 h 55 min of runs by the timeouts; expected about 1 h). At the end it prints the summary;
# the orchestrator then asks for the Qwen restart in #request.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
PY="$ROOT/build/venv-genesis/bin/python"
SPIKE="$ROOT/scripts/spike"
LOG="$ROOT/build/spike/night/$(date +%Y%m%d-%H%M)"
NEED_FREE_MIB=10240
GPU=0
CONFIRMED=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --qwen-stopped) CONFIRMED=1 ;;
    --gpu) GPU="$2"; shift ;;
    *) echo "unknown argument $1"; exit 2 ;;
  esac
  shift
done

hour=$((10#$(date +%H)))
if (( hour >= 7 && hour < 20 )); then
  echo "refusing: GPU jobs run only between 20:00 and 07:00 (now $(date +%H:%M))"; exit 3
fi
if (( CONFIRMED == 0 )); then
  echo "refusing: pass --qwen-stopped only after a human confirmed in #request that Qwen is stopped"; exit 4
fi
free=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i "$GPU" | tr -d ' ')
if (( free < NEED_FREE_MIB )); then
  echo "refusing: GPU $GPU has ${free} MiB free, need ${NEED_FREE_MIB} MiB (is Qwen still running?)"; exit 5
fi
[[ -x "$PY" ]] || "$SPIKE/setup_genesis_venv.sh"
mkdir -p "$LOG"
export CUDA_VISIBLE_DEVICES="$GPU"
echo "start $(date -Is) on GPU $GPU, ${free} MiB free; logs in $LOG"
nvidia-smi -i "$GPU" > "$LOG/nvidia-smi-start.txt"

run() {  # name, timeout, command...
  local name="$1" to="$2"; shift 2
  local t0=$(date +%s)
  timeout "$to" "$@" > "$LOG/$name.log" 2>&1
  local rc=$?
  echo "$name: exit $rc, $(( $(date +%s) - t0 )) s" | tee -a "$LOG/summary.txt"
}

# scene 1: emulated tendon chain, 1 environment (accuracy and unbatched step time) and 100 (batched)
run s1_n1    15m "$PY" "$SPIKE/scene_tendon_chain.py" --engine genesis --backend gpu --n-envs 1
run s1_n100  15m "$PY" "$SPIKE/scene_tendon_chain.py" --engine genesis --backend gpu --n-envs 100
# step 2 throughput: scenes 2 and 4 as one batched call of 100 environments each
run bench    95m "$PY" "$SPIKE/bench.py" --engine genesis --backend gpu --n 100
# scene 3: PBD cloth, batched 100 (held fraction and time per episode)
run s3_n100  20m "$PY" "$SPIKE/genesis_scenes.py" cloth --backend gpu --n-envs 100
# unbatched step time of scenes 2, 3, 4 (truncated episodes)
run s2_n1    10m "$PY" "$SPIKE/genesis_scenes.py" wipe  --backend gpu --n-envs 1 --max-steps 2000 --tag _steptime
run s3_n1    10m "$PY" "$SPIKE/genesis_scenes.py" cloth --backend gpu --n-envs 1
run s4_n1    10m "$PY" "$SPIKE/genesis_scenes.py" arm   --backend gpu --n-envs 1 --max-steps 2000 --tag _steptime

nvidia-smi -i "$GPU" > "$LOG/nvidia-smi-end.txt"
echo "done $(date -Is). Results: $SPIKE/results/*_genesis_gpu_*.json, bench_genesis_gpu_n100.json"
echo "Next: the orchestrator asks in #request for the Qwen restart."
cat "$LOG/summary.txt"
