"""`biogripper mjcf <design.json> --out model.xml [--scene ur5e|gen3|none] [--platform-height 0.75]`."""

from __future__ import annotations

import json
import pathlib

import typer

from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design

from .build_mjcf import compile_masses, meshes_from_dir
from .calibration import CalibParams
from .scene import ARMS, DEFAULT_PLATFORM_HEIGHT_M, build_scene

app = typer.Typer()
RESTRICTED_OUT = pathlib.Path("assets/restricted/out")
OUT = typer.Option(..., "--out", help="model XML to write")
SCENE = typer.Option("ur5e", "--scene", help="ur5e | gen3 | none")
HEIGHT = typer.Option(DEFAULT_PLATFORM_HEIGHT_M, "--platform-height", help="platform top above the floor, m")
MESH_DIR = typer.Option(None, "--mesh-dir", help="compile folder with STL parts")
SMOKE = typer.Option(False, "--smoke", help="ramp the tendons to 60 %, report as JSON")
RENDER = typer.Option(None, "--render", help="PNG after the smoke run")
BOX_MASS = typer.Option(False, "--box-mass", help="box mass estimate even with a compile folder")


def restricted_bricks(d: Design, reg: dict) -> list[str]:
    """Restricted brick types in a design, the wrist's `family` included (a wrist built from
    another brick family carries that family's geometry); same set as the CAD compiler's
    `is_restricted`."""
    from biogripper.compiler.cad.base import brick_types

    return sorted(t for t in brick_types(d) if t in reg and reg[t].restricted)


def gripper_mass(m) -> float:
    """Mass below the flange: the `mount` subtree, or the 2F-85 host with its fingers."""
    import mujoco

    for name in ("mount", "rq85/base_mount"):
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, name)
        if b >= 0:
            return float(m.body_subtreemass[b])
    return 0.0


@app.command("mjcf")
def mjcf_cmd(
    design: pathlib.Path,
    out: pathlib.Path = OUT,
    scene: str = SCENE,
    platform_height: float = HEIGHT,
    mesh_dir: pathlib.Path = MESH_DIR,
    smoke: bool = SMOKE,
    render: pathlib.Path = RENDER,
    box_mass: bool = BOX_MASS,
):
    """Write the MuJoCo model of a design: gripper on the arm on the static platform."""
    import mujoco

    if scene not in (*ARMS, "none"):
        raise typer.BadParameter(f"--scene must be one of {', '.join([*ARMS, 'none'])}")
    reg = load_registry()
    d = Design.model_validate_json(design.read_text())
    restricted = restricted_bricks(d, reg)
    if restricted:
        if RESTRICTED_OUT.resolve() not in out.resolve().parents:
            typer.echo(f"restricted bricks {restricted}: --out must be under {RESTRICTED_OUT}/", err=True)
            raise typer.Exit(2)
        if render is not None:
            typer.echo("restricted bricks: no render", err=True)
            raise typer.Exit(2)
    meshes = meshes_from_dir(mesh_dir) if mesh_dir else None
    # with a compile folder the bodies carry the compiled parts' masses (box estimate otherwise)
    masses = None
    if mesh_dir and (mesh_dir / "compile.json").exists() and not box_mass:
        masses = compile_masses(mesh_dir)
    xml = build_scene(d, reg, CalibParams.load(), arm=scene, platform_height_m=platform_height,
                      meshes=meshes, part_masses=masses)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(xml)
    m = mujoco.MjModel.from_xml_path(str(out))
    typer.echo(f"{out}: design {d.design_id}, scene {scene}, nq {m.nq}, nu {m.nu}, "
               f"ntendon {m.ntendon}, gripper mass {gripper_mass(m):.3f} kg ({'compiled' if masses else 'box'} body masses)")
    if smoke or render is not None:
        from dataclasses import asdict

        from biogripper.sim.mjcf_smoke import curl_run

        data = mujoco.MjData(m)
        res = curl_run(m, data=data)
        typer.echo(json.dumps(asdict(res), indent=1))
        if render is not None:
            from .render import render_png

            typer.echo(str(render_png(m, data, render)))
