"""Grammar and search subcommands, merged into the top-level `biogripper` app."""

from __future__ import annotations

import json
import os
import pathlib

import typer
import yaml

from .bricks import load_registry
from .schema import Design
from .validate import validate as _validate

app = typer.Typer()


def read_library(path: str | None) -> tuple[set[str] | None, str]:
    """The frozen brick set and its tag from `grammar/library-v1.yaml` (`{tag, bricks: [..]}`)."""
    if path is None:
        return None, "library-v1"
    doc = yaml.safe_load(pathlib.Path(path).read_text()) or {}
    return set(doc.get("bricks") or []), str(doc.get("tag", pathlib.Path(path).stem))


@app.command()
def validate(
    design: pathlib.Path,
    reach: bool = typer.Option(False, "--reach", help="validator 7: IK on the UR5e for the approach poses"),
    library: str | None = typer.Option(None, help="frozen library YAML, e.g. grammar/library-v1.yaml"),
    platform_height: float | None = typer.Option(None, help="platform top height in m (default 0.75)"),
) -> None:
    """Validate a design JSON; prints the report as JSON, exit code 1 on failure."""
    d = Design.model_validate(json.loads(design.read_text()))
    lib, tag = read_library(library)
    r = _validate(d, load_registry(), reach=reach, library=lib, platform_height_m=platform_height, library_tag=tag)
    out = {"design_id": d.design_id, **r.to_dict()}
    if reach:
        out["warnings"].append("reach uses the placeholder pose until Task 20 adds the five approach poses per pair")
    typer.echo(json.dumps(out, indent=2))
    raise typer.Exit(0 if r.ok else 1)


# ---------------------------------------------------------------- search arms (Task 10)

arm_app = typer.Typer(no_args_is_help=True, help="Search arms into experiments/archive/<arm>/.")
archive_app = typer.Typer(no_args_is_help=True, help="Composition archives.")
library_app = typer.Typer(no_args_is_help=True, help="Library freeze.")
app.add_typer(arm_app, name="arm")
app.add_typer(archive_app, name="archive")
app.add_typer(library_app, name="library")
BLIND_DIR = typer.Option(pathlib.Path("experiments/archive/blind"), "--archive")
ME_DIR = typer.Option(pathlib.Path("experiments/archive/map_elites"), "--archive")
LIBRUN_DIR = typer.Option(pathlib.Path("experiments/archive/library"), "--archive")
WORKERS_DIR = typer.Option(pathlib.Path("experiments/archive/workers"), "--archive")
PNG = typer.Option(None, "--png")
LIB_OUT = typer.Option(pathlib.Path("grammar/library-v1.yaml"), "--out")


TASKS = typer.Option("all", "--tasks", help="task pairs: all|surface|instrument|media|h3 or S1,I1,...")
POSES = typer.Option(5, "--poses", help="approach poses per pair")
JOBS = typer.Option(min(24, os.cpu_count() or 1), "--jobs", help="processes for the trials of one design")
NO_CAD = typer.Option(False, "--no-cad", help="skip compile, slice and DfM (cost term 0.5)")
NO_SLICE = typer.Option(False, "--no-slice", help="skip the slicer (cost term 0.5)")
COUNT_DFM = typer.Option(False, "--count-dfm-failures/--replace-dfm-failures",
                         help="count DfM failures against the budget (default: logged and replaced, spec 8.1; "
                              "prereg question 3)")
RETRY = typer.Option(10, "--retry-factor", help="at most this times the budget candidates are evaluated")
PROBE_CAP = typer.Option(None, "--probe-cap-mm", help="b3 probe displacement cap, mm (default "
                         "protocol.PROBE_CAP_MM = 100 since 2026-10-23, prereg item 4)")
PROBE_MODE = typer.Option(None, "--probe-mode", help="b3 probe procedure: step | held_ramp (default "
                          "protocol.PROBE_MODE = held_ramp since 2026-10-23)")
CALIB_PLACE = typer.Option(None, "--calib-place", help="test-cylinder placement for g* and the probe: "
                           "default | deep_gap (default protocol.CALIB_PLACE)")
PAD_FOLD = typer.Option(None, "--pad-fold", help="wipe pad size: four | eight | spike (default tasks.PAD_FOLD)")
PAD_MODEL = typer.Option(None, "--pad-model", help="wipe pad model: block | sheet (default tasks.PAD_MODEL)")
PAD_ELEM = typer.Option(None, "--pad-elem", help="sheet vertex spacing, m (default tasks.PAD_SHEET_ELEM_M)")


