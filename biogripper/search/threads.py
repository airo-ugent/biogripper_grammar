"""Thread bounds for the per-brick MAP-Elites workers (docs/decisions/2026-10-23-brick-qd-thread-bound.md).

Unbounded, one worker process on this 64-core machine held 179 threads: 64 from OpenBLAS (numpy),
64 from the OpenMP runtime bundled with OCP (loaded with build123d) and up to 64 from OpenCascade's
own `OSD_ThreadPool`, which `BRepMesh_IncrementalMesh` (parallel flag on in build123d's
`export_stl`, the quick-DfM tessellation) fills on first use. With `--procs 11` the load average
reached 130 to 228.

Two parts, because the start method is `spawn`:
- `bounded_thread_env()` sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` in
  the parent while the pool lives. Spawned children inherit the environment at start and read it
  when they import numpy and OCP, which happens before any initializer runs (unpickling the
  initializer imports `biogripper.search.brick_qd`). The parent's previous values come back on exit.
- `bound_occt_pool()` sizes OpenCascade's default thread pool to one thread, called in the pool
  initializer; the environment variables do not reach that pool.
The bound changes no result: a parallel BRepMesh and a serial one give the same archive (checked
on pad_plain, decision file above).
"""

from __future__ import annotations

import contextlib
import os
from collections.abc import Iterator

THREAD_ENV: tuple[str, ...] = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")


@contextlib.contextmanager
def bounded_thread_env(n: int = 1) -> Iterator[None]:
    """Set the BLAS/OpenMP thread variables to `n` for processes started inside the block."""
    old = {k: os.environ.get(k) for k in THREAD_ENV}
    for k in THREAD_ENV:
        os.environ[k] = str(int(n))
    try:
        yield
    finally:
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def bound_occt_pool(n: int = 1) -> int:
    """Size OpenCascade's default `OSD_ThreadPool` to `n` threads; returns the pool size after.
    Creates the pool at `n` if it does not exist yet, re-initialises it otherwise."""
    from OCP.OSD import OSD_ThreadPool

    pool = OSD_ThreadPool.DefaultPool_s(int(n))
    if pool.NbThreads() != int(n):
        pool.Init(int(n))
    return int(pool.NbThreads())


def thread_report(mesh: bool = True) -> dict:
    """The calling process's thread variables, OpenCascade pool size and live thread count
    (Linux `/proc/self/task`), after one parallel-flag tessellation when `mesh` (the quick-DfM
    path); used by the tests and for checking a worker by hand."""
    if mesh:
        import tempfile

        from build123d import Box, Sphere, export_stl

        with tempfile.TemporaryDirectory() as td:
            export_stl(Box(20, 20, 5) - Sphere(4), os.path.join(td, "probe.stl"), tolerance=0.05,
                       angular_tolerance=0.3)
    from OCP.OSD import OSD_ThreadPool

    task = "/proc/self/task"
    return {"env": {k: os.environ.get(k) for k in THREAD_ENV},
            "occt_pool": int(OSD_ThreadPool.DefaultPool_s().NbThreads()),
            "threads": len(os.listdir(task)) if os.path.isdir(task) else None}
