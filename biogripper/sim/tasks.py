"""Task set (spec section 6.1, D11): the twelve task-target pairs, their placeholder fixtures as
MuJoCo geoms, the media models and the five pre-sampled approach poses per pair.

Fixture geometry (plan Task 19, 2026-10-20): `FIXTURE_GEOMETRY` "placeholder" (default, the
primitives of 2026-10-14 in `PLACEHOLDER_GEOMETRY`, so existing results reproduce) or "twin" (the
`twin:` blocks of `hardware/fixtures/fixtures.yaml`, read at scene build: 8 mm tiles, a bowl with
a flat base, the pipe on two saddles, the corner wall standing on the plate with its holders).
A task carries its own choice in `obj["fixture_geometry"]` (`with_fixture_geometry`); switching
the default is a pre-registration item. The protocol (`sim/protocol.py`) only uses the functions
below, so the twins replace the geometry without touching it. The placeholder description below
stays the default's.

World frame (the scene of `compiler/mjcf/scene.py`): z up, the UR5e base on the platform top at
(0, 0, h), h = `platform_height_m` (0.75 m, D6). A table whose top is at h stands in front of
the platform; every fixture sits around the work centre (X0, 0).

Surfaces (wipe). A patch is parameterised by (u, v) in metres of arc length on the surface:
u along the raster lanes (world y), v across them. `surface_frame(task, u, v, shift)` gives the
point, the outward normal and the lane tangent; `uv_of` maps contact points back. Placeholder
geometry and the deviations of the patch from the spec's 20 x 20 cm (they cannot fit):
- S1 tile: 30 x 30 x 1 cm box; patch 20 x 20 cm, five 20 cm lanes at 4 cm.
- S2 bowl: spherical cap, sphere radius 18 cm, rim radius 12 cm (24 cm bowl, 4.6 cm deep), tiled
  with 5 mm boxes tangent to the sphere (a concave mesh would collide as its convex hull); patch
  = the 2 cm cells of the projected 20 x 20 cm square whose centres lie within 10 cm of the bowl
  axis; lanes at 4 cm, clipped to 10 cm from the axis.
- S3 pipe: 63 mm cylinder along y on a 3 cm block; patch 20 cm along the axis by the upper
  10 cm of arc (+-91 deg); five lanes at 2 cm of arc (+-73 deg), not 4 cm.
- S4 corner: floor tile and wall tile at 90 deg, wall face towards the arm; patch 20 cm along
  the crease by 10 cm of floor and 10 cm of wall (v < 0 floor distance, v > 0 wall height);
  lanes at v = -8, -4, 0, 4, 8 cm, the commanded normal blends over +-2 cm at the crease.
The folded cloth is a compliant pad (decision 2026-10-14-sim-backend) of the folded cloth's size
(`PAD_FOLD`: 100 x 100 x 2.8 mm folded in four, 50 x 100 x 5.6 mm in eight, 12 g; until
2026-10-17 a 20 x 20 x 5 mm, 2 g pad, now `PAD_FOLD` "spike"; docs/research/2026-10-17-pad-size.md):
a 3D trilinear flex lying loose on the table at the tray place `PAD_TRAY_XY`, which the gripper picks
up before the wipe (`PAD_START` "tray", request 10, docs/decisions/2026-10-16-wiping-loose-pad.md;
"hand" keeps the 2026-10-14 start in the grasp, 15 cm over the tray place). Its contacts follow
its own contact model (`PAD_CONTACT_PRIORITY`, docs/research/2026-10-16-wipe-slip-diagnosis.md).
`PAD_MODEL` "sheet" replaces the block by the folded cloth as a draping 2D flex of the same size,
mass and friction (docs/research/2026-10-17-cloth-sheet.md); the block stays the default until
Francis chooses.

Instruments (brush pass) are rigid bodies with a free joint on the table; media (pick and
place) are a 2D flex cloth (M1 flat, M2 settled from a 30 cm drop), a 3D trilinear flex
sponge (M3) and a rigid capsule brush with a box head (M4). The media models are the ones the
spec names; their fidelity is reported separately and they stay out of H3.

Poses: per pair five approach poses (yaw about the approach axis, relative to the design's
reference finger, and an xy jitter within +-1 cm drawn once with seed 20261014). For surfaces
the jitter shifts the fixture against the robot's belief (the raster runs where the robot
believes the patch is; coverage counts on the actual patch); for instruments it moves the
object, and the hand re-centres its fingertip gap on the object's actual axis; for media it is
the hand's offset from the object at the grasp. `poses(pair_id)` gives them as (TCP position,
approach axis) tuples for the reachability validator: the raster start on the patch for the
surfaces, the object top for the others.

Force limits, object masses and friction are proposals (`source: default`); the task set and the
poses freeze at prereg-v1.
"""

from __future__ import annotations

import functools
import itertools
import math
import pathlib
from dataclasses import dataclass, field

import numpy as np

FIXTURE_STATUS = "placeholder until Task 19"
X0 = 0.45            # work centre, m from the arm base axis
TABLE_X = (0.22, 0.82)
TABLE_Y = 0.40       # half width
TILE_T = 0.01
CELL_M = 0.02        # coverage cells (spec 6.3)
LANE_LEN = 0.20
SOFT = 'solref="0.002 1" solimp="0.99 0.999 0.0001 0.5 2"'   # flex contacts (Task 5 decision)

PAD_TRAY_XY = (X0, -0.27)   # the pad's place before a wipe, clear of every fixture
PAD_SPAWN_Z_M = 0.15        # the pad starts in the grasp this high over the tray place
# Where the wipe pad starts (proposal for prereg-v1, docs/decisions/2026-10-16-wiping-loose-pad.md,
# docs/research/2026-10-16-wipe-slip-diagnosis.md): "tray" (default): lying loose on the table at
# the tray place, picked up by the policy (descent with the contact guard, close while yielding to
# the table, hold, lift): the gripper grasps the loose pad. "hand": spawned 15 cm over the tray
# place, held still while the hand closes around it (the 2026-10-14 proposal; the held pad lets
# the fingertips sink 5 to 7 mm into it, a simulation artefact).
PAD_START = "tray"

# Bowl, pipe, corner placeholders
BOWL_RS, BOWL_RIM = 0.18, 0.12
BOWL_PATCH_R = 0.10
# S2 lane clipping (prereg-v1 draft Q3, FIX "Outcome change"): on (default since 2026-10-23, Q3
# decided by the silence rule, docs/decisions/2026-10-23-s2-lane-clipping.md), each bowl lane is
# shortened so the pad's footprint (`pad_dims`, x across the lanes, y along them) stays inside
# the rim radius, and a lane with no room is dropped (`bowl_lane_report`): 76 of the 80 patch
# cells sweepable with the eight-fold pad. Off (comparisons only), the lanes end 10 cm from the
# axis (`patch_radius`) and the 100 mm pad overhangs the 12 cm rim by up to 3.6 cm.
CLIP_LANES_TO_RIM = True
PIPE_R, PIPE_BLOCK_H, PIPE_LEN = 0.0315, 0.03, 0.30
PIPE_V = 0.05
CORNER_BLEND = 0.02
CORNER_WALL_DX = 0.10   # wall face at X0 + 0.10

FIXTURES_YAML = pathlib.Path(__file__).resolve().parents[2] / "hardware/fixtures/fixtures.yaml"
FIXTURE_GEOMETRIES = ("placeholder", "twin")
FIXTURE_GEOMETRY = "placeholder"
TWIN_STATUS = "twin (hardware/fixtures/fixtures.yaml)"
# The placeholder geometry in the twin's parameters. Bowl: an axisymmetric profile, a flat base of
# radius `flat_base_radius` and a wall arc of radius `wall_radius` tangent to it (flat base 0: the
# spherical cap); `base_z` is the inner bottom over the table. Pipe: support boxes
# (dx, dy, sx, sy, sz) under the pipe. Corner: the wall tile's bottom on the floor tile's top
# (placeholder) or on the plate (twin), holder boxes (dx behind the wall, dy, sx, sy, sz).
PLACEHOLDER_GEOMETRY: dict[str, dict] = {
    "tile": {"thickness": TILE_T, "side_x": 0.30, "side_y": 0.30},
    "bowl": {"rim_radius": BOWL_RIM, "wall_radius": BOWL_RS, "flat_base_radius": 0.0, "base_z": TILE_T,
             "patch_radius": BOWL_PATCH_R},
    "pipe": {"radius": PIPE_R, "length": PIPE_LEN, "bottom_height": PIPE_BLOCK_H, "patch_half_arc": PIPE_V,
             "supports": ((0.0, 0.0, 0.04, PIPE_LEN, PIPE_BLOCK_H),)},
    "corner": {"tile_thickness": TILE_T, "tile_side": 0.30, "wall_dx": CORNER_WALL_DX, "wall_on_plate": False,
               "holders": ()},
}
_YAML_KEY = {"tile": "S1_tile", "bowl": "S2_bowl", "pipe": "S3_pipe", "corner": "S4_corner"}