def _evaluator(toy: bool, reg, archive: pathlib.Path, tasks: str = "all", poses: int = 5, jobs: int = 1,
               no_cad: bool = False, no_slice: bool = False, probe_cap_mm: float | None = None, *,
               probe_mode: str | None = None, calib_place: str | None = None, pad_fold: str | None = None,
               pad_model: str | None = None, pad_elem: float | None = None, count_dfm_failures: bool = False,
               root: pathlib.Path | None = None):
    """The Task 20 simulation runner (default) or, with --toy, the geometric stand-in. The probe
    and pad options are those of `biogripper sim`; each sim.json records them with the budget
    rule (`protocol.protocol_settings`)."""
    if toy:
        from biogripper.search.map_elites import toy_evaluator
        return toy_evaluator(reg)
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.sim.runner import SimEvaluator
    from biogripper.sim.tasks import apply_pad_options, load_tasks

    try:
        ts = apply_pad_options(load_tasks(tasks), pad_fold, pad_model, pad_elem)
    except ValueError as e:
        raise typer.BadParameter(str(e)) from e
    return SimEvaluator(reg, CalibParams.load(), ts, poses=poses, jobs=jobs,
                        root=root, cad=not no_cad, slicer=not (no_cad or no_slice),   # compile into build/
                        probe_cap_mm=probe_cap_mm, probe_mode=probe_mode, calib_place=calib_place,
                        budget_rule="proposed" if count_dfm_failures else "simulated")


def _write_history(hist, root: pathlib.Path) -> None:
    import pandas as pd

    (root / "designs").mkdir(parents=True, exist_ok=True)
    rows = []
    for h in hist:
        d = h.design
        (root / "designs" / f"{d.design_id}.json").write_text(d.model_dump_json(indent=2) + "\n")
        rows.append({"design_id": d.design_id, "batch": h.batch, "parent": d.provenance.parent,
                     "score": h.score, "b3": h.b3, "status": h.status, "charged": h.charged})
    pd.DataFrame(rows).to_csv(root / "history.csv", index=False)


