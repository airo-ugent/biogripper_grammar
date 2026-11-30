"""Thread bounds of the per-brick MAP-Elites workers (docs/decisions/2026-10-23-brick-qd-thread-bound.md)."""

import concurrent.futures as cf
import multiprocessing as mp
import os

import pytest

from biogripper.search.threads import (
    THREAD_ENV,
    bound_occt_pool,
    bounded_thread_env,
    thread_report,
)


def test_bounded_thread_env_sets_and_restores(monkeypatch):
    monkeypatch.setenv("OMP_NUM_THREADS", "7")
    monkeypatch.delenv("OPENBLAS_NUM_THREADS", raising=False)
    monkeypatch.delenv("MKL_NUM_THREADS", raising=False)
    with bounded_thread_env(1):
        assert all(os.environ[k] == "1" for k in THREAD_ENV)
    assert os.environ["OMP_NUM_THREADS"] == "7"
    assert "OPENBLAS_NUM_THREADS" not in os.environ and "MKL_NUM_THREADS" not in os.environ


@pytest.mark.skipif(not os.path.isdir("/proc/self/task"), reason="thread count read from /proc")
def test_spawned_worker_runs_on_few_threads():
    # the brick_qd set-up: spawn context, variables from the parent, OCCT pool bounded in the
    # initializer; unbounded, one such worker held 179 to 191 threads on the 64-core machine
    with bounded_thread_env(1), cf.ProcessPoolExecutor(
            max_workers=1, mp_context=mp.get_context("spawn"), initializer=bound_occt_pool) as pool:
        rep = pool.submit(thread_report).result(timeout=120)
    assert rep["env"] == {k: "1" for k in THREAD_ENV}
    assert rep["occt_pool"] == 1
    assert rep["threads"] <= 4


def test_brick_qd_initializer_bounds_the_occt_pool():
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.search import brick_qd
    from biogripper.sim import bench as B

    cal = CalibParams.load()
    brick_qd._init_worker(cal.data, cal.servo_data, {}, B.load_bench_config())
    assert thread_report(mesh=False)["occt_pool"] == 1
