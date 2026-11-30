"""CLI for Task 15, merged into the top-level app: `biogripper dfm`, `biogripper qwen <job>`,
`biogripper qwen bench`."""
from __future__ import annotations

import json
import pathlib
from types import SimpleNamespace
from typing import Annotated

import typer

from .jobs import JOBS

app = typer.Typer()
qwen_app = typer.Typer(no_args_is_help=True, help="Qwen one-shot jobs and the throughput bench.")
app.add_typer(qwen_app, name="qwen")


def _ns(obj):
    if isinstance(obj, dict):
        return SimpleNamespace(**{k: _ns(v) if k == "parts" else v for k, v in obj.items()})
    if isinstance(obj, list):
        return [SimpleNamespace(**o) if isinstance(o, dict) else o for o in obj]
    return obj


def _registry():
    try:  # Task 6; absent until it lands in main
        from biogripper.grammar.bricks import load_registry
    except ImportError:
        return {}
    return load_registry()


@app.command()
def dfm(compile_json: Annotated[pathlib.Path, typer.Argument(exists=True, help="compile.json from biogripper compile")],
        slice_json: Annotated[pathlib.Path | None, typer.Option("--slice", exists=True, help="slice.json")] = None,
        no_qwen: Annotated[bool, typer.Option("--no-qwen", help="no Qwen summary")] = False,
        quick: Annotated[bool, typer.Option("--quick", help="fewer thickness samples, no Qwen summary")] = False,
        out: Annotated[pathlib.Path | None, typer.Option("--out", help="default: dfm.json next to compile.json")] = None):
    """DfM check of a compiled design: watertight, wall thickness, overhang, slicer figures."""
    from biogripper.critics.dfm import dfm_raw, dfm_report

    data = json.loads(compile_json.read_text())
    base = compile_json.parent
    for p in data.get("parts", []):
        stl = pathlib.Path(p.get("stl", ""))
        if not stl.is_absolute() and not stl.exists() and (base / stl).exists():
            p["stl"] = str(base / stl)
    sl = (json.loads(slice_json.read_text()) if slice_json
          else {"status": "unavailable", "reason": "no slice.json given"})
    raw = dfm_raw(_ns(data), SimpleNamespace(**{"reason": "", **sl}), _registry(), samples=100 if quick else 400)
    qwen = None
    if not (no_qwen or quick):
        from .qwen import QwenClient
        qwen = QwenClient()
    rep = dfm_report(raw, qwen)
    dest = out or base / "dfm.json"
    dest.write_text(json.dumps(rep, indent=2) + "\n")
    typer.echo(json.dumps(rep, indent=2))
    typer.echo(f"dfm {rep['status']}: {dest}", err=True)


def _job_command(name: str):
    def cmd(inp: Annotated[pathlib.Path, typer.Option("--in", exists=True, help="input file")],
            out: Annotated[pathlib.Path, typer.Option("--out", help="output JSON file")]):
        from .jobs import run_job
        from .qwen import QwenClient, QwenError

        res = run_job(name, inp, out, QwenClient())
        if isinstance(res, QwenError):
            typer.echo(f"QwenError {res.kind}: {res.raw[:300]}", err=True)
            raise typer.Exit(1)
        typer.echo(str(out))
    cmd.__doc__ = f"Run the `{name}` job (prompt and schema in biogripper/agents)."
    return cmd


for _name in JOBS:
    qwen_app.command(name=_name)(_job_command(_name))


@qwen_app.command()
def bench(streams: Annotated[str, typer.Option(help="comma-separated stream counts")] = "1,8,24",
          tokens: Annotated[int, typer.Option(help="output tokens per stream")] = 256,
          phase: str = "G0", role: str = "qwen-bench",
          max_streams: Annotated[int | None, typer.Option(help="cap on streams (default QWEN_MAX_STREAMS or 24)")] = None):
    """Throughput bench: single-stream and aggregate tok/s per stream count; one usage row."""
    from .bench import run_bench

    run_bench([int(s) for s in streams.split(",") if s.strip()], tokens, phase, role, max_streams, echo=typer.echo)
