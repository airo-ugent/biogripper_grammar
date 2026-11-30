"""`biogripper compile <design.json> [--root DIR] [--finger I]`."""

from __future__ import annotations

import pathlib

import typer

app = typer.Typer(help="Compile a design JSON to STL, STEP, BOM and channel ports.",
                  context_settings={"allow_interspersed_args": True})


@app.callback(invoke_without_command=True)
def compile_cmd(
    design: pathlib.Path = typer.Argument(..., exists=True, dir_okay=False,
                                          help="design JSON"),
    root: pathlib.Path | None = typer.Option(
        None, help="output parent folder (default build/ or assets/restricted/out/)"),
    finger: int | None = typer.Option(
        None, help="compile only finger I with its root and spools (first prints, coupons)"),
    allow_missing: bool = typer.Option(
        False, help="exit 0 even if some brick templates do not exist yet"),
    allow_geometry: bool = typer.Option(
        False, help="exit 0 even if a template's check() rejects its parameters"),
) -> None:
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    from .assemble import compile_design
    from .base import out_root_for

    d = Design.model_validate_json(design.read_text())
    reg = load_registry()
    res = compile_design(d, reg, root=root, finger=finger)
    folder = out_root_for(d, reg, root)
    typer.echo(f"{res.design_id}: {len(res.parts)} parts, {res.inserts} inserts, "
               f"{res.mass_g} g printed -> {folder}/compile.json")
    for m in res.missing:
        typer.echo(f"missing template: {m}", err=True)
    for m in res.geometry_warnings:
        typer.echo(f"warning: {m}", err=True)
    for m in res.geometry:
        typer.echo(f"geometry: {m}", err=True)
    if res.missing and not allow_missing:
        raise typer.Exit(2)
    if res.geometry and not allow_geometry:
        raise typer.Exit(3)
