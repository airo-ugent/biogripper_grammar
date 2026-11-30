"""Kit interface constants and small helpers shared by the Task 12 templates.

Decision `docs/decisions/2026-10-14-task-12-templates.md` (section "Kit interfaces") fixes these
numbers; the spec fixes only "M3 heat-set inserts in 4.0 mm bores and 2 mm pins" (section 4.2).

- Hub pattern (`m3insert` between mount, wrist and palm): four M3 on a 42 mm circle at 22.5,
  112.5, 202.5 and 292.5 degrees. The distal part of the joint carries the inserts, the proximal
  part the 3.4 mm clearance holes with 6.5 mm counterbores on its proximal face. The angles keep
  the pattern clear of the ISO 9409-1-50 M6 holes (45 degrees) and its dowel hole (0 degrees).
- Root pattern (`m3insert` between palm or mount and a finger root): two M3 10 mm apart across
  the finger's width (palm tangential), on the root's mid-height; the inserts are in the palm
  (or the mount), the screws run the length of the root from counterbores in its distal face.
"""

from __future__ import annotations

import functools
import math
import pathlib

import yaml
from build123d import Compound, Part, Solid

from .base import M3_INSERT_BORE_MM, PIN_D_MM

M3_CLEAR_MM = 3.4
M3_HEAD_CB_MM = 6.5          # counterbore diameter for an M3 socket head
M3_HEAD_CB_DEPTH_MM = 3.5
INSERT_DEPTH_MM = 6.0        # M3 x 5.7 mm heat-set insert plus 0.3 mm
HUB_M3_CIRCLE_MM = 42.0
HUB_M3_ANGLES_DEG = (22.5, 112.5, 202.5, 292.5)
ROOT_M3_SPACING_MM = 10.0
FIT_CLEARANCE_MM = 0.3       # pocket clearance until the Task 18 fit classes exist
WALL_MM = 1.6                # rigid (PETG/PLA) housing wall: four 0.4 mm perimeters
PIN_R = PIN_D_MM / 2
INSERT_R = M3_INSERT_BORE_MM / 2


def f(p: dict, key: str, default: float) -> float:
    v = p.get(key, default)
    return float(default if v is None else v)


def hub_pattern(circle_mm: float = HUB_M3_CIRCLE_MM) -> list[tuple[float, float]]:
    r = circle_mm / 2
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
            for a in HUB_M3_ANGLES_DEG]


def compound(parts: list[Part]) -> Part:
    """Disjoint solids as one Part (multi-part bricks in their assembled pose)."""
    solids: list[Solid] = []
    for p in parts:
        solids.extend(p.solids())
    return Part(Compound(solids).wrapped)


SERVOS_YAML = pathlib.Path("hardware/servos.yaml")
# interfaces measured on lab parts (2026-11-09: the AX-12A's bare-shaft mount), merged per model
SERVO_MOUNTS_YAML = pathlib.Path("hardware/servo-mounts.yaml")

# Datasheet fallback (Robotis e-manual pages cited in hardware/servos.yaml); used when the file
# or a field is missing so the templates build while the two servos.yaml drafts are reconciled.
_SERVO_FALLBACK = {
    "xl330_m288": {"body_mm": [20.0, 34.0, 26.0], "mass_g": 18, "horn_bolt_circle_mm": 8.0,
                       "horn_screw_d_mm": 2.0, "horn_od_mm": 12.0, "horn_proud_mm": 3.0,
                       "horn_from_top_mm": 10.0, "case_screw_d_mm": 2.0, "connector": "JST EH 3-pin",
                       "supply_v": 5.0},
    "xc330_m288": {"body_mm": [20.0, 34.0, 26.0], "mass_g": 23, "horn_bolt_circle_mm": 8.0,
                       "horn_screw_d_mm": 2.0, "horn_od_mm": 12.0, "horn_proud_mm": 3.0,
                       "horn_from_top_mm": 10.0, "case_screw_d_mm": 2.0, "connector": "JST EH 3-pin",
                       "supply_v": 5.0},
    "xm430_w350": {"body_mm": [28.5, 46.5, 34.0], "mass_g": 82, "horn_bolt_circle_mm": 16.0,
                       "horn_screw_d_mm": 2.5, "horn_od_mm": 20.0, "horn_proud_mm": 3.0,
                       "horn_from_top_mm": 11.25, "case_screw_d_mm": 2.5, "connector": "Molex 3-pin",
                       "supply_v": 12.0},
    # AX-12A (2026-11-03, docs/decisions/2026-11-03-vertebra-chain-integrity.md): the lab's bench
    # servo; drawing https://emanual.robotis.com/assets/images/dxl/ax/ax-12a_dimension.png. Its
    # horn's centre screw head is the only model with a `horn_centre_head_d_mm` (an ESTIMATE),
    # so the XL330 and XM430 spools keep the 4.5 mm centre bore.
    "ax12a": {"body_mm": [32.0, 50.0, 40.0], "mass_g": 54.6, "horn_bolt_circle_mm": 16.0,
                  "horn_screw_d_mm": 2.0, "horn_od_mm": 22.0, "horn_proud_mm": 3.0,
                  "horn_from_top_mm": 11.5, "case_screw_d_mm": 2.0, "connector": "Molex 3-pin",
                  "supply_v": 12.0, "horn_centre_head_d_mm": 5.0,
                  # horn-less mount on the bare shaft (2026-11-09,
                  # docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md): hardware/servo-mounts.yaml
                  "shaft_mount": {"source": "measured on the lab's orange pulley, Raman 2026-11-09",
                                  "bore_d_mm": 6.22, "bore_depth_mm": 4.08, "floor_mm": 1.71,
                                  "key_hole_d_mm": 2.55, "key_slot_w_mm": 1.75,
                                  "head_recess_d_mm": 5.6, "hub_ring_od_mm": 9.28,
                                  "pulley_height_mm": 15.94, "head_recess_depth_mm": 10.15}},
}


@functools.lru_cache(maxsize=4)
def _servo_file(path: str) -> dict:
    p = pathlib.Path(path)
    if not p.exists():
        return {}
    return (yaml.safe_load(p.read_text()) or {}).get("servos", {}) or {}


@functools.lru_cache(maxsize=4)
def _mounts_file(path: str) -> dict:
    p = pathlib.Path(path)
    if not p.exists():
        return {}
    return (yaml.safe_load(p.read_text()) or {}).get("mounts", {}) or {}


def servo(model: str, path: pathlib.Path | str = SERVOS_YAML,
          mounts: pathlib.Path | str = SERVO_MOUNTS_YAML) -> dict:
    """Servo envelope for the templates: body W x H x D (horn axis along D), horn and screws.

    Values come from `hardware/servos.yaml` (`servos.<model>` top level and its `cad:` block)
    and the measured interfaces in `hardware/servo-mounts.yaml` (`mounts.<model>`, 2026-11-09),
    falling back to the datasheet table above field by field.
    """
    if model not in _SERVO_FALLBACK:
        raise ValueError(f"unknown servo model {model!r}; known: {sorted(_SERVO_FALLBACK)}")
    out = dict(_SERVO_FALLBACK[model])
    entry = _servo_file(str(path)).get(model, {}) or {}
    for k in ("body_mm", "mass_g", "supply_v"):
        if k in entry:
            out[k] = entry[k]
    out.update({k: v for k, v in (entry.get("cad") or {}).items() if k in out})
    out.update({k: v for k, v in (_mounts_file(str(mounts)).get(model) or {}).items() if k in out})
    out["body_mm"] = [float(x) for x in out["body_mm"]]
    return out
