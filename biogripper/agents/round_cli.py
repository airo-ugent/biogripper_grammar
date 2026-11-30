"""Design-round commands (plan Task 21), merged into the top-level app: `biogripper round`,
`biogripper swarm propose|funnel`, `biogripper round-select`, `biogripper round-eval`."""
from __future__ import annotations

import json
import os
import pathlib
from typing import Annotated

import typer

app = typer.Typer()
swarm_app = typer.Typer(no_args_is_help=True, help="Designer workers and the funnel of a design round.")
app.add_typer(swarm_app, name="swarm")

RoundDir = Annotated[pathlib.Path, typer.Argument(exists=True, file_okay=False, help="experiments/rounds/round-<nn>")]
Library = Annotated[str | None, typer.Option("--library", help="frozen library YAML, e.g. grammar/library-v1.yaml")]


def _lib(path: str | None):
    from biogripper.grammar.cli import read_library

    return read_library(path)[0]


@app.command("round")
def round_cmd(n: Annotated[int, typer.Option("--n", help="round number")],
              root: Annotated[pathlib.Path, typer.Option("--root")] = pathlib.Path("experiments/rounds"),
              archive: Annotated[pathlib.Path, typer.Option("--archive", help="the agent arm's archive")] = pathlib.Path("experiments/archive/team"),
              brief: Annotated[pathlib.Path, typer.Option("--brief", exists=True)] = pathlib.Path("experiments/brief.md"),
              k: int = 10, workers: int = 8, per_worker: int = 5):
    """Create round-<nn>/ and print the design-lead's directive prompt (directive-prompt.md)."""
    from .rounds import new_round

    rd = new_round(n, root, archive_root=archive, brief=brief, k=k, workers=workers, per_worker=per_worker)
    typer.echo((rd / "directive-prompt.md").read_text())
    typer.echo(f"round folder {rd}; save the lead's answer as {rd}/directive.md", err=True)


@swarm_app.command("propose")
def swarm_propose(round_dir: RoundDir,
                  workers: Annotated[int, typer.Option("--workers")] = 8,
                  per_worker: Annotated[int, typer.Option("--per-worker")] = 5,
                  library: Library = None,
                  mode: Annotated[str, typer.Option("--mode", help="write (shell tools in a qwen-task worktree, "
                                                    "default) or plan (read-only)")] = "write",
                  time_budget: Annotated[str, typer.Option("--time", help="qwen-task wall budget per worker")] = "20m",
                  fake: Annotated[bool, typer.Option("--fake", help="blind-sampler stand-in for Qwen (tests)")] = False,
                  fake_seed: Annotated[int, typer.Option("--fake-seed")] = 0,
                  fake_invalid_every: Annotated[int, typer.Option("--fake-invalid-every")] = 0):
    """One qwen-task designer worker per slot on directive.md; proposals.json, escalations.json, state.json."""
    from biogripper.grammar.bricks import load_registry

    from .qwen_task import run_many
    from .swarm import fake_runner, propose

    if mode not in ("write", "plan"):
        raise typer.BadParameter("--mode is write or plan")
    reg = load_registry()
    runner = fake_runner(reg, per_worker, fake_seed, invalid_every=fake_invalid_every) if fake else run_many
    props = propose(round_dir, workers, per_worker, reg=reg, library=_lib(library), runner=runner, mode=mode,
                    time_budget=time_budget)
    st = json.loads((round_dir / "state.json").read_text())
    esc = json.loads((round_dir / "escalations.json").read_text())
    typer.echo(json.dumps({"proposals": len(props), "valid": sum(p.valid for p in props), **st["propose"],
                           "next_round_proposer": st["next_round_proposer"], "escalations": esc}, indent=2))


