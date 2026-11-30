"""Shared pieces of the CAD compiler: the template protocol, output roots, records, export.

Frames used by every template:

- Part frame: the solid as `build()` returns it, centred on the origin, +X distal (along the
  finger), +Z the flexion (palmar) side, Y across the width. STL and STEP are written in this
  frame; `PartRecord.orientation` tells the slicer step how to lay the part on the bed.
- Chain frame, used by `channel_ports(params)`: x = 0 on the proximal joint plane and x = pitch
  on the distal one, z = 0 on the flexion face, y = 0 on the mid-plane. Consecutive segments of
  a finger are placed in the finger frame by adding their pitches along x with their flexion
  faces flush (the P5 palmar face is flat, `assets/nijs/README.md`), so a channel held at a fixed
  depth below the flexion face lines up across a taper.

The grammar modules (Tasks 6 and 7) are imported only for type checking so the templates and
their tests run on their own.
"""

from __future__ import annotations

import importlib
import pathlib
from dataclasses import asdict, dataclass, field
from typing import TYPE_CHECKING, Any, Protocol, runtime_checkable

from build123d import Part, export_step, export_stl

if TYPE_CHECKING:  # pragma: no cover
    from biogripper.grammar.bricks import BrickSpec
    from biogripper.grammar.schema import Design

# Kit interfaces (spec section 4.2): 2 mm pins and M3 heat-set inserts in 4.0 mm bores. The
# clearance on top of these nominal diameters is a calibration fit class (Task 18); templates
# take it as a parameter that defaults to 0.
PIN_D_MM = 2.0
M3_INSERT_BORE_MM = 4.0

# g per mm3 (plan Task 8 uses the same table in the validator's mass estimate)
DENSITY = {"tpu95a": 1.21e-3, "petg": 1.27e-3, "pla": 1.24e-3}
INSERT_MASS_G = 0.3

RESTRICTED_OUT =pathlib.Path("assets/restricted/out")
BUILD_OUT = pathlib.Path("build")


@runtime_checkable
class BrickCAD(Protocol):
    def build(self, params: dict) -> Part: ...


class MissingTemplate(LookupError):
    """The brick has no `cad:` path or its template module or class does not exist yet."""


def load_cad(spec: BrickSpec) -> BrickCAD:
    if not spec.cad:
        raise MissingTemplate(f"{spec.name}: no cad: path in its YAML")
    mod, _, cls = spec.cad.partition(":")
    try:
        module = importlib.import_module(mod)
    except ModuleNotFoundError as e:
        if e.name and mod.startswith(e.name):
            raise MissingTemplate(f"{spec.name}: template module {mod} does not exist") from e
        raise
    if not hasattr(module, cls):
        raise MissingTemplate(f"{spec.name}: {mod} has no class {cls}")
    return getattr(module, cls)()


def brick_types(d: Design) -> set[str]:
    types = {d.mount.type}
    if d.hub is not None:
        types.add(d.hub.type)
    if d.wrist is not None:
        types.add(d.wrist.type)
        # a wrist built from another brick family carries that family's geometry
        fam = d.wrist.params.get("family")
        if isinstance(fam, str):
            types.add(fam)
    for f in d.fingers:
        types |= {s.type for s in f.segments} | {lk.type for lk in f.locks}
        types |= {f.root.type, f.tip.type, f.taper.type}
        if f.antagonist is not None:
            types.add(f.antagonist.type)
        for t in f.tendons:
            types |= {t.actuator.type, t.route.type}
    return types


def is_restricted(d: Design, reg: dict) -> bool:
    return any(reg[t].restricted for t in brick_types(d) if t in reg)


def out_root_for(d: Design, reg: dict, root: pathlib.Path | None = None) -> pathlib.Path:
    """`assets/restricted/out/<id>/` if any brick is restricted, else `build/<id>/`.

    An explicit `root` is honoured for unrestricted designs only: restricted geometry never
    leaves `assets/restricted/out/`, so for those `root` must lie inside it.
    """
    restricted = is_restricted(d, reg)
    if root is not None:
        root = pathlib.Path(root)
        if restricted and not _inside(root, RESTRICTED_OUT):
            raise ValueError(
                f"design {d.design_id} uses a restricted brick; output must stay under "
                f"{RESTRICTED_OUT}/, not {root}"
            )
        return root / d.design_id
    return (RESTRICTED_OUT if restricted else BUILD_OUT) / d.design_id


def _inside(path: pathlib.Path, parent: pathlib.Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


# Brick parameters that are slicer settings, not geometry: parameter -> (process-profile key,
# short label for plate names, value formatter). `biogripper slice` prints a part that carries
# one with a process profile derived from its material's (docs/kit/printing.md). `wall_loops`
# has no brick yet; it is listed so a brick that gains a wall count needs no slicer change.
SLICER_PARAMS: dict[str, tuple[str, str, Any]] = {
    "infill_pct": ("sparse_infill_density", "infill", lambda v: f"{float(v):g}%"),
    "wall_loops": ("wall_loops", "walls", lambda v: str(int(v))),
}


def slicer_settings(explicit: dict) -> dict[str, str]:
    """Process-profile overrides for a part from the parameters a design sets explicitly
    (`Brick.params`, not the brick defaults): a part without them prints with its material's
    profile (materials.yaml), as before 2026-10-20."""
    return {key: fmt(explicit[p]) for p, (key, _, fmt) in SLICER_PARAMS.items()
            if explicit.get(p) is not None}


@dataclass
class PartRecord:
    name: str
    stl: str
    step: str
    material: str
    volume_mm3: float
    mass_g: float
    restricted: bool
    orientation: str
    brick: str = ""
    # per-part process-profile overrides for the slicer (`slicer_settings`); empty = the
    # material's profile
    slicer: dict[str, str] = field(default_factory=dict)


@dataclass
class CompileResult:
    design_id: str
    parts: list[PartRecord] = field(default_factory=list)
    bom: list[dict] = field(default_factory=list)
    assembly_steps: int = 0
    inserts: int = 0
    mass_g: float = 0.0
    restricted: bool = False
    missing: list[str] = field(default_factory=list)  # bricks whose template does not exist yet
    # template `check()` messages with the compiler's parameters (`validate.brick_geometry`):
    # failures, and the caveats the validator also only warns about
    geometry: list[str] = field(default_factory=list)
    geometry_warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def export_part(part: Part, name: str, folder: pathlib.Path) -> tuple[str, str]:
    folder.mkdir(parents=True, exist_ok=True)
    stl, step = folder / f"{name}.stl", folder / f"{name}.step"
    export_stl(part, str(stl), tolerance=0.02)
    export_step(part, str(step))
    return str(stl), str(step)