@functools.lru_cache(maxsize=4)
def _twin_geometry(path: str) -> dict[str, dict]:
    """The `twin:` blocks of fixtures.yaml in the parameters of `PLACEHOLDER_GEOMETRY`."""
    import yaml

    fx = yaml.safe_load(pathlib.Path(path).read_text())["fixtures"]

    def tw(kind):
        return {k: v["value"] for k, v in fx[_YAML_KEY[kind]]["twin"].items() if k != "kind"}

    tile, bowl, pipe, corner = tw("tile"), tw("bowl"), tw("pipe"), tw("corner")
    rim, rb, d = bowl["rim_radius"], bowl["flat_base_radius"], bowl["depth"]
    sx, sy, sz = pipe["saddle_size_xyz"]
    hx, hy, hz = corner["holder_size_xyz"]
    return {
        "tile": {"thickness": tile["thickness"], "side_x": tile["side_x"], "side_y": tile["side_y"]},
        "bowl": {"rim_radius": rim, "wall_radius": ((rim - rb) ** 2 + d * d) / (2 * d), "flat_base_radius": rb,
                 "base_z": bowl["base_z"], "patch_radius": bowl["patch_radius"]},
        "pipe": {"radius": pipe["radius"], "length": pipe["length"], "bottom_height": pipe["bottom_height"],
                 "patch_half_arc": pipe["patch_half_arc"],
                 "supports": tuple((0.0, s * pipe["saddle_y"], sx, sy, sz) for s in (-1, 1))},
        "corner": {"tile_thickness": corner["tile_thickness"], "tile_side": corner["tile_side"],
                   "wall_dx": corner["wall_dx"], "wall_on_plate": bool(corner["wall_on_plate"]),
                   "holders": tuple((hx / 2, s * corner["holder_y"], hx, hy, hz) for s in (-1, 1))},
    }


def fixture_geometry(task) -> str:
    """"placeholder" or "twin": `task.obj["fixture_geometry"]` when set, else `FIXTURE_GEOMETRY`."""
    g = task.obj.get("fixture_geometry", FIXTURE_GEOMETRY)
    if g not in FIXTURE_GEOMETRIES:
        raise ValueError(f"fixture geometry must be one of {FIXTURE_GEOMETRIES}")
    return g


def geom(task) -> dict:
    """Fixture parameters of a surface pair under its fixture geometry."""
    kind = task.obj["surface"]
    if fixture_geometry(task) == "placeholder":
        return PLACEHOLDER_GEOMETRY[kind]
    return _twin_geometry(str(FIXTURES_YAML))[kind]


def with_fixture_geometry(task, which: str):
    """A copy of a task with the fixture geometry `which` ("placeholder" or "twin")."""
    import dataclasses

    if which not in FIXTURE_GEOMETRIES:
        raise ValueError(f"fixture geometry must be one of {FIXTURE_GEOMETRIES}")
    return dataclasses.replace(task, obj={**task.obj, "fixture_geometry": which})

# Media and object parameters: read from params.yaml `media:` (each value with its source);
# these copies are the fallback when a CalibParams without that block is passed.
MEDIA_DEFAULTS: dict[str, dict] = {
    "pad_young_pa": {"value": 2.0e5, "source": "default (Task 5 spike value, not measured)"},
    "pad_poisson": {"value": 0.2, "source": "default (Task 5 spike value)"},
    "pad_mass_kg": {"value": 0.002, "source": "default (Task 5 spike value)"},
    "pad_friction": {"value": 0.6, "source": "default (Task 5 spike value)"},
    "cloth_mass_kg": {"value": 0.012, "source": "default (300 g/m2 microfibre, 20 x 20 cm)"},
    "cloth_friction": {"value": 0.6, "source": "default"},
    "sponge_young_pa": {"value": 5.0e4, "source": "default (polyurethane foam, not measured)"},
    "sponge_poisson": {"value": 0.1, "source": "default"},
    "sponge_mass_kg": {"value": 0.012, "source": "default"},
    "sponge_friction": {"value": 0.8, "source": "default"},
    "object_friction": {"value": 0.5, "source": "default"},
    "surface_friction": {"value": 0.6, "source": "default (Task 5 spike: pad_friction on the table)"},
}


def media_param(cal, key: str) -> float:
    """`media.<key>` from params.yaml when present, else the default above."""
    node = cal._get("media", key) if cal is not None else None
    if isinstance(node, dict) and "value" in node:
        return float(node["value"])
    return float(MEDIA_DEFAULTS[key]["value"])


# Media and instrument geometry (docs/research/2026-10-20-media-models.md): `MEDIA_GEOMETRY`
# "placeholder" (default: the objects of 2026-10-14 in `_TASKS`, so existing results reproduce)
# or "twin" (the sizes and masses of `hardware/fixtures/fixtures.yaml`, the fixture entries of
# I1 to I4 and M1 to M4). Differences of the twin from the placeholder: the cloth's vertex
# radius is half the measured-to-be layer thickness (0.35 mm, a 0.7 mm sheet) instead of 1 mm
# (a 2 mm sheet), and the brush spans the fixtures file's 300 mm (handle cylinder 227.5 mm)
# instead of 292.5 mm (220 mm). The cloth and sponge masses stay with params.yaml (`media:`)
# under both, as the fixtures file reads them from there. A task carries its own choice in
# `obj["media_geometry"]` (`with_media_geometry`); switching the default is a
# pre-registration item.
MEDIA_GEOMETRIES = ("placeholder", "twin")
MEDIA_GEOMETRY = "placeholder"
_MEDIA_TWIN_KEYS = ("cloth_r", "cloth_side", "support_size", "support_y")   # keys only the twin sets


@functools.lru_cache(maxsize=4)
def _media_twin(path: str) -> dict[str, dict]:
    """Per pair id, the `obj` entries of the twin from the fixture entries of fixtures.yaml."""
    import yaml

    fx = yaml.safe_load(pathlib.Path(path).read_text())["fixtures"]

    def v(key, f):
        return fx[key][f]["value"]

    out: dict[str, dict] = {}
    for pid, key, hk in (("I1", "I1_tube", "length"), ("I3", "I3_bottle", "height")):
        r, h = v(key, "diameter") / 2, v(key, hk)
        out[pid] = {"r": r, "h": h, "mass": v(key, "mass"), "footprint": ("circle", r), "top": h,
                    "far": (0.0, 0.0, -h / 2)}
    r, h = v("I2_petri", "diameter") / 2, v("I2_petri", "height")
    out["I2"] = {"r": r, "h": h, "mass": v("I2_petri", "mass"), "footprint": ("circle", r), "top": h,
                 "far": (r, 0.0, 0.0)}
    w, ln, t = v("I4_spatula", "width"), v("I4_spatula", "length"), v("I4_spatula", "thickness")
    ssx, ssy, ssz = v("I4_spatula", "supports_size_xyz")
    out["I4"] = {"size": (w, ln, t), "mass": v("I4_spatula", "mass"), "support_h": ssz,
                 "support_size": (ssx, ssy), "support_y": v("I4_spatula", "supports_y"),
                 "footprint": ("rect", w / 2, ln / 2), "top": ssz + t, "far": (0.0, ln / 2, 0.0)}
    c = "M1_M2_cloth"
    cr = v(c, "layer_thickness") / 2
    out["M1"] = {"cloth_side": v(c, "side"), "cloth_r": cr, "top": 2 * cr}
    out["M2"] = {"cloth_side": v(c, "side"), "cloth_r": cr}
    out["M3"] = {"size": tuple(v("M3_sponge", "size_xyz"))}
    rb = v("M4_brush", "handle_diameter") / 2
    head = tuple(v("M4_brush", "head_xyz"))
    hl = v("M4_brush", "length") - rb - head[1]      # free cap + handle cylinder + head = length
    out["M4"] = {"r": rb, "handle": hl, "head": head, "mass": v("M4_brush", "mass"),
                 "footprint": ("rect", rb, hl / 2), "top": head[2], "far": (0.0, hl / 2 + 0.04, 0.0)}
    return out


def media_geometry(task) -> str:
    """"placeholder" or "twin" of an instrument or medium (`obj["media_geometry"]`, else the
    choice the task was loaded with)."""
    g = task.obj.get("media_geometry", "placeholder")
    if g not in MEDIA_GEOMETRIES:
        raise ValueError(f"media geometry must be one of {MEDIA_GEOMETRIES}")
    return g


def with_media_geometry(task, which: str):
    """A copy of an instrument or media pair with the geometry `which` ("placeholder" or "twin");
    other options in `task.obj` are kept."""
    import dataclasses

    if which not in MEDIA_GEOMETRIES:
        raise ValueError(f"media geometry must be one of {MEDIA_GEOMETRIES}")
    if task.family == "surface":
        raise ValueError("media geometry applies to instruments and media; surfaces use with_fixture_geometry")
    base = next(t["obj"] for t in _TASKS if t["id"] == task.id)
    obj = {k: v for k, v in task.obj.items() if k not in _MEDIA_TWIN_KEYS}
    obj.update(base)
    if which == "twin":
        obj.update(_media_twin(str(FIXTURES_YAML))[task.id])
    obj["media_geometry"] = which
    return dataclasses.replace(task, obj=obj)


# Per-task media and protocol options (comparisons only; they travel with the task to the worker
# processes, docs/research/2026-10-20-media-models.md): `media_priority` (0 or 1, else
# `MEDIA_CONTACT_PRIORITY`), `media_held` (protocol held rule of a flex medium, "vertices" or
# "mass"), `contact_threshold` (protocol contact threshold, "contact" or "pressure"),
# `sponge_grid` (vertices along x, y, z), `sponge_dof` ("trilinear" or "quadratic"), `placement`
# (a key of `protocol.CALIB_PLACES`, the grasp placement rule of brush pass and pick and place),
# `media_grasp` (cloth grasp rule, `protocol.media_grasp`).
MEDIA_OPTIONS = ("media_priority", "media_held", "contact_threshold", "sponge_grid", "sponge_dof", "placement",
                 "media_grasp")


