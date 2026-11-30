#!/usr/bin/env bash
# Throwaway venv for the Genesis half of the Task 5 spike. Kept out of the project's uv.lock:
# genesis-world pulls its own torch (2.14.1+cu130) and mujoco (3.16.0), which must not touch the
# pinned MuJoCo 3.15 of the project venv. Versions used on 2026-10-14: genesis-world 1.4.4,
# torch 2.14.1+cu130, quadrants 1.3.3, Python 3.12.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
VENV="$ROOT/build/venv-genesis"
if [[ ! -x "$VENV/bin/python" ]]; then
  uv venv --python 3.12 "$VENV"
fi
uv pip install --python "$VENV/bin/python" "torch==2.14.1" "genesis-world==1.4.4"
"$VENV/bin/python" -c "import genesis, torch, mujoco; print('genesis', genesis.__version__, 'torch', torch.__version__, 'mujoco', mujoco.__version__)"
