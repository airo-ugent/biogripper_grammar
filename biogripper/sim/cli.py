"""`biogripper sim <design.json> --tasks all|surface|instrument|media|h3` (plan Task 20).

Runs `sim.runner.evaluate_design` on one design: compile, slice, DfM, the protocol on the UR5e
scene, metrics, composite score, b1 to b3, readiness; prints the row and writes `sim.json` next
to the compile output (`build/<design_id>/`, or `assets/restricted/out/<design_id>/`).
"""

from __future__ import annotations

import json
import os
import pathlib

import typer

app = typer.Typer(help="Simulate a design on the task set (UR5e on its platform).",
                  context_settings={"allow_interspersed_args": True})


@app.callback(invoke_without_command=True)
def sim_cmd(
    design: pathlib.Path = typer.Argument(..., exists=True, dir_okay=False, help="design JSON"),
    tasks: str = typer.Option("all", "--tasks", help="all|surface|instrument|media|h3 or a list like S1,I1"),
    poses: int = typer.Option(5, help="approach poses per pair (1 to 5)"),
    jobs: int = typer.Option(min(24, os.cpu_count() or 1), help="processes for the trials"),
    root: pathlib.Path | None = typer.Option(None, help="compile parent folder (default build/)"),
    no_cad: bool = typer.Option(False, "--no-cad", help="skip compile, slice and DfM"),
    no_slice: bool = typer.Option(False, "--no-slice", help="skip the slicer (cost term 0.5)"),
    arm: str = typer.Option("ur5e", help="ur5e (D6) or none (mocap mount, debugging only)"),
    record_every: int = typer.Option(0, "--record-every", help="store the state every N steps per trial "
                                     "(rec_<pair>_t<pose>.npz next to sim.json; 0: off)"),
    pad_fold: str = typer.Option(None, "--pad-fold", help="wipe pad size for the surface pairs: four | eight | "
                                 "spike (default tasks.PAD_FOLD)"),
    pad_model: str = typer.Option(None, "--pad-model", help="wipe pad model for the surface pairs: block | sheet "
                                  "(default tasks.PAD_MODEL)"),
    pad_elem: float = typer.Option(None, "--pad-elem", help="sheet vertex spacing, m (default "
                                   "tasks.PAD_SHEET_ELEM_M)"),
    probe_cap: float = typer.Option(None, "--probe-cap-mm", help="b3 probe displacement cap, mm (default "
                                    "protocol.PROBE_CAP_MM = 100 since 2026-10-23, prereg item 4; 50 is the T20 value)"),
    probe_mode: str = typer.Option(None, "--probe-mode", help="b3 probe procedure: step | held_ramp (default "
                                   "protocol.PROBE_MODE = held_ramp since 2026-10-23; docs/decisions/2026-10-23-b3-probe.md)"),
    calib_place: str = typer.Option(None, "--calib-place", help="test-cylinder placement for g* and the probe: "
                                    "default | deep_gap (default protocol.CALIB_PLACE = deep_gap since 2026-10-23)"),
) -> None:
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim.backend import MujocoBackend
    from biogripper.sim.runner import evaluate_design
    from biogripper.sim.tasks import apply_pad_options, load_tasks

    d = Design.model_validate_json(design.read_text())
    try:
        ts = apply_pad_options(load_tasks(tasks), pad_fold, pad_model, pad_elem)
    except ValueError as e:
        raise typer.BadParameter(str(e)) from e
    row = evaluate_design(d, load_registry(), CalibParams.load(), ts, MujocoBackend(arm=arm),
                          poses=poses, jobs=jobs, root=root, cad=not no_cad, slicer=not (no_slice or no_cad),
                          record_every=record_every, probe_cap_mm=probe_cap, probe_mode=probe_mode,
                          calib_place=calib_place)
    typer.echo(json.dumps(row, indent=2, default=float))