def with_media_options(task, **opts):
    """A copy of a task with media options in `task.obj` (None values are left out)."""
    import dataclasses

    bad = set(opts) - set(MEDIA_OPTIONS)
    if bad:
        raise ValueError(f"media options must be among {sorted(MEDIA_OPTIONS)}, not {sorted(bad)}")
    if opts.get("media_priority") not in (None, 0, 1):
        raise ValueError("media_priority must be 0 or 1")
    if opts.get("sponge_dof") not in (None, "trilinear", "quadratic"):
        raise ValueError("sponge_dof must be 'trilinear' or 'quadratic'")
    if opts.get("sponge_grid") is not None:
        g = tuple(int(x) for x in opts["sponge_grid"])
        if len(g) != 3 or min(g) < 2:
            raise ValueError("sponge_grid needs three vertex counts of at least 2")
        opts["sponge_grid"] = g
    return dataclasses.replace(task, obj={**task.obj, **{k: v for k, v in opts.items() if v is not None}})


def media_priority(task) -> int:
    return int(task.obj.get("media_priority", MEDIA_CONTACT_PRIORITY))


@dataclass(frozen=True)
class TaskPose:
    idx: int
    yaw_deg: float
    jitter_m: tuple[float, float]


@dataclass(frozen=True)
class Task:
    id: str
    family: str              # surface | instrument | media
    primitive: str           # wipe | brush_pass | pick_place
    target: str
    simulated_as: str
    in_h3: bool
    force_limit_n: float
    obj: dict = field(default_factory=dict)
    platform_height_m: float = 0.75
    poses: tuple[TaskPose, ...] = ()
    impratio: float = 10.0

    @property
    def table_top(self) -> float:
        return self.platform_height_m

    @property
    def fixture(self) -> str:
        """`FIXTURE_STATUS` under the placeholder geometry, `TWIN_STATUS` under the twin."""
        return TWIN_STATUS if fixture_geometry(self) == "twin" else FIXTURE_STATUS


YAWS_DEG = (0.0, 15.0, -15.0, 30.0, -30.0)
JITTER = {
    "S1": [(0.0056, -0.0005), (-0.0077, 0.0074), (0.0019, -0.0019), (0.0013, 0.0046), (0.0006, -0.003)],
    "S2": [(-0.0001, 0.0098), (-0.0027, 0.0061), (-0.0005, 0.0051), (0.0028, -0.0059), (0.0077, 0.0046)],
    "S3": [(0.009, 0.0068), (0.0047, -0.0045), (0.0079, 0.0021), (0.0031, -0.0061), (0.006, 0.006)],
    "S4": [(0.0073, -0.0004), (0.0075, 0.0095), (0.0049, 0.0016), (0.0034, -0.0045), (-0.0064, 0.0068)],
    "I1": [(-0.0058, 0.0049), (0.0056, -0.0062), (-0.0063, -0.0008), (-0.0033, -0.0049), (-0.0039, -0.0015)],
    "I2": [(0.0059, 0.0085), (0.0017, 0.0063), (-0.0015, -0.0094), (-0.003, -0.0085), (-0.0039, 0.0023)],
    "I3": [(0.0041, -0.0046), (0.0014, -0.0033), (-0.0012, -0.0034), (0.008, -0.0094), (-0.0005, 0.0025)],
    "I4": [(0.0007, -0.0056), (0.0077, 0.0039), (0.0033, -0.0009), (-0.0021, 0.0005), (-0.0033, -0.0034)],
    "M1": [(0.0016, -0.0091), (0.009, 0.0082), (-0.0045, -0.0076), (0.0051, -0.008), (0.0007, -0.0065)],
    "M2": [(0.0036, 0.009), (0.0073, 0.0082), (-0.0039, -0.002), (-0.0038, -0.0067), (0.006, 0.0041)],
    "M3": [(0.0022, -0.0018), (-0.0008, -0.0001), (0.0049, 0.0066), (-0.0008, -0.0084), (0.0007, -0.0025)],
    "M4": [(-0.0089, -0.0048), (-0.0098, -0.0019), (-0.0072, -0.0085), (0.0029, 0.0023), (-0.0034, 0.002)],
}

# obj: kind rigid|cloth|sponge|pad; shape for the scene; footprint (world xy, axis-aligned) for
# the grasp clearance; top height above the table; far point (object frame) for the brush force.
_TASKS = [
    {"id": "S1", "family": "surface", "primitive": "wipe", "target": "flat laminated tile 30 x 30 cm",
         "simulated_as": "plane (box tile) and a compliant pad", "in_h3": True, "force_limit_n": 20.0,
         "obj": {"kind": "pad", "surface": "tile"}},
    {"id": "S2", "family": "surface", "primitive": "wipe", "target": "concave stainless bowl, 24 cm",
         "simulated_as": "spherical cap (tangent box tiles) and a compliant pad", "in_h3": True, "force_limit_n": 20.0,
         "obj": {"kind": "pad", "surface": "bowl"}},
    {"id": "S3", "family": "surface", "primitive": "wipe", "target": "convex 63 mm PVC pipe on a block",
         "simulated_as": "cylinder and a compliant pad", "in_h3": True, "force_limit_n": 20.0,
         "obj": {"kind": "pad", "surface": "pipe"}},
    {"id": "S4", "family": "surface", "primitive": "wipe", "target": "inside corner, two tiles at 90 deg",
         "simulated_as": "two planes (box tiles) and a compliant pad", "in_h3": True, "force_limit_n": 20.0,
         "obj": {"kind": "pad", "surface": "corner"}},
    {"id": "I1", "family": "instrument", "primitive": "brush_pass", "target": "50 mL centrifuge tube 30 x 115 mm, 15 g",
         "simulated_as": "rigid cylinder", "in_h3": True, "force_limit_n": 30.0,
         "obj": {"kind": "rigid", "shape": "cylinder", "r": 0.015, "h": 0.115, "mass": 0.015,
              "footprint": ("circle", 0.015), "top": 0.115, "far": (0.0, 0.0, -0.0575)}},
    {"id": "I2", "family": "instrument", "primitive": "brush_pass", "target": "90 mm petri dish 90 x 15 mm, 20 g",
         "simulated_as": "rigid cylinder", "in_h3": True, "force_limit_n": 20.0,
         "obj": {"kind": "rigid", "shape": "cylinder", "r": 0.045, "h": 0.015, "mass": 0.020,
              "footprint": ("circle", 0.045), "top": 0.015, "far": (0.045, 0.0, 0.0)}},
    {"id": "I3", "family": "instrument", "primitive": "brush_pass", "target": "250 mL reagent bottle 60 x 140 mm, 90 g",
         "simulated_as": "rigid cylinder", "in_h3": True, "force_limit_n": 60.0,
         "obj": {"kind": "rigid", "shape": "cylinder", "r": 0.030, "h": 0.140, "mass": 0.090,
              "footprint": ("circle", 0.030), "top": 0.140, "far": (0.0, 0.0, -0.07)}},
    {"id": "I4", "family": "instrument", "primitive": "brush_pass", "target": "stainless spatula, 200 mm",
         "simulated_as": "rigid blade on two support blocks", "in_h3": True, "force_limit_n": 100.0,
         "obj": {"kind": "rigid", "shape": "blade", "size": (0.012, 0.200, 0.003), "mass": 0.030,
              "support_h": 0.03, "footprint": ("rect", 0.006, 0.100), "top": 0.033, "far": (0.0, 0.10, 0.0)}},
    {"id": "M1", "family": "media", "primitive": "pick_place", "target": "flat microfibre cloth 20 x 20 cm",
         "simulated_as": "flex sheet", "in_h3": False, "force_limit_n": 50.0, "impratio": 1.0,
         "obj": {"kind": "cloth", "crumpled": False, "footprint": None, "top": 0.002}},
    {"id": "M2", "family": "media", "primitive": "pick_place", "target": "the same cloth crumpled",
         "simulated_as": "flex sheet from a settled drop", "in_h3": False, "force_limit_n": 50.0, "impratio": 1.0,
         "obj": {"kind": "cloth", "crumpled": True, "footprint": None, "top": None}},
    {"id": "M3", "family": "media", "primitive": "pick_place", "target": "kitchen sponge 10 x 7 x 3 cm",
         "simulated_as": "flex box", "in_h3": False, "force_limit_n": 30.0,
         "obj": {"kind": "sponge", "size": (0.10, 0.07, 0.03), "footprint": ("rect", 0.05, 0.035), "top": 0.03}},
    {"id": "M4", "family": "media", "primitive": "pick_place", "target": "dish brush, 25 mm handle, 30 cm",
         "simulated_as": "capsule with a bristle head", "in_h3": False, "force_limit_n": 50.0,
         "obj": {"kind": "rigid", "shape": "brush", "r": 0.0125, "handle": 0.22, "head": (0.04, 0.06, 0.025),
              "mass": 0.060, "footprint": ("rect", 0.0125, 0.110), "top": 0.025, "far": (0.0, 0.15, 0.0)}},
]

