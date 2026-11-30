# Brick QD: one thread per worker process

Date: 2026-10-23. Owner: sim-engineer. Resolves the "CPU use" run note in
`docs/decisions/2026-10-23-bench-v6-tips.md` section 6. CPU only, no Qwen, no GPU. No result,
template or geometry code changes.

## Mechanism

An unbounded `bricks qd` worker (spawn start method) held 179 to 191 threads on the 64-core
machine: 64 from OpenBLAS when numpy loads, 64 from the OpenMP runtime bundled with OCP when
build123d loads, and up to 64 from OpenCascade's own `OSD_ThreadPool`, which
`BRepMesh_IncrementalMesh` fills on first use (build123d's `export_stl` sets the parallel flag;
the quick DfM in `sim/bench.py cad_part` calls it per piece). No code set the thread variables,
and the OCCT pool does not read them in any case.

Fix (`biogripper/search/threads.py`, used by `biogripper/search/brick_qd.py`):
- `run_brick_qd` sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` to 1 in the
  parent while the pool lives (`bounded_thread_env`) and restores the old values afterwards.
  Spawned workers inherit them before they import numpy or OCP; an initializer would be too
  late, since unpickling it imports `brick_qd` and numpy first.
- `_init_worker` calls `bound_occt_pool(1)` (`OSD_ThreadPool.DefaultPool_s(1)`, `Init(1)` if the
  pool already exists). With `--procs 1` the run bounds the OCCT pool in-process only.

## Measurements (`--procs 11`, seed 6001, 200 evaluations, scratch output folders)

| Run | Threads per worker | Mean running tasks | Peak load1 | Wall s | ms per eval, single |
|---|---|---|---|---|---|
| pad_bristle before | 191 (all 11 workers) | 133.7 | 130.8 (from 3.3) | 186.7 | 8,098 |
| pad_bristle after | 2 (all 11 workers) | 7.6 | 6.6 (from 4.7) | 101.7 | 4,396 |
| pad_plain before | 179 | n/a (8.8 s run) | n/a | 8.8 | 188.6 |
| pad_plain after | 1 to 2 | n/a (7.9 s run) | n/a | 7.9 | 185.7 |

Sampled every second with `ps -o nlwp,pcpu` on the workers and `/proc/loadavg`. Summed lifetime
%CPU of the 11 workers: 4,925 before, 620 after (workers idle between batches). pad_bristle
is the family that hit load 228 in the v6 pass; pad_plain finishes before load1 moves.

## Identical archives

With and without the bound: `evals.csv` without the `ms` column (md5 271e246b pad_plain,
9c96733b pad_bristle), `elites.yaml` and `archive.parquet` without timing keys are equal. The
first 200 rows of the committed v6 `experiments/bricks/pad_plain/evals.csv` equal the bounded
run too. The committed archives stay as they are; their `wall_s` figures were taken under the
contention.

## Tests

`tests/search/test_threads.py` (3 tests: variables set and restored; a spawned worker under the
bound reports the variables at 1, an OCCT pool of 1 and at most 4 threads after a tessellation;
`_init_worker` bounds the pool). `tests/search`: 61 passed; `tests/sim tests/mjcf tests/critics`:
397 passed, 1 skipped, 1 xfailed.