@swarm_app.command("funnel")
def swarm_funnel(round_dir: RoundDir, library: Library = None,
                 novelty_min: Annotated[float, typer.Option("--novelty-min")] = 0.15,
                 quick_dfm: Annotated[bool, typer.Option("--quick-dfm/--no-quick-dfm",
                                                         help="compile and mesh-check each candidate")] = True):
    """Validate, dedupe, novelty filter, quick DfM; funnel.csv, candidates.json, funnel-stats.json."""
    from biogripper.grammar.bricks import load_registry

    from .rounds import run_funnel
    from .swarm import quick_dfm_factory

    reg = load_registry()
    qd = quick_dfm_factory(reg, pathlib.Path("build") / "funnel" / round_dir.name) if quick_dfm else None
    _, stats = run_funnel(round_dir, reg, library=_lib(library), novelty_min=novelty_min, quick_dfm=qd)
    typer.echo(json.dumps(stats, indent=2))


@app.command("round-select")
def round_select(round_dir: RoundDir, k: Annotated[int | None, typer.Option("--k")] = None,
                 check: Annotated[bool, typer.Option("--check", help="validate selection.json against the "
                                                     "candidates instead of writing the prompt")] = False):
    """Write and print the lead's selection prompt (select-prompt.md), or --check selection.json."""
    from .rounds import read_selection, select_prompt

    if check:
        entries, errors, warnings = read_selection(round_dir, k)
        typer.echo(json.dumps({"selected": len(entries), "errors": errors, "warnings": warnings}, indent=2))
        raise typer.Exit(1 if errors else 0)
    p = select_prompt(round_dir, k)
    typer.echo(p.read_text())
    typer.echo(f"save the lead's answer as {round_dir}/selection.json", err=True)


@app.command("round-eval")
def round_eval(round_dir: RoundDir, k: Annotated[int | None, typer.Option("--k")] = None, library: Library = None,
               dry_run: Annotated[bool, typer.Option("--dry-run", help="skip compile, slice and the protocol; "
                                                     "toy score (tests only)")] = False,
               tasks: Annotated[str, typer.Option("--tasks")] = "all",
               poses: Annotated[int, typer.Option("--poses")] = 5,
               jobs: Annotated[int, typer.Option("--jobs")] = min(24, os.cpu_count() or 1),
               no_cad: Annotated[bool, typer.Option("--no-cad")] = False,
               no_slice: Annotated[bool, typer.Option("--no-slice")] = False,
               probe_cap_mm: Annotated[float | None, typer.Option("--probe-cap-mm")] = None,
               probe_mode: Annotated[str | None, typer.Option("--probe-mode", help="step | held_ramp")] = None,
               calib_place: Annotated[str | None, typer.Option("--calib-place", help="default | deep_gap")] = None,
               pad_fold: Annotated[str | None, typer.Option("--pad-fold", help="four | eight | spike")] = None,
               pad_model: Annotated[str | None, typer.Option("--pad-model", help="block | sheet")] = None,
               pad_elem: Annotated[float | None, typer.Option("--pad-elem")] = None):
    """Evaluate the selection: compile, slice, DfM, readiness, the protocol on the UR5e scene,
    archive insertion; results.csv, summary.json, agent-results.csv, funnel.csv, qd.csv."""
    from biogripper.grammar.bricks import load_registry

    from .rounds import run_round

    reg = load_registry()
    evaluate = None
    if not dry_run:
        from biogripper.grammar.cli import _evaluator

        # the same protocol options as `biogripper sim` and the other arms (protocol_settings in sim.json)
        evaluate = _evaluator(False, reg, round_dir, tasks, poses, jobs, no_cad, no_slice, probe_cap_mm,
                              probe_mode=probe_mode, calib_place=calib_place, pad_fold=pad_fold,
                              pad_model=pad_model, pad_elem=pad_elem,
                              root=pathlib.Path("build") / "rounds" / round_dir.name)
    summary = run_round(round_dir, reg, evaluate, k=k, library=_lib(library), dry_run=dry_run)
    typer.echo(json.dumps(summary, indent=2))