FAMILIES = {"surface": {"S1", "S2", "S3", "S4"}, "instrument": {"I1", "I2", "I3", "I4"},
            "media": {"M1", "M2", "M3", "M4"}}
FAMILIES["h3"] = FAMILIES["surface"] | FAMILIES["instrument"]
FAMILIES["all"] = FAMILIES["h3"] | FAMILIES["media"]


@functools.lru_cache(maxsize=8)
def _load(platform_height_m: float, media_geom: str = "placeholder") -> tuple[Task, ...]:
    out = []
    for t in _TASKS:
        poses = tuple(TaskPose(k, YAWS_DEG[k], tuple(JITTER[t["id"]][k])) for k in range(5))
        task = Task(**t, poses=poses, platform_height_m=platform_height_m)
        if media_geom != "placeholder" and task.family != "surface":
            task = with_media_geometry(task, media_geom)
        out.append(task)
    return tuple(out)


def load_tasks(select: str | None = None, platform_height_m: float = 0.75) -> list[Task]:
    """All twelve pairs, or a family selector (`all`, `surface`, `instrument`, `media`, `h3`)
    or a comma list of pair ids. Instruments and media under `MEDIA_GEOMETRY`."""
    if MEDIA_GEOMETRY not in MEDIA_GEOMETRIES:
        raise ValueError(f"MEDIA_GEOMETRY must be one of {MEDIA_GEOMETRIES}")
    tasks = list(_load(float(platform_height_m), MEDIA_GEOMETRY))
    if select is None or select == "all":
        return tasks
    ids = FAMILIES.get(select) or {s.strip() for s in select.split(",")}
    unknown = ids - FAMILIES["all"]
    if unknown:
        raise KeyError(f"unknown task ids {sorted(unknown)}")
    return [t for t in tasks if t.id in ids]


def get_task(pair_id: str, platform_height_m: float = 0.75) -> Task:
    return next(t for t in load_tasks(platform_height_m=platform_height_m) if t.id == pair_id)


# ---------------------------------------------------------------- surfaces

def _rot_about(axis: np.ndarray, v: np.ndarray, ang: float) -> np.ndarray:
    axis = axis / np.linalg.norm(axis)
    return v * math.cos(ang) + np.cross(axis, v) * math.sin(ang) + axis * (axis @ v) * (1 - math.cos(ang))


def _tile_top(task: Task) -> float:
    """Top of the floor tile (tile, corner)."""
    g = geom(task)
    return task.table_top + g.get("thickness", g.get("tile_thickness", TILE_T))


def _bowl_base(task: Task) -> float:
    return task.table_top + geom(task)["base_z"]


def _pipe_axis_z(task: Task) -> float:
    g = geom(task)
    return task.table_top + g["bottom_height"] + g["radius"]


def _bowl_profile(g: dict) -> tuple[float, float]:
    """(flat base radius, wall arc radius); the wall arc must stay under 90 degrees."""
    rb, rw = g["flat_base_radius"], g["wall_radius"]
    if g["rim_radius"] - rb >= rw:
        raise ValueError("bowl twin: depth must not exceed rim radius - flat base radius")
    return rb, rw


def surface_frame(task: Task, u: float, v: float, shift=(0.0, 0.0)) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(point, outward unit normal, unit lane tangent) of the patch at (u, v), fixture shifted by
    `shift` (world xy)."""
    kind = task.obj["surface"]
    sx, sy = shift
    g = geom(task)
    if kind == "tile":
        return np.array([X0 + sx + v, sy + u, _tile_top(task)]), np.array([0.0, 0, 1]), np.array([0.0, 1, 0])
    if kind == "bowl":
        rb, rw = _bowl_profile(g)
        x, y = v, u
        if rb == 0.0:      # spherical cap (the placeholder)
            c = np.array([X0 + sx, sy, _bowl_base(task) + rw])
            r2 = min(x * x + y * y, (rw * 0.99) ** 2)
            p = np.array([c[0] + x, c[1] + y, c[2] - math.sqrt(rw**2 - r2)])
            n = (c - p) / rw
        else:              # flat base and a wall arc tangent to it
            r = math.hypot(x, y)
            zb = _bowl_base(task)
            if r <= rb:
                p, n = np.array([X0 + sx + x, sy + y, zb]), np.array([0.0, 0, 1])
            else:
                s = min(r - rb, rw * 0.99)
                cz = math.sqrt(rw * rw - s * s)
                p = np.array([X0 + sx + x, sy + y, zb + rw - cz])
                n = np.array([-s / rw * x / r, -s / rw * y / r, cz / rw])
        t = np.array([0.0, 1, 0]) - n * n[1]
        return p, n, t / np.linalg.norm(t)
    if kind == "pipe":
        cz, R = _pipe_axis_z(task), g["radius"]
        phi = v / R
        n = np.array([math.sin(phi), 0.0, math.cos(phi)])
        return np.array([X0 + sx, sy + u, cz]) + R * n, n, np.array([0.0, 1, 0])
    if kind == "corner":
        xw, zf = X0 + g["wall_dx"] + sx, _tile_top(task)
        p = np.array([xw + min(v, 0.0), sy + u, zf + max(v, 0.0)])
        w = float(np.clip((v + CORNER_BLEND) / (2 * CORNER_BLEND), 0, 1))
        n = (1 - w) * np.array([0.0, 0, 1]) + w * np.array([-1.0, 0, 0])
        return p, n / np.linalg.norm(n), np.array([0.0, 1, 0])
    raise KeyError(kind)


def uv_of(task: Task, pts: np.ndarray, shift=(0.0, 0.0)) -> np.ndarray:
    """Patch coordinates of world points on the (shifted) fixture."""
    pts = np.atleast_2d(pts)
    kind = task.obj["surface"]
    x, y, z = pts[:, 0] - shift[0], pts[:, 1] - shift[1], pts[:, 2]
    if kind in ("tile", "bowl"):
        return np.c_[y, x - X0]
    if kind == "pipe":
        cz = _pipe_axis_z(task)
        return np.c_[y, geom(task)["radius"] * np.arctan2(x - X0, z - cz)]
    if kind == "corner":
        xw, zf = X0 + geom(task)["wall_dx"], _tile_top(task)
        on_floor = z < zf + 0.004
        return np.c_[y, np.where(on_floor, x - xw, z - zf)]
    raise KeyError(kind)


def _rim_half(task: Task, v: float) -> float:
    """Half length of a bowl lane at v whose pad footprint stays inside the rim radius: the
    pad's far corner (|u| + y/2, |v| + x/2) on the rim circle (projected, as `uv_of`)."""
    px, py, _ = pad_dims(task)
    room = geom(task)["rim_radius"] ** 2 - (abs(v) + px / 2) ** 2
    return math.sqrt(room) - py / 2 if room > 0 else -1.0


def lanes(task: Task, clip_to_rim: bool | None = None) -> list[tuple[float, float, float]]:
    """Raster lanes (v, u_start, u_end), alternating direction, in the patch frame. On the bowl
    with `clip_to_rim` (default `CLIP_LANES_TO_RIM`) each lane also ends where the pad would
    cross the rim; a lane with no room is left out."""
    kind = task.obj["surface"]
    clip = CLIP_LANES_TO_RIM if clip_to_rim is None else clip_to_rim
    vs = [-0.04, -0.02, 0.0, 0.02, 0.04] if kind == "pipe" else [-0.08, -0.04, 0.0, 0.04, 0.08]
    out = []
    for v in vs:
        half = LANE_LEN / 2
        if kind == "bowl":
            half = math.sqrt(max(geom(task)["patch_radius"] ** 2 - v * v, 0.0))
            if clip:
                half = min(half, _rim_half(task, v))
                if half <= 0:
                    continue
        a, b = (-half, half) if len(out) % 2 == 0 else (half, -half)
        out.append((v, a, b))
    return out


def bowl_lane_report(task: Task, clip_to_rim: bool | None = None) -> dict:
    """S2 lanes and the patch cells the pad's footprint can sweep along them (cell centre under
    the pad at some point of a lane): lane half lengths, swept cells against the patch's cells,
    the largest radius any pad corner reaches, the rim radius."""
    px, py, _ = pad_dims(task)
    ls = lanes(task, clip_to_rim)
    cells, _ = patch_cells(task)
    swept = 0
    for cu, cv in cells:
        swept += any(abs(cv - v) <= px / 2 + 1e-9 and min(a, b) - py / 2 - 1e-9 <= cu <= max(a, b) + py / 2 + 1e-9
                     for v, a, b in ls)
    reach = max(math.hypot(max(abs(a), abs(b)) + py / 2, abs(v) + px / 2) for v, a, b in ls)
    return {"clip_to_rim": CLIP_LANES_TO_RIM if clip_to_rim is None else clip_to_rim,
            "lanes": [{"v_m": v, "half_m": round(abs(b - a) / 2, 4)} for v, a, b in ls],
            "patch_cells": len(cells), "swept_cells": int(swept), "pad_reach_m": round(reach, 4),
            "rim_radius_m": geom(task)["rim_radius"], "pad_dims_m": [px, py]}


def raster_uv(task: Task, speed: float = 0.05, dt: float = 0.001) -> np.ndarray:
    """(n, 2) samples of (u, v) at constant speed along the lanes and the lane changes."""
    wp = []
    for v, a, b in lanes(task):
        wp += [(a, v), (b, v)]
    wp = np.array(wp)
    out = [wp[:1]]
    for p, q in itertools.pairwise(wp):
        n = max(1, round(np.linalg.norm(q - p) / (speed * dt)))
        out.append(p + (q - p) * (np.arange(1, n + 1)[:, None] / n))
    return np.vstack(out)


