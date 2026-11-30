"""Brick registry (level 2 of the library) and the bio-block index (level 1).

Every `grammar/bricks/<name>.yaml` is a `BrickSpec`: family, ports, parameter ranges,
printability contract, CAD and MJCF hooks, status and the level-1 cards it cites in
`sources`. `grammar/blocks/index.yaml` lists the cards (spec section 4.0).
"""

from __future__ import annotations

import math
import pathlib
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

from .schema import Brick

STATUSES = ("template", "available", "printed_ok", "unavailable", "pending_drawing")
Status = Literal["template", "available", "printed_ok", "unavailable", "pending_drawing"]


class ParamSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")
    min: float | None = None
    max: float | None = None
    enum: list | None = None
    default: object = None
    # False: a parameter the search never draws or mutates (sampler, mutation, per-brick archive
    # genome); a design sets it explicitly or takes the default. Added 2026-11-03 for the
    # vertebra `chain` and `bridge_mm`, so the blind stream, every derived design_id and the
    # per-brick archives stay as they were (docs/decisions/2026-11-03-vertebra-chain-integrity.md).
    drawn: bool = True


class BrickSpec(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str
    family: str
    restricted: bool = False
    status: Status = "available"
    sources: list[str] = Field(default_factory=list)
    biology: str | None = None
    ports: dict[str, str] = Field(default_factory=dict)
    params: dict[str, ParamSpec] = Field(default_factory=dict)
    printability: dict = Field(default_factory=dict)
    cad: str | None = None
    # A brick that is a rule, not a part (`taper`): `module:function` of the rule the compiler,
    # the validator and the MJCF builder apply. Such a brick has `cad: null` and emits no part;
    # it is not a missing template (docs/decisions/2026-10-19-taper-template.md).
    rule: str | None = None
    mjcf: dict | None = None


def load_registry(root: str = "grammar/bricks") -> dict[str, BrickSpec]:
    reg: dict[str, BrickSpec] = {}
    for p in sorted(pathlib.Path(root).glob("*.yaml")):
        spec = BrickSpec.model_validate(yaml.safe_load(p.read_text()))
        if spec.name in reg:
            raise ValueError(f"{p}: duplicate brick name {spec.name}")
        reg[spec.name] = spec
    return reg


def is_rule(spec: BrickSpec) -> bool:
    """A rule brick (`rule:` set, no `cad:`): implemented in the compiler, never a part."""
    return bool(spec.rule) and not spec.cad


WristKind = Literal["servo", "tendon", "passive"]


def wrist_kind(spec: BrickSpec) -> WristKind:
    """Kind of a wrist-family brick, from its YAML rather than its name: `tendon` when it has a
    `tendon_in` port (`wrist`, whose `servo` parameter since 2026-10-21 names the drive of its
    tendon pair, docs/decisions/2026-10-21-wrist-servo.md), `servo` when it has a `servo`
    parameter or a `cable_in` port (`dxl_wrist`), else `passive` (compliance with no actuator:
    `wrist_cross_flexure`, `wrist_waterbomb`)."""
    if "tendon_in" in spec.ports:
        return "tendon"
    if "servo" in spec.params or "cable_in" in spec.ports:
        return "servo"
    return "passive"


# Passive wrist stack (templates in `biogripper/compiler/cad/passive_wrist.py`, decision
# docs/decisions/2026-10-14-passive-wrist-templates.md). The axial length depends on these, so
# the CAD stack, the MJCF body and the validator's TCP offset read them from here.
PW_MOUNT_DISK_MM = 8.0     # mount-side disk: kit inserts 6 mm deep from its proximal face
PW_DISK_MM = 6.0           # middle and hub-side disks (M3 counterbores 3.5 mm deep)
CF_FOOT_MM = 6.0           # cross-flexure blade-set foot: holds a 6 mm insert bore
CF_CROSS_DEG = 90.0        # crossing angle of the two blades of a pivot (symmetric CAFP)
WB_TAB_MM = 5.0            # waterbomb ring: pinned tab over each disk boss
WB_DISK_D_MM = 63.0        # waterbomb end disks: the iso50 footprint (source: 62 and 65 mm)


def passive_wrist_depth_mm(p: dict) -> float:
    """Axial length of a passive wrist from its effective parameters, end disks included
    (the template's bounding box along the wrist axis).

    Waterbomb (`height_mm` is the free panel height) and buckle ring (`height_mm` is the
    chevron cell height, docs/decisions/2026-10-19-wrist_buckle_ring-template.md): mount disk,
    two ring tabs, the panels or cells, hub disk. Cross-axis flexure: mount disk, per pivot two blade-set feet and the blades'
    axial span `blade_len_mm * cos(CF_CROSS_DEG / 2)`, a shared middle disk between two
    pivots, hub disk."""
    if "height_mm" in p:
        return PW_MOUNT_DISK_MM + 2 * WB_TAB_MM + float(p["height_mm"]) + PW_DISK_MM
    axes = int(p.get("axes", 1))
    span = float(p.get("blade_len_mm", 20.0)) * math.cos(math.radians(CF_CROSS_DEG / 2))
    return PW_MOUNT_DISK_MM + axes * (2 * CF_FOOT_MM + span) + axes * PW_DISK_MM


def _is_number(v: object) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def check_params(brick: Brick, spec: BrickSpec) -> list[str]:
    errs: list[str] = []
    for k, v in brick.params.items():
        ps = spec.params.get(k)
        if ps is None:
            errs.append(f"{spec.name}.{k}: unknown parameter")
            continue
        if ps.enum is not None and v not in ps.enum:
            errs.append(f"{spec.name}.{k}={v!r}: must be one of {ps.enum}")
        if ps.min is not None or ps.max is not None:
            if not _is_number(v):
                errs.append(f"{spec.name}.{k}={v!r}: must be a number")
                continue
            if ps.min is not None and v < ps.min:
                errs.append(f"{spec.name}.{k}={v}: below minimum {ps.min}")
            if ps.max is not None and v > ps.max:
                errs.append(f"{spec.name}.{k}={v}: above maximum {ps.max}")
    return errs


def with_defaults(brick: Brick, spec: BrickSpec) -> dict:
    out = {k: ps.default for k, ps in spec.params.items() if ps.default is not None}
    out.update(brick.params)
    return out


def load_blocks(root: str = "grammar/blocks") -> dict[str, dict]:
    """Read `index.yaml` (a list of `{id, name, organism, status, restricted, card}`)."""
    p = pathlib.Path(root) / "index.yaml"
    if not p.exists():
        return {}
    entries = yaml.safe_load(p.read_text()) or []
    return {e["id"]: e for e in entries}


def check_sources(reg: dict[str, BrickSpec], blocks: dict[str, dict]) -> list[str]:
    errs: list[str] = []
    for name, spec in sorted(reg.items()):
        missing = [s for s in spec.sources if s not in blocks]
        if missing:
            errs.append(f"{name}: sources not in the blocks index: {', '.join(missing)}")
    return errs
