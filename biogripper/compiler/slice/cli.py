"""`biogripper slice <compile.json> [--materials FILE] [--no-plates] [--out FILE]`."""

from __future__ import annotations

import dataclasses
import json
import pathlib
from typing import Annotated

import typer

DEFAULT_MATERIALS = pathlib.Path("hardware/print-profiles/materials.yaml")

app = typer.Typer(help="Slice a compiled design with slice.sh: per-part metrics and one plate "
                       "per material for printing.",
                  context_settings={"allow_interspersed_args": True})


@app.callback(invoke_without_command=True)
def slice_cmd(
    compile_json: Annotated[pathlib.Path, typer.Argument(
        exists=True, dir_okay=False, help="compile.json from biogripper compile")],
    materials: Annotated[pathlib.Path, typer.Option(
        exists=True, dir_okay=False, help="material mapping")] = DEFAULT_MATERIALS,
    no_plates: Annotated[bool, typer.Option("--no-plates", help="per-part metrics only")] = False,
    out: Annotated[pathlib.Path | None, typer.Option(
        help="default: slice.json next to compile.json")] = None,
) -> None:
    from biogripper.compiler.cad.base import CompileResult, PartRecord

    from .slice_sh import slice_parts

    keys = {f.name for f in dataclasses.fields(PartRecord)}
    data = json.loads(compile_json.read_text())
    res = CompileResult(design_id=data["design_id"],
                        parts=[PartRecord(**{k: v for k, v in p.items() if k in keys})
                               for p in data.get("parts", [])])
    sr = slice_parts(res, materials=str(materials), plates=not no_plates, base=compile_json.parent)
    dest = out or compile_json.parent / "slice.json"
    dest.write_text(json.dumps(sr.to_dict(), indent=2) + "\n")
    for p in sr.per_plate:
        typer.echo(f"plate {p['plate']}: {p['parts']} parts, {p['time_s'] / 60:.0f} min, "
                   f"{p['grams']} g -> {p['file']}")
    typer.echo(f"slice {sr.status}: {len(sr.per_part)} parts, {sr.time_s / 60:.0f} min, "
               f"{sr.grams} g, support {sr.support_g} g"
               f"{' (estimated)' if sr.support_estimated else ''} -> {dest}")
    if sr.reason:
        typer.echo(sr.reason, err=True)
    if sr.status == "failed":
        raise typer.Exit(1)