def patch_cells(task: Task) -> tuple[np.ndarray, float]:
    """Cell centres (N, 2) in (u, v) and the cell size (2 cm)."""
    kind = task.obj["surface"]
    if kind == "pipe":
        half_arc = geom(task)["patch_half_arc"]
        us = np.arange(-0.10 + CELL_M / 2, 0.10, CELL_M)
        vs = np.arange(-half_arc + CELL_M / 2, half_arc, CELL_M)
    else:
        us = vs = np.arange(-0.10 + CELL_M / 2, 0.10, CELL_M)
    cells = np.array([(u, v) for u in us for v in vs])
    if kind == "bowl":
        cells = cells[np.hypot(cells[:, 0], cells[:, 1]) <= geom(task)["patch_radius"] + 1e-9]
    return cells, CELL_M


def _box(name, pos, size, quat=(1, 0, 0, 0), extra="", rgba=".8 .8 .8 1") -> str:
    return (f'<geom name="{name}" type="box" pos="{pos[0]:.6f} {pos[1]:.6f} {pos[2]:.6f}" '
            f'size="{size[0]:.6f} {size[1]:.6f} {size[2]:.6f}" quat="{" ".join(f"{q:.7f}" for q in quat)}" '
            f'{extra} rgba="{rgba}"/>')


def _quat_from_z(z: np.ndarray, x_hint=(1.0, 0.0, 0.0)) -> np.ndarray:
    z = z / np.linalg.norm(z)
    x_hint = np.asarray(x_hint, float)
    x = x_hint - z * (z @ x_hint)
    if np.linalg.norm(x) < 1e-6:
        x = np.array([0.0, 1, 0]) - z * z[1]
    x /= np.linalg.norm(x)
    R = np.c_[x, np.cross(z, x), z]
    import mujoco
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, R.ravel())
    return q


def _fixture_xml(task: Task, shift, cal) -> str:
    kind = task.obj["surface"]
    mu = media_param(cal, "surface_friction")
    ex = f'friction="{mu} 0.005 0.0001" {SOFT}'
    sx, sy = shift
    tt = task.table_top
    fg = geom(task)
    g = []
    if kind == "tile":
        t = fg["thickness"]
        g.append(_box("surface_tile", (X0 + sx, sy, tt + t / 2), (fg["side_x"] / 2, fg["side_y"] / 2, t / 2), extra=ex))
    elif kind == "bowl":
        g += _bowl_geoms(task, fg, shift, ex)
    elif kind == "pipe":
        R, ln, hb = fg["radius"], fg["length"], fg["bottom_height"]
        sup = fg["supports"]
        for k, (dx, dy, bx, by, bz) in enumerate(sup):
            name = "pipe_block" if len(sup) == 1 else f"pipe_block{k}"
            g.append(_box(name, (X0 + sx + dx, sy + dy, tt + bz / 2), (bx / 2, by / 2, bz / 2), rgba=".5 .5 .5 1"))
        cz = tt + hb + R
        g.append(f'<geom name="surface_pipe" type="cylinder" pos="{X0 + sx:.6f} {sy:.6f} {cz:.6f}" '
                 f'size="{R} {ln / 2}" quat="0.7071068 0.7071068 0 0" {ex} rgba=".9 .9 .9 1"/>')
    elif kind == "corner":
        t, side = fg["tile_thickness"], fg["tile_side"]
        xw, zf = X0 + fg["wall_dx"] + sx, tt + t
        g.append(_box("surface_floor", (xw - side / 2, sy, tt + t / 2), (side / 2, side / 2, t / 2), extra=ex))
        wall_z = tt + side / 2 if fg["wall_on_plate"] else zf + side / 2
        g.append(_box("surface_wall", (xw + t / 2, sy, wall_z), (t / 2, side / 2, side / 2), extra=ex))
        for k, (dx, dy, bx, by, bz) in enumerate(fg["holders"]):
            g.append(_box(f"surface_holder{k}", (xw + t + dx, sy + dy, tt + bz / 2), (bx / 2, by / 2, bz / 2),
                          extra=ex, rgba=".5 .5 .5 1"))
    return f'<body name="fixture">{"".join(g)}</body>'


BOWL_TILE_ARC_M = BOWL_RS * 0.08   # 14.4 mm, the placeholder's tile pitch along the wall


def _bowl_geoms(task: Task, fg: dict, shift, ex: str) -> list[str]:
    """The bowl as 5 mm boxes tangent to its inner surface (a concave mesh would collide as its
    convex hull). Placeholder (flat base 0): the spherical cap tiled at 0.08 rad, unchanged.
    Twin: a cylinder for the flat base, then rings of tiles along the wall arc at the same
    14.4 mm pitch."""
    sx, sy = shift
    rb, rw = _bowl_profile(fg)
    half_t = 0.0025
    g = []
    k = 0
    if rb == 0.0:
        c = np.array([X0 + sx, sy, _bowl_base(task) + rw])
        th_rim = math.asin(fg["rim_radius"] / rw)
        dth = 0.08
        rings = math.ceil(th_rim / dth)
        for i in range(rings + 1):
            th = i * dth
            n_phi = 1 if i == 0 else math.ceil(2 * math.pi * rw * math.sin(th) / (rw * dth))
            for j in range(n_phi):
                ph = 2 * math.pi * (j + 0.5 * (i % 2)) / n_phi
                dirv = np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), -math.cos(th)])
                pos = c + (rw + half_t) * dirv
                a_th = rw * dth / 2 * 1.15
                a_ph = (rw * dth / 2 if i == 0 else math.pi * rw * math.sin(th) / n_phi) * 1.15
                xh = np.array([math.cos(th) * math.cos(ph), math.cos(th) * math.sin(ph), math.sin(th)])
                q = _quat_from_z(-dirv, xh)
                g.append(_box(f"surface_bowl{k}", pos, (a_th, a_ph, half_t), q, extra=ex, rgba=".75 .75 .8 1"))
                k += 1
        return g
    zb = _bowl_base(task)
    dth = BOWL_TILE_ARC_M / rw
    a_th = rw * dth / 2 * 1.15
    th_rim = math.asin((fg["rim_radius"] - rb) / rw)
    g.append(f'<geom name="surface_bowl_base" type="cylinder" pos="{X0 + sx:.6f} {sy:.6f} {zb - half_t:.6f}" '
             f'size="{rb + a_th:.6f} {half_t}" {ex} rgba=".75 .75 .8 1"/>')
    for i in range(1, math.ceil(th_rim / dth) + 1):
        th = i * dth
        r_s = rb + rw * math.sin(th)
        n_phi = math.ceil(2 * math.pi * r_s / BOWL_TILE_ARC_M)
        for j in range(n_phi):
            ph = 2 * math.pi * (j + 0.5 * (i % 2)) / n_phi
            dirv = np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), -math.cos(th)])
            surf = np.array([X0 + sx + r_s * math.cos(ph), sy + r_s * math.sin(ph), zb + rw * (1 - math.cos(th))])
            pos = surf + half_t * dirv
            a_ph = math.pi * r_s / n_phi * 1.15
            xh = np.array([math.cos(th) * math.cos(ph), math.cos(th) * math.sin(ph), math.sin(th)])
            q = _quat_from_z(-dirv, xh)
            g.append(_box(f"surface_bowl{k}", pos, (a_th, a_ph, half_t), q, extra=ex, rgba=".75 .75 .8 1"))
            k += 1
    return g


