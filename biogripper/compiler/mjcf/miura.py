"""`pad_miura` in MJCF and on the tips bench (docs/decisions/2026-10-21-pad-miura-bench.md).

Two models, chosen by `MIURA_MODEL` (build_mjcf `miura_model=`, bench.yaml `tips.miura.model`):

- `box` (default): the tip is one box with friction, as every other pad: `length_mm` along the
  finger, the section of the last segment (bench: bench.yaml `width_mm` x `height_mm`) across it;
  friction params.yaml `pad_friction.pad_miura` (0.6, `source: default`, pad_plain's value: the
  source card reports no force or friction). The panels, hinges and relief are inside the box.
- `panels` (off by default; for the coupon's hinge stiffness): the face as rows of rigid panel
  boxes (`panel_t_mm` thick, the panel material) along the finger, joined by hinges about the
  axis across the finger on the crease lines. The row nearest the middle of the tip is bonded to
  the tip body, the others chain outward from it (a tree, no closed loop). Hinge stiffness per
  crease (`hinge_nmm`): the exposed TPU strip `hinge_mm` long, `hinge_t_mm` thick and the face
  width wide bending as a beam, k = factor x E W t^3 / (12 l) (N mm/rad), E of TPU 95A and
  `factor` from params.yaml `pad_miura_hinge_law` (1.0, `source: default`; the fold coupon fits
  it). The crease is taken straight across the face: a zigzag crease is longer by 1 / sin of its
  angle, which the fitted factor absorbs. Stops (`fold_stops`, `hinge_range`): from flat (the
  rest state, printed flat) a row turns up to FOLD_RANGE_DEG away from the backing (the face
  curls around a convex object) and not into it (the backing stops it), until the template
  names its own `stop_concave_deg` and `stop_convex_deg`.

Row layout: `PadMiuraCAD.geometry(p)["rows"]` when the template provides it (a list of
(x_start, x_end) in mm along the tip, centred, +x distal, as `PadMicrospineCAD.geometry`), else
the stand-in rule here: rows `panel_mm` long separated by `hinge_mm` gaps, as many as fit in
`length_mm`, laid from the distal end (the face reaches the tip end; the left-over length is at
the pin2 mount). Fewer than two rows has no fold (`rows_ok`).
"""

from __future__ import annotations

import math

MIURA_MODELS = ("box", "panels")
MIURA_MODEL = "box"
FOLD_RANGE_DEG = 60.0


def face_mm(p: dict) -> float:
    """Thickness of the face (TPU hinge sheet + panels + relief), mm."""
    return float(p.get("hinge_t_mm", 0.6)) + float(p.get("panel_t_mm", 2.4)) + float(p.get("relief_mm", 0.4))


def template_rows(p: dict) -> list[tuple[float, float]] | None:
    """`PadMiuraCAD.geometry(p)["rows"]` as (x_start, x_end) pairs, or None when the template
    does not exist, has no such query, cannot build `p`, or gives rows in another form."""
    from biogripper.compiler.cad import tips

    cad = getattr(tips, "PadMiuraCAD", None)
    if cad is None or not hasattr(cad, "geometry"):
        return None
    try:
        g = cad().geometry(dict(p))
        rs = g.get("rows") if isinstance(g, dict) else None
        out = [(float(a), float(b)) for a, b in rs]
    except (TypeError, ValueError, KeyError, AttributeError):
        return None
    L = float(p.get("length_mm", 36.0))
    if out and min(a for a, _ in out) >= -1e-9 and max(b for _, b in out) > L / 2 + 1e-6:
        out = [(a - L / 2, b - L / 2) for a, b in out]   # given from the proximal face: centre them
    return out or None


def rows_source(p: dict) -> str:
    """"template" when `template_rows` gives the rows, else "stand-in"."""
    return "template" if template_rows(p) is not None else "stand-in"


def rows(p: dict) -> list[tuple[float, float]]:
    """Panel rows (x_start, x_end) in mm, centred on the tip, +x distal: the template's, else the
    stand-in rule (module docstring)."""
    t = template_rows(p)
    if t is not None:
        return t
    L = float(p.get("length_mm", 36.0))
    a, h = float(p.get("panel_mm", 12.0)), float(p.get("hinge_mm", 1.2))
    n = max(0, math.floor((L + h) / (a + h) + 1e-9))
    if n == 0:
        return []
    # from the distal end (the face reaches the tip end, the left-over length is at the pin2 mount)
    return [(L / 2 - (n - k) * (a + h) + h, L / 2 - (n - k) * (a + h) + h + a) for k in range(n)]


def fold_stops(p: dict) -> tuple[float, float]:
    """(concave, convex) fold stops in degrees from flat. Concave: the face curls toward the object
    (it wraps a convex one such as the pipe), each row turning away from the backing; convex: the
    rows turning into the backing, which stops them in the flat-printed face on its body (0).
    `PadMiuraCAD.geometry(p)` `stop_concave_deg` and `stop_convex_deg` when the template gives
    them, else (FOLD_RANGE_DEG, 0)."""
    from biogripper.compiler.cad import tips

    cad = getattr(tips, "PadMiuraCAD", None)
    if cad is not None and hasattr(cad, "geometry"):
        try:
            g = cad().geometry(dict(p))
            return float(g["stop_concave_deg"]), float(g["stop_convex_deg"])
        except (TypeError, ValueError, KeyError, AttributeError):
            pass
    return FOLD_RANGE_DEG, 0.0


def hinge_range(k: int, anchor: int, stops: tuple[float, float]) -> tuple[float, float]:
    """Joint range (rad) of row k's crease hinge about +y in the pad frame (+x distal, face
    normal -z) or the MJCF tip frame (+z distal, face normal +x): a positive angle turns a row
    distal of the anchor away from the backing (concave) and a proximal row into it (convex)."""
    cc, cv = (math.radians(s) for s in stops)
    return (-cv, cc) if k > anchor else (-cc, cv)


def rows_ok(rs: list[tuple[float, float]]) -> bool:
    return len(rs) >= 2


def anchor_row(rs: list[tuple[float, float]]) -> int:
    """Index of the row bonded to the tip body: the one whose centre is nearest the middle."""
    return min(range(len(rs)), key=lambda k: (abs((rs[k][0] + rs[k][1]) / 2), k))


def hinge_nmm(p: dict, width_mm: float, E_mpa: float, factor: float = 1.0) -> float:
    """Bending stiffness of one crease, N mm/rad: factor x E W t^3 / (12 l)."""
    t, l = float(p.get("hinge_t_mm", 0.6)), float(p.get("hinge_mm", 1.2))
    return factor * E_mpa * width_mm * t ** 3 / (12.0 * l)


def hinge_factor(cal) -> float:
    law = (cal.data.get("pad_miura_hinge_law") or {}) if hasattr(cal, "data") else {}
    f = law.get("factor")
    if isinstance(f, dict):
        return float(f.get("value", 1.0))
    return 1.0 if f is None else float(f)


def chain(rs: list[tuple[float, float]]) -> list[tuple[int, int | None, float]]:
    """(row, parent row or None for the anchor, crease x in mm) in build order: the anchor,
    then outward. The crease sits in the middle of the gap between a row and its parent."""
    a = anchor_row(rs)
    out: list[tuple[int, int | None, float]] = [(a, None, 0.0)]
    for k in range(a + 1, len(rs)):
        out.append((k, k - 1, (rs[k - 1][1] + rs[k][0]) / 2))
    for k in range(a - 1, -1, -1):
        out.append((k, k + 1, (rs[k][1] + rs[k + 1][0]) / 2))
    return out