def _finish(arc, hist, out: pathlib.Path, evaluate=None, wall_s: float | None = None) -> None:
    """history.csv, heat map, results.csv and `run-summary.json` (QD metrics plus the budget
    log: rule, candidates proposed, failed validation, failed DfM, simulated)."""
    from biogripper.sim.analysis import archive_heatmap, qd_metrics, results_table

    _write_history(hist, out)
    restricted = archive_heatmap(arc, out / "heatmap.png")
    summary = {"evaluations": len(hist), **arc.summary(), **qd_metrics(arc), "archive": str(out)}
    log = getattr(hist, "log", None)
    if log is not None:
        summary["budget"] = log.to_dict()
    rows = getattr(evaluate, "rows", None)
    if rows:
        results_table(rows).to_csv(out / "results.csv", index=False)
        summary["mean_wall_s_per_candidate"] = round(sum(r["wall_s"] for r in rows) / len(rows), 2)
    if wall_s is not None:
        summary["wall_s"] = round(wall_s, 1)
    if restricted:
        summary["restricted_elites"] = restricted
    (out / "run-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    typer.echo(json.dumps(summary, indent=2))


@arm_app.command("blind")
def arm_blind(
    n: int = typer.Option(100), seed: int = typer.Option(1001),
    archive: pathlib.Path = BLIND_DIR,
    library: str | None = typer.Option(None), toy: bool = typer.Option(False, "--toy"),
    tasks: str = TASKS, poses: int = POSES, jobs: int = JOBS, no_cad: bool = NO_CAD, no_slice: bool = NO_SLICE,
    count_dfm_failures: bool = COUNT_DFM, retry_factor: int = RETRY, probe_cap_mm: float | None = PROBE_CAP,
    probe_mode: str | None = PROBE_MODE, calib_place: str | None = CALIB_PLACE, pad_fold: str | None = PAD_FOLD,
    pad_model: str | None = PAD_MODEL, pad_elem: float | None = PAD_ELEM,
) -> None:
    """Blind arm: uniform valid samples until n are simulated (DfM failures replaced unless
    --count-dfm-failures), inserted into the arm's archive."""
    import time

    from biogripper.search.archive import CompositionArchive
    from biogripper.search.map_elites import blind_arm

    reg = load_registry()
    lib, _ = read_library(library)
    evaluate = _evaluator(toy, reg, archive, tasks, poses, jobs, no_cad, no_slice, probe_cap_mm,
                          probe_mode=probe_mode, calib_place=calib_place, pad_fold=pad_fold, pad_model=pad_model,
                          pad_elem=pad_elem, count_dfm_failures=count_dfm_failures)
    arc = CompositionArchive(archive, reg=reg)
    t0 = time.perf_counter()
    hist = blind_arm(evaluate, n, seed, reg, arc, library=lib, count_dfm_failures=count_dfm_failures,
                     retry_factor=retry_factor)
    _finish(arc, hist, archive, evaluate, time.perf_counter() - t0)


@arm_app.command("map-elites")
def arm_map_elites(
    batches: int = typer.Option(10), batch_size: int = typer.Option(10), seed: int = typer.Option(2001),
    archive: pathlib.Path = ME_DIR,
    library: str | None = typer.Option(None), toy: bool = typer.Option(False, "--toy"),
    tasks: str = TASKS, poses: int = POSES, jobs: int = JOBS, no_cad: bool = NO_CAD, no_slice: bool = NO_SLICE,
    count_dfm_failures: bool = COUNT_DFM, retry_factor: int = RETRY, probe_cap_mm: float | None = PROBE_CAP,
    probe_mode: str | None = PROBE_MODE, calib_place: str | None = CALIB_PLACE, pad_fold: str | None = PAD_FOLD,
    pad_model: str | None = PAD_MODEL, pad_elem: float | None = PAD_ELEM,
) -> None:
    """MAP-Elites arm: batches x batch_size simulated candidates (evaluations with
    --count-dfm-failures)."""
    import time

    from biogripper.search.archive import CompositionArchive
    from biogripper.search.map_elites import map_elites

    reg = load_registry()
    lib, _ = read_library(library)
    evaluate = _evaluator(toy, reg, archive, tasks, poses, jobs, no_cad, no_slice, probe_cap_mm,
                          probe_mode=probe_mode, calib_place=calib_place, pad_fold=pad_fold, pad_model=pad_model,
                          pad_elem=pad_elem, count_dfm_failures=count_dfm_failures)
    arc = CompositionArchive(archive, reg=reg)
    t0 = time.perf_counter()
    hist = map_elites(evaluate, batches, batch_size, seed, reg, arc, library=lib,
                      count_dfm_failures=count_dfm_failures, retry_factor=retry_factor)
    _finish(arc, hist, archive, evaluate, time.perf_counter() - t0)


@arm_app.command("library")
def arm_library(
    evals: int = typer.Option(2000), batch_size: int = typer.Option(20), seed: int = typer.Option(7001),
    sources: str = typer.Option("team,blind,map_elites,workers", help="arm archives under --from to seed from"),
    source_root: pathlib.Path = typer.Option(pathlib.Path("experiments/archive"), "--from"),
    archive: pathlib.Path = LIBRUN_DIR,
    library: str | None = typer.Option(None), toy: bool = typer.Option(False, "--toy"),
    tasks: str = TASKS, poses: int = POSES, jobs: int = JOBS, no_cad: bool = NO_CAD, no_slice: bool = NO_SLICE,
    count_dfm_failures: bool = COUNT_DFM, retry_factor: int = RETRY, probe_cap_mm: float | None = PROBE_CAP,
    probe_mode: str | None = PROBE_MODE, calib_place: str | None = CALIB_PLACE, pad_fold: str | None = PAD_FOLD,
    pad_model: str | None = PAD_MODEL, pad_elem: float | None = PAD_ELEM,
) -> None:
    """Library run: MAP-Elites seeded with the union of the arms' elites (missing archives are
    skipped; the seeds cost nothing), `evals` budget units in batches of `batch_size`, the same
    budget rule as the arms."""
    import time

    from biogripper.search.archive import CompositionArchive
    from biogripper.search.map_elites import map_elites

    reg = load_registry()
    lib, _ = read_library(library)
    init, used = [], []
    for name in [x.strip() for x in sources.split(",") if x.strip()]:
        src = source_root / name
        if not (src / "archive.parquet").exists():
            continue
        a = CompositionArchive.load(src, reg=reg)
        used.append(name)
        init += [(d, r["score"], r["b3"]) for d, r in zip(a.elites(), a.elite_rows(), strict=True)]
    if not init:
        typer.echo(f"no elites under {source_root} for {sources}", err=True)
        raise typer.Exit(1)
    evaluate = _evaluator(toy, reg, archive, tasks, poses, jobs, no_cad, no_slice, probe_cap_mm,
                          probe_mode=probe_mode, calib_place=calib_place, pad_fold=pad_fold, pad_model=pad_model,
                          pad_elem=pad_elem, count_dfm_failures=count_dfm_failures)
    arc = CompositionArchive(archive, reg=reg)
    t0 = time.perf_counter()
    hist = map_elites(evaluate, max(1, evals // batch_size), batch_size, seed, reg, arc, library=lib,
                      count_dfm_failures=count_dfm_failures, retry_factor=retry_factor, init=init, agent="library")
    hist.log.extra["seed_sources"] = used
    _finish(arc, hist, archive, evaluate, time.perf_counter() - t0)


@arm_app.command("workers")
def arm_workers(
    rounds: int = typer.Option(10), k: int = typer.Option(10), seed: int = typer.Option(5001),
    workers: int = typer.Option(8, "--workers"), per_worker: int = typer.Option(5, "--per-worker"),
    root: pathlib.Path = typer.Option(pathlib.Path("experiments/arms/workers"), "--root"),
    archive: pathlib.Path = WORKERS_DIR,
    library: str | None = typer.Option(None), toy: bool = typer.Option(False, "--toy"),
    fake: bool = typer.Option(False, "--fake", help="blind-sampler stand-in for the Qwen workers (tests only)"),
    start: int = typer.Option(1, "--start", help="first round (resume)"),
    tasks: str = TASKS, poses: int = POSES, jobs: int = JOBS, no_cad: bool = NO_CAD, no_slice: bool = NO_SLICE,
    probe_cap_mm: float | None = PROBE_CAP,
    probe_mode: str | None = PROBE_MODE, calib_place: str | None = CALIB_PLACE, pad_fold: str | None = PAD_FOLD,
    pad_model: str | None = PAD_MODEL, pad_elem: float | None = PAD_ELEM,
) -> None:
    """Optional workers-only arm (spec 8.1, plan Task 24 step 5): the agent arm's Qwen workers,
    funnel, evaluation and budget rule (DfM failures free and replaced) without the lead; the
    round-1 brief is the directive every round and the K are the highest-novelty survivors, ties
    by the seed (`biogripper/agents/workers_arm.py`). Runs only after the agent arm's ten rounds."""
    from biogripper.agents import swarm
    from biogripper.agents.workers_arm import run_workers_arm

    reg = load_registry()
    lib, _ = read_library(library)
    evaluate = None
    if not toy:
        evaluate = _evaluator(False, reg, archive, tasks, poses, jobs, no_cad, no_slice, probe_cap_mm,
                              probe_mode=probe_mode, calib_place=calib_place, pad_fold=pad_fold,
                              pad_model=pad_model, pad_elem=pad_elem, root=pathlib.Path("build") / "arms" / "workers")
    quick = None if (toy or no_cad) else swarm.quick_dfm_factory(reg, pathlib.Path("build") / "arms" / "workers-quick")
    runner = swarm.fake_runner(reg, per_worker, seed=seed) if fake else swarm.run_many
    summaries = run_workers_arm(rounds, k, seed, workers=workers, per_worker=per_worker, evaluate=evaluate, reg=reg,
                                library=lib, runner=runner, root=root, archive_root=archive, quick_dfm=quick,
                                dry_run=toy, start=start)
    typer.echo(json.dumps([{x: s.get(x) for x in ("round", "proposed", "survivors", "selected", "simulated",
                                                  "dfm_fail_at_eval", "replacements", "qd_after")}
                           for s in summaries], indent=2, default=str))


@archive_app.command("show")
def archive_show(root: pathlib.Path, png: pathlib.Path | None = PNG) -> None:
    """Coverage, QD-score, best and a heat map PNG (default <root>/heatmap.png)."""
    from biogripper.search.archive import CompositionArchive

    arc = CompositionArchive.load(root)
    arc.heatmap(png or root / "heatmap.png")
    typer.echo(json.dumps(arc.summary(), indent=2))


@library_app.command("freeze")
def library_freeze(
    tag: str = typer.Option("library-v1"),
    out: pathlib.Path = LIB_OUT,
    allow_empty: bool = typer.Option(False, "--allow-empty"),
) -> None:
    """Write the frozen printed_ok brick set; the repository tag is set by hand after review."""
    import datetime

    reg = load_registry()
    bricks = sorted(n for n, s in reg.items() if s.status == "printed_ok")
    if not bricks and not allow_empty:
        typer.echo("no printed_ok bricks: nothing to freeze (calibration first, Task 18)", err=True)
        raise typer.Exit(1)
    doc = {"tag": tag, "frozen": datetime.date.today().isoformat(), "bricks": bricks,
           "archives": {n: f"experiments/bricks/{n}/" for n in bricks}}
    out.write_text(yaml.safe_dump(doc, sort_keys=False))
    typer.echo(f"wrote {out} with {len(bricks)} bricks; tag {tag} after review")