# The folded cloth (spec 6.1: "a folded 20 x 20 cm microfibre cloth held by the gripper",
# simulated as "a compliant pad"): a 3D flex block lying loose on the tray. Its size is a
# protocol parameter (docs/research/2026-10-17-pad-size.md), proposed for prereg-v1:
# `PAD_FOLD` "eight" (folded three times: 50 x 100 mm, 8 layers; the 50 mm side along world x,
# across the raster lanes; the default since Francis's decision of 2026-10-17 14:34) or "four"
# (folded twice: 100 x 100 mm, 4 layers; fits no gripper in hand);
# "spike" is the 20 x 20 x 5 mm, 2 g pad of the Task 5 spike that the protocol used until
# 2026-10-17 (comparisons only). Thickness = layers x `CLOTH_LAYER_TH_M`; a folded pad weighs
# the whole cloth, `cloth_mass_kg` in params.yaml (300 g/m2 x 0.04 m2 = 12 g, source default);
# the spike pad keeps `pad_mass_kg` scaled by volume.
CLOTH_LAYER_TH_M = 0.0007   # m per microfibre layer: dispatch estimate 2026-10-17, not measured
PAD_FOLDS: dict[str, tuple[float, float, int | None]] = {   # (x side, y side, layers)
    "four": (0.100, 0.100, 4),
    "eight": (0.050, 0.100, 8),
    "spike": (0.020, 0.020, None),
}
PAD_SPIKE_TH = 0.005
PAD_FOLD = "eight"  # Francis, request thread 2026-10-17 14:34: "do (a) for now" (eight); "four" was his 12:35 choice before the fit numbers
PAD_VERT_R = 0.0005
# Collision grid: vertices every `PAD_ELEM_M` along the sides (at least 5 per side) and
# `PAD_GRID_Z` through the thickness; the spike pad keeps the Task 5 grid 5 x 5 x 3. The dof
# stays trilinear (8 nodes, Task 5 decision), so the vertex count sets the collision cost only.
PAD_ELEM_M = 0.010
PAD_GRID_Z = 2
PAD_DOF = "trilinear"
# Pad model (docs/research/2026-10-17-cloth-sheet.md), protocol parameter proposed for prereg-v1,
# open with Francis: "block" (default, unchanged): the 3D trilinear flex above, a compliant block
# with a flat top; "sheet": the folded cloth as one draping 2D flex (MuJoCo flexcomp grid, dim 2)
# of the folded size, the folded thickness as the vertex radius (the layers move as one; stacked
# layers would need self-collision and four to eight times the vertices), vertices every
# `PAD_SHEET_ELEM_M`, the Task 5 cloth settings (inextensible edges as equality constraints at the
# contact impedance, no bending stiffness, no self-collision), the same mass (the whole cloth) and
# friction as the block. A task carries its own choice in `obj["pad_model"]` (`with_pad_model`).
PAD_MODELS = ("block", "sheet")
PAD_MODEL = "block"
PAD_SHEET_ELEM_M = 0.010   # sheet vertex spacing: mesh study 2026-10-17 (10 against 5 mm)
# Sheet bending (docs/research/2026-10-20-sheet-convergence.md; comparisons only, default None:
# no bending, the 2026-10-17 sheet). A value is the flexural rigidity D of the folded pad in N m
# (moment per width per curvature); the XML gets MuJoCo's 2D flex bending (`elastic2d="bend"`,
# Poisson 0.3, thickness = the folded thickness) with the Young's modulus that gives this D on
# the sheet's grid: MuJoCo's discrete bending gives `SHEET_BEND_RATIO` x the plate value
# E t^3 / (12 (1 - nu^2)), measured on a cantilever strip under its own weight (small deflection,
# 50 mm overhang, `scripts/sheet_convergence.py bend-cal`), interpolated in the spacing.
# An elastic flex switches the scene to the `discrete` integrator (backend; MuJoCo 3.15 refuses
# flex elasticity under implicitfast).
PAD_SHEET_BEND_NM: float | None = None
SHEET_BEND_POISSON = 0.3
SHEET_BEND_RATIO = ((0.0025, 0.377), (0.005, 0.341), (0.00625, 0.325), (0.007143, 0.313),
                    (0.008333, 0.300), (0.010, 0.284), (0.0125, 0.259))   # (grid spacing m, D_eff / D_plate)
# Contact priority of the pad (docs/research/2026-10-16-wipe-slip-diagnosis.md): with 1 the pad's
# own friction, solref and solimp (the Task 5 flex contact values) govern its contacts. At 0,
# MuJoCo averages them with the gripper geoms' defaults (solref 0.02 s, solimp 0.9 0.95), the
# fingertips sink 2 to 4 mm into the 2 g pad and the squeeze pushes it out along the tool axis.
# `MEDIA_CONTACT_PRIORITY` applies the same rule to the cloth (M1, M2) and the sponge (M3).
PAD_CONTACT_PRIORITY = 1
MEDIA_CONTACT_PRIORITY = 1


def fold_dims(fold: str | None = None) -> tuple[float, float, float]:
    """(x side, y side, thickness) of a fold option (default `PAD_FOLD`)."""
    sx, sy, layers = PAD_FOLDS[fold or PAD_FOLD]
    th = PAD_SPIKE_TH if layers is None else layers * CLOTH_LAYER_TH_M
    return float(sx), float(sy), float(th)


def pad_dims(task: Task) -> tuple[float, float, float]:
    """(x side, y side, thickness) of the wipe pad: `task.obj["pad"]` when set (a size
    comparison), else the `PAD_FOLD` option."""
    dims = task.obj.get("pad")
    if dims is None:
        return fold_dims()
    if len(dims) == 2:
        return float(dims[0]), float(dims[0]), float(dims[1])
    return tuple(float(x) for x in dims)


def with_pad(task: Task, *dims: float) -> Task:
    """A copy of a surface pair with another pad, (side, th) or (x, y, th) (comparisons only)."""
    import dataclasses

    return dataclasses.replace(task, obj={**task.obj, "pad": tuple(dims)})


def apply_pad_options(tasks: list[Task], pad_fold: str | None = None, pad_model: str | None = None,
                      pad_elem: float | None = None) -> list[Task]:
    """The `--pad-fold`, `--pad-model` and `--pad-elem` options of `biogripper sim` and the arm
    commands applied to the surface pairs (None keeps `PAD_FOLD`, `PAD_MODEL`)."""
    ts = list(tasks)
    if pad_fold is not None:
        if pad_fold not in PAD_FOLDS:
            raise ValueError(f"--pad-fold must be one of {sorted(PAD_FOLDS)}")
        ts = [with_pad(t, *fold_dims(pad_fold)) if t.obj.get("kind") == "pad" else t for t in ts]
    if pad_model is not None:
        if pad_model not in PAD_MODELS:
            raise ValueError(f"--pad-model must be one of {list(PAD_MODELS)}")
        ts = [with_pad_model(t, pad_model, pad_elem) if t.obj.get("kind") == "pad" else t for t in ts]
    return ts


def with_pad_model(task: Task, model: str, elem_m: float | None = None) -> Task:
    """A copy of a surface pair with the pad model `model` ("block" or "sheet") and, for the
    sheet, a vertex spacing `elem_m` (default `PAD_SHEET_ELEM_M`)."""
    import dataclasses

    if model not in PAD_MODELS:
        raise ValueError(f"pad model must be one of {PAD_MODELS}")
    obj = {**task.obj, "pad_model": model}
    if elem_m is not None:
        obj["pad_elem_m"] = float(elem_m)
    return dataclasses.replace(task, obj=obj)


def pad_model(task: Task) -> str:
    """The pad model of a surface pair: `task.obj["pad_model"]` when set, else `PAD_MODEL`."""
    return task.obj.get("pad_model", PAD_MODEL)


def pad_sheet_elem(task: Task) -> float:
    return float(task.obj.get("pad_elem_m", PAD_SHEET_ELEM_M))


def pad_sheet_bend(task: Task) -> float | None:
    """Flexural rigidity of the sheet in N m (`obj["pad_bend_nm"]`, else `PAD_SHEET_BEND_NM`)."""
    v = task.obj.get("pad_bend_nm", PAD_SHEET_BEND_NM)
    return None if v is None else float(v)


def with_sheet_options(task: Task, **opts) -> Task:
    """A copy of a surface pair with sheet and protocol options in `task.obj` (comparisons
    only; they reach the worker processes with the task): `pad_bend_nm` (flexural rigidity, N m),
    `pad_grasp` (protocol grasp rule, e.g. {"rule": "press", "depth_m": 0.003}), `pad_held`
    (protocol held rule, "vertices" or "mass"), `sim_opt` (backend solver settings)."""
    import dataclasses

    allowed = {"pad_bend_nm", "pad_grasp", "pad_held", "sim_opt"}
    bad = set(opts) - allowed
    if bad:
        raise ValueError(f"sheet options must be among {sorted(allowed)}, not {sorted(bad)}")
    return dataclasses.replace(task, obj={**task.obj, **{k: v for k, v in opts.items() if v is not None}})


def sheet_bend_ratio(spacing_m: float) -> float:
    """D_eff / D_plate of MuJoCo's flex bending at a grid spacing (log-linear in the spacing,
    clamped at the ends of `SHEET_BEND_RATIO`)."""
    xs = np.log([x for x, _ in SHEET_BEND_RATIO])
    ys = [y for _, y in SHEET_BEND_RATIO]
    return float(np.interp(np.log(spacing_m), xs, ys))


def sheet_bend_young(bend_nm: float, th: float, spacing_m: float, nu: float = SHEET_BEND_POISSON) -> float:
    """Young's modulus for MuJoCo's bending so that the sheet's flexural rigidity is `bend_nm`."""
    return float(bend_nm * 12 * (1 - nu**2) / (th**3 * sheet_bend_ratio(spacing_m)))


def _is_spike(dims) -> bool:
    return bool(np.allclose(dims[:2], fold_dims("spike")[:2]))


def pad_mass(cal, dims: tuple[float, float, float]) -> float:
    """A folded pad weighs the whole cloth (`cloth_mass_kg`); the spike pad `pad_mass_kg`,
    scaled by volume."""
    if _is_spike(dims):
        spike = fold_dims("spike")
        return media_param(cal, "pad_mass_kg") * float(np.prod(dims)) / float(np.prod(spike))
    return media_param(cal, "cloth_mass_kg")


def pad_grid(dims: tuple[float, float, float]) -> tuple[int, int, int]:
    """Vertices along x, y and the thickness."""
    if _is_spike(dims):
        return 5, 5, 3
    return max(5, round(dims[0] / PAD_ELEM_M) + 1), max(5, round(dims[1] / PAD_ELEM_M) + 1), PAD_GRID_Z


def sheet_grid(dims: tuple[float, float, float], elem_m: float | None = None) -> tuple[int, int]:
    """Vertices of the sheet along x and y (at least 5 per side)."""
    e = PAD_SHEET_ELEM_M if elem_m is None else elem_m
    return max(5, round(dims[0] / e) + 1), max(5, round(dims[1] / e) + 1)


def pad_xml(center, normal, cal, lane_dir=(0.0, 1.0, 0.0), dims: tuple[float, float, float] | None = None,
            model: str | None = None, elem_m: float | None = None, bend_nm: float | None = None) -> str:
    """The pad centred at `center`, thickness along `normal`, its y side (`dims[1]`) along
    `lane_dir`. The flex grid's own x axis runs along `lane_dir` (as for the spike pad before
    2026-10-17, so its vertex order and results are unchanged), its y axis along normal x lane.
    `model` "block" (default `PAD_MODEL`) or "sheet" (one 2D flex, vertex radius = half the
    folded thickness, vertices every `elem_m`, flexural rigidity `bend_nm` N m or none)."""
    dims = fold_dims() if dims is None else tuple(dims)
    model = model or PAD_MODEL
    q = _quat_from_z(np.asarray(normal), np.asarray(lane_dir))
    qs = " ".join(f"{x:.7f}" for x in q)
    pos = f"{center[0]:.6f} {center[1]:.6f} {center[2]:.6f}"
    E, nu = media_param(cal, "pad_young_pa"), media_param(cal, "pad_poisson")
    mu = media_param(cal, "pad_friction")
    mass = pad_mass(cal, dims)
    contact = (f'<contact priority="{PAD_CONTACT_PRIORITY}" condim="3" friction="{mu} 0.005 0.0001" '
               f'selfcollide="none" {SOFT}/>')
    if model == "sheet":
        nx, ny = sheet_grid(dims, elem_m)
        if min(dims[1] / (ny - 1), dims[0] / (nx - 1)) <= dims[2]:
            raise ValueError(f"sheet vertex spacing must exceed the folded thickness {dims[2] * 1e3:.1f} mm "
                             "(MuJoCo: spacing larger than the vertex diameter)")
        bend = ""
        if bend_nm is not None and bend_nm > 0:
            e = min(dims[1] / (ny - 1), dims[0] / (nx - 1))
            bend = (f'<elasticity young="{sheet_bend_young(bend_nm, dims[2], e):.6g}" poisson="{SHEET_BEND_POISSON}" '
                    f'thickness="{dims[2]:.6f}" elastic2d="bend" damping="0"/>')
        return (f'<flexcomp name="pad" type="grid" dim="2" count="{ny} {nx} 1" '
                f'spacing="{dims[1] / (ny - 1):.6f} {dims[0] / (nx - 1):.6f} 0.01" pos="{pos}" quat="{qs}" '
                f'radius="{dims[2] / 2:.6f}" mass="{mass}" rgba=".9 .9 .3 1">'
                f'<edge equality="true" damping="0.001" {SOFT}/>{bend}{contact}</flexcomp>')
    if model != "block":
        raise ValueError(f"pad model must be one of {PAD_MODELS}")
    nx, ny, nz = pad_grid(dims)
    # grid axes: x along the lane (the pad's y side), y across it (the pad's x side)
    count = (ny, nx, nz)
    sp = (dims[1] / (ny - 1), dims[0] / (nx - 1), dims[2] / (nz - 1))
    return (f'<flexcomp name="pad" type="grid" dim="3" dof="{PAD_DOF}" count="{count[0]} {count[1]} {count[2]}" '
            f'spacing="{sp[0]:.6f} {sp[1]:.6f} {sp[2]:.6f}" pos="{pos}" '
            f'quat="{qs}" radius="{PAD_VERT_R}" mass="{mass}" rgba=".9 .9 .3 1">'
            f'<elasticity young="{E}" poisson="{nu}" damping="0.002"/>'
            f'{contact}'
            f'<edge equality="false"/></flexcomp>')


def pad_center_z(task: Task) -> float:
    """Height of the pad's flex centre over its bottom when it lies flat."""
    th = pad_dims(task)[2]
    return th / 2 + 0.0002 + (0.0 if pad_model(task) == "sheet" else PAD_VERT_R)


# ---------------------------------------------------------------- objects and media

# 11 x 11 vertices (2 cm): the spike's 21 x 21 grid costs 12.6 ms per step with contacts on the
# table (implicitfast, elliptic), 11 x 11 costs 1.4 ms; the cloth has no elasticity, so it needs
# no `discrete` integrator.
CLOTH_N, CLOTH_SIDE, CLOTH_R = 11, 0.20, 0.001


def cloth_dims(task: Task) -> tuple[float, int, float]:
    """(side, vertices per side, vertex radius) of the media cloth (M1, M2)."""
    return (float(task.obj.get("cloth_side", CLOTH_SIDE)), int(task.obj.get("cloth_n", CLOTH_N)),
            float(task.obj.get("cloth_r", CLOTH_R)))


def cloth_xml(task: Task, cal, z0: float | None = None) -> str:
    mu, mass = media_param(cal, "cloth_friction"), media_param(cal, "cloth_mass_kg")
    side, n, r = cloth_dims(task)
    z = task.table_top + r if z0 is None else z0
    sp = side / (n - 1)
    return (f'<flexcomp name="cloth" type="grid" dim="2" count="{n} {n} 1" spacing="{sp} {sp} 0.01" '
            f'pos="{X0} 0 {z:.6f}" radius="{r}" mass="{mass}" rgba=".3 .6 .9 1">'
            f'<edge equality="true" damping="0.001" {SOFT}/>'
            f'<contact priority="{media_priority(task)}" condim="3" friction="{mu} 0.005 0.0001" selfcollide="none" {SOFT}/></flexcomp>')


# Sponge (M3): a 3D flex box, `SPONGE_GRID` collision vertices (20 x 17.5 x 15 mm spacing on the
# 10 x 7 x 3 cm box), the Task 5 trilinear dof (8 nodes: the box deforms as one trilinear
# element, so the grid sets where it can touch, not how it can deform). `obj["sponge_grid"]` and
# `obj["sponge_dof"]` (quadratic: 27 nodes) are comparisons (docs/research/2026-10-20-media-models.md).
SPONGE_GRID = (6, 5, 3)
SPONGE_R = 0.001


def sponge_grid(task: Task) -> tuple[int, int, int]:
    return tuple(int(x) for x in task.obj.get("sponge_grid", SPONGE_GRID))


def _sponge_xml(task: Task, cal) -> str:
    sx, sy, sz = task.obj["size"]
    E, nu = media_param(cal, "sponge_young_pa"), media_param(cal, "sponge_poisson")
    mu, mass = media_param(cal, "sponge_friction"), media_param(cal, "sponge_mass_kg")
    nx, ny, nz = sponge_grid(task)
    dof = task.obj.get("sponge_dof", "trilinear")
    r = SPONGE_R
    c = (X0, 0.0, task.table_top + r + sz / 2)
    return (f'<flexcomp name="sponge" type="grid" dim="3" dof="{dof}" count="{nx} {ny} {nz}" '
            f'spacing="{sx / (nx - 1):.6f} {sy / (ny - 1):.6f} {sz / (nz - 1):.6f}" pos="{c[0]} {c[1]} {c[2]:.6f}" radius="{r}" '
            f'mass="{mass}" rgba=".95 .85 .2 1"><elasticity young="{E}" poisson="{nu}" damping="0.002"/>'
            f'<contact priority="{media_priority(task)}" condim="3" friction="{mu} 0.005 0.0001" selfcollide="none" {SOFT}/>'
            f'<edge equality="false"/></flexcomp>')


def media_vertex_area(task: Task) -> float | None:
    """Surface area per collision vertex of a flex medium or pad (m2), for the pressure contact
    threshold: grid cell of the cloth, mean face cell of the sponge, top cell of the pad (sheet
    or block). None for rigid objects."""
    kind = task.obj.get("kind")
    if kind == "cloth":
        side, n, _ = cloth_dims(task)
        return (side / (n - 1)) ** 2
    if kind == "sponge":
        (sx, sy, sz), (nx, ny, nz) = task.obj["size"], sponge_grid(task)
        a, b, c = sx / (nx - 1), sy / (ny - 1), sz / (nz - 1)
        return (a * b + a * c + b * c) / 3
    if kind == "pad":
        dims = pad_dims(task)
        if pad_model(task) == "sheet":
            nx, ny = sheet_grid(dims, pad_sheet_elem(task))
        else:
            nx, ny, _ = pad_grid(dims)
        return (dims[0] / (nx - 1)) * (dims[1] / (ny - 1))
    return None


def _rigid_xml(task: Task, cal, shift=(0.0, 0.0)) -> str:
    o = task.obj
    x0, y0 = X0 + shift[0], shift[1]
    mu = media_param(cal, "object_friction")
    fr = f'friction="{mu} 0.005 0.0001"'
    tt = task.table_top
    if o["shape"] == "cylinder":
        return (f'<body name="target" pos="{x0:.6f} {y0:.6f} {tt + o["h"] / 2:.6f}"><freejoint name="target_free"/>'
                f'<geom name="target_geom" type="cylinder" size="{o["r"]} {o["h"] / 2}" mass="{o["mass"]}" {fr} '
                f'rgba=".9 .5 .5 1"/></body>')
    if o["shape"] == "blade":
        w, ln, t = o["size"]
        sh = o["support_h"]
        ssx, ssy = o.get("support_size", (0.04, 0.02))
        sup_y = o.get("support_y", 0.08)
        sup = "".join(_box(f"support{k}", (x0, y0 + s * sup_y, tt + sh / 2), (ssx / 2, ssy / 2, sh / 2),
                           rgba=".4 .4 .4 1") for k, s in enumerate((-1, 1)))
        return (f'<body name="supports">{sup}</body>'
                f'<body name="target" pos="{x0:.6f} {y0:.6f} {tt + sh + t / 2:.6f}"><freejoint name="target_free"/>'
                f'<geom name="target_geom" type="box" size="{w / 2} {ln / 2} {t / 2}" mass="{o["mass"]}" {fr} '
                f'rgba=".8 .8 .85 1"/></body>')
    if o["shape"] == "brush":
        r, hl = o["r"], o["handle"]
        hx, hy, hz = o["head"]
        m_h = o["mass"] * 0.6
        # handle centred on the work centre along y, head at +y
        return (f'<body name="target" pos="{x0:.6f} {y0:.6f} {tt + r:.6f}"><freejoint name="target_free"/>'
                f'<geom name="target_geom" type="capsule" fromto="0 {-hl / 2} 0 0 {hl / 2} 0" size="{r}" '
                f'mass="{m_h}" {fr} rgba=".6 .3 .1 1"/>'
                f'<geom name="target_head" type="box" pos="0 {hl / 2 + hy / 2} {hz / 2 - r:.6f}" '
                f'size="{hx / 2} {hy / 2} {hz / 2}" mass="{o["mass"] - m_h}" {fr} rgba=".9 .9 .9 1"/></body>')
    raise KeyError(o["shape"])


def table_xml(task: Task, cal) -> str:
    mu = media_param(cal, "surface_friction")
    tt = task.table_top
    return (f'<geom name="table" type="box" pos="{(TABLE_X[0] + TABLE_X[1]) / 2} 0 {tt / 2:.6f}" '
            f'size="{(TABLE_X[1] - TABLE_X[0]) / 2} {TABLE_Y} {tt / 2:.6f}" friction="{mu} 0.005 0.0001" '
            f'{SOFT} rgba=".7 .65 .55 1"/>')


def fixture_shift(task: Task, pose: TaskPose) -> tuple[float, float]:
    return tuple(pose.jitter_m) if task.family == "surface" else (0.0, 0.0)


def object_shift(task: Task, pose: TaskPose) -> tuple[float, float]:
    """Instruments: the pose jitter moves the object (and its supports); the policy re-centres
    the hand on the object's actual pose. Media: the jitter is the hand's offset instead."""
    return tuple(pose.jitter_m) if task.family == "instrument" else (0.0, 0.0)


def pad_spawn_point(task: Task) -> np.ndarray:
    """Pad bottom centre at the start of a wipe: above the tray place (`PAD_START` "hand"), or
    on it ("tray")."""
    if PAD_START == "tray":
        return pad_tray_point(task)
    return pad_tray_point(task) + np.array([0.0, 0.0, PAD_SPAWN_Z_M])


def scene_xml(task: Task, pose: TaskPose, cal=None) -> str:
    """Worldbody XML for one (pair, pose): table, fixture and the target or medium."""
    parts = [table_xml(task, cal)]
    kind = task.obj["kind"]
    if kind == "pad":
        parts.append(_fixture_xml(task, fixture_shift(task, pose), cal))
        p = pad_spawn_point(task)      # the wipe starts with the pad in the grasp
        dims = pad_dims(task)
        parts.append(pad_xml(p + np.array([0.0, 0.0, pad_center_z(task)]), (0.0, 0.0, 1.0), cal,
                             dims=dims, model=pad_model(task), elem_m=pad_sheet_elem(task),
                             bend_nm=pad_sheet_bend(task) if pad_model(task) == "sheet" else None))
    elif kind == "rigid":
        parts.append(_rigid_xml(task, cal, object_shift(task, pose)))
    elif kind == "cloth":
        parts.append(cloth_xml(task, cal))
    elif kind == "sponge":
        parts.append(_sponge_xml(task, cal))
    return "\n".join(parts)


def object_top(task: Task) -> float:
    """Height of the object's top above the table (crumpled cloth: from the settled state)."""
    top = task.obj.get("top")
    if top is not None:
        return float(top)
    return float(crumpled_cloth(task.platform_height_m, 0, task)[:, 2].max() - task.table_top + cloth_dims(task)[2])


# ---------------------------------------------------------------- crumpled cloth (M2)

CACHE = pathlib.Path(__file__).resolve().parents[2] / "build/sim_cache"


def crumpled_cloth(platform_height_m: float, pose_idx: int, task: Task | None = None) -> np.ndarray:
    """Vertex positions (n^2, 3) of the cloth after a drop: the sheet hangs vertically with
    its lower edge 10 cm and its upper edge 30 cm above the table, gets a seeded sideways
    velocity, falls and settles for 1.5 s. Independent of the design; cached in
    `build/sim_cache/` (git-ignored). Pose k uses seed 3000 + k. `task` (an M2 task) carries the
    cloth's geometry and contact options (default: the M2 of `load_tasks`)."""
    import mujoco

    if task is None:
        task = get_task("M2", platform_height_m)
    side, n, r = cloth_dims(task)
    # the drop has only cloth-on-table contacts; both sides carry `SOFT`, and while
    # `cloth_friction` equals `surface_friction` (0.6 each, source default) the media priority
    # does not change them, so the key carries the geometry only. The key does not carry the
    # params.yaml values either: after a fit of the cloth or table friction, clear the cache.
    tag = "" if (side, n, r) == (CLOTH_SIDE, CLOTH_N, CLOTH_R) else f"_s{side:.3f}_n{n}_r{r * 1e3:.2f}"
    path = CACHE / f"m2_cloth_h{platform_height_m:.3f}_p{pose_idx}{tag}.npy"
    if path.exists():
        return np.load(path)
    from biogripper.compiler.mjcf.calibration import CalibParams

    cal = CalibParams.load()
    xml = (f'<mujoco><option timestep="0.001" integrator="implicitfast" cone="elliptic"/><worldbody>'
           f'{table_xml(task, cal)}{cloth_xml(task, cal, z0=0.0)}</worldbody></mujoco>')
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    f = 0
    vadr, vnum = m.flex_vertadr[f], m.flex_vertnum[f]
    bodies = m.flex_vertbodyid[vadr:vadr + vnum]
    rng = np.random.default_rng(3000 + pose_idx)
    mujoco.mj_forward(m, d)
    xy = d.flexvert_xpos[vadr:vadr + vnum].copy()
    tilt = rng.uniform(-0.4, 0.4)
    for k, b in enumerate(bodies):
        j = m.body_jntadr[b]
        qa = m.jnt_qposadr[j]
        x_rel, y_rel = xy[k, 0] - X0, xy[k, 1]
        # sheet hangs in the plane x = X0 + tilt (z - zc), y kept, its x extent mapped to height
        z = task.table_top + 0.20 + x_rel
        target = np.array([X0 + tilt * x_rel, y_rel, z])
        body_pos0 = m.body_pos[b]
        d.qpos[qa:qa + 3] = target - body_pos0
        d.qvel[m.jnt_dofadr[j]:m.jnt_dofadr[j] + 3] = [rng.normal(0, 0.3), rng.normal(0, 0.3), 0.0]
    for _ in range(1500):
        mujoco.mj_step(m, d)
    out = d.flexvert_xpos[vadr:vadr + vnum].copy()
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{np.random.randint(1 << 30)}.tmp.npy")
    np.save(tmp, out)
    tmp.replace(path)
    return out


# ---------------------------------------------------------------- approach poses

def pad_tray_point(task: Task) -> np.ndarray:
    """Where the pad lies before a wipe: flat on the table beside the fixtures."""
    return np.array([PAD_TRAY_XY[0], PAD_TRAY_XY[1], task.table_top])


def grasp_point(task: Task, pose: TaskPose) -> tuple[np.ndarray, np.ndarray]:
    """World point the approach aims at (TCP at the fingertips) and the approach axis (tool z).
    Surfaces: the raster start on the actual (shifted) patch, where the pad meets the surface."""
    if task.family == "surface":
        v, a, _ = lanes(task)[0]
        p, n, _ = surface_frame(task, a, v, fixture_shift(task, pose))
        return p, -n
    jx, jy = pose.jitter_m          # instruments: the object moved and the hand re-centres on it
    top = task.obj.get("top")
    top = 0.02 if top is None else top
    return np.array([X0 + jx, jy, task.table_top + top]), np.array([0.0, 0, -1])


def poses(pair_id: str, platform_height_m: float = 0.75, geometry: str | None = None) -> list[tuple[tuple, tuple]]:
    """The five approach poses of a pair as (TCP position, approach axis) in the world frame,
    the format of `grammar.validate.reach_errors`; `geometry` "placeholder" or "twin" (default
    `FIXTURE_GEOMETRY`)."""
    t = get_task(pair_id, platform_height_m)
    if geometry is not None:
        t = with_fixture_geometry(t, geometry)
    out = []
    for p in t.poses:
        pos, ax = grasp_point(t, p)
        out.append((tuple(float(x) for x in pos), tuple(float(x) for x in ax)))
    return out


def all_poses(platform_height_m: float = 0.75, geometry: str | None = None) -> dict[str, list]:
    return {t.id: poses(t.id, platform_height_m, geometry) for t in load_tasks(platform_height_m=platform_height_m)}
