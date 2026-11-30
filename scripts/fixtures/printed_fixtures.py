"""First-cut STLs of the printed fixtures (plan Task 19; hardware/fixtures/procurement.md), for a
quick slice estimate of grams and minutes. Dimensions from hardware/fixtures/fixtures.yaml; these
are fixture envelopes, not brick templates, and the cad-engineer details them (fillets, inserts,
the bowl ring's seat from the measured bowl) before anything is printed.

    uv run python scripts/fixtures/printed_fixtures.py build/fixtures
"""

from __future__ import annotations

import pathlib
import sys

from build123d import Align, Box, Cone, Cylinder, Location, Pos, export_stl

PIN_D = 8.2   # mm, hole for the 8 mm locating pins


def tile_corner_stop():
    """L-shaped stop, 40 x 40 mm legs, 10 mm wide, 5 mm high (under the 8 mm tile top)."""
    s = Box(40, 10, 5, align=(Align.MIN, Align.MIN, Align.MIN)) + Box(10, 40, 5, align=(Align.MIN, Align.MIN, Align.MIN))
    s -= Pos(25, 5, 0) * Cylinder(2.2, 5, align=(Align.CENTER, Align.CENTER, Align.MIN))    # M4 screw
    return s


def pipe_cradle():
    """Base bar 300 x 60 x 6 mm with two saddles 60 x 40 mm at y = +-130 mm; the cradle face
    R 31.5 mm reaches 45 degrees from the bottom; the pipe bottom 30 mm over the plate."""
    r, bottom = 31.5, 30.0
    cheek = r * (1 - 0.7071)
    part = Box(60, 300, 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for y in (-130, 130):
        part += Pos(0, y, 0) * Box(60, 40, bottom + cheek, align=(Align.CENTER, Align.CENTER, Align.MIN))
    axis = Location((0, 0, bottom + r), (90, 0, 0))
    part -= axis * Cylinder(r + 0.2, 300)
    for y in (-50, 50):
        part -= Pos(0, y, 0) * Cylinder(PIN_D / 2, 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return part


def corner_holder():
    """L-holder behind the wall tile: base leg 120 x 60 x 6 mm, upright 6 x 60 x 120 mm, a
    6 mm gusset."""
    part = Box(120, 60, 6, align=(Align.MIN, Align.CENTER, Align.MIN))
    part += Box(6, 60, 120, align=(Align.MIN, Align.CENTER, Align.MIN))
    gusset = Box(80, 6, 80, align=(Align.MIN, Align.CENTER, Align.MIN))
    gusset -= Location((80, 0, 80), (0, 45, 0)) * Box(120, 10, 120)
    part += gusset
    part -= Pos(90, 0, 0) * Cylinder(PIN_D / 2, 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return part


def bowl_ring():
    """Cradle ring OD 200 mm, 12 mm high, conical seat 150 mm at the bottom to 180 mm at the top
    (to be fitted to the measured bowl)."""
    ring = Cylinder(100, 12, align=(Align.CENTER, Align.CENTER, Align.MIN))
    ring -= Cone(75, 90, 12, align=(Align.CENTER, Align.CENTER, Align.MIN))
    tabs = Box(20, 120, 4, align=(Align.CENTER, Align.CENTER, Align.MIN))
    tabs -= Cylinder(80, 4, align=(Align.CENTER, Align.CENTER, Align.MIN))
    ring += tabs
    for y in (-55, 55):
        ring -= Pos(0, y, 0) * Cylinder(PIN_D / 2, 12, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return ring


def stencil(nx, ny, thick=1.0, margin=10.0, pitch=20.0, hole=5.0):
    """Flat dot stencil: nx x ny holes of 5 mm at 20 mm, 10 mm margin."""
    w, h = (nx - 1) * pitch + 2 * margin + pitch, (ny - 1) * pitch + 2 * margin + pitch
    plate = Box(w, h, thick)
    for i in range(nx):
        for j in range(ny):
            plate -= Pos((i - (nx - 1) / 2) * pitch, (j - (ny - 1) / 2) * pitch, 0) * Cylinder(hole / 2, thick)
    return plate


def spatula_support():
    """Support block 40 x 20 x 30 mm (tasks.py support boxes) with a pin hole."""
    b = Box(40, 20, 30, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b -= Cylinder(PIN_D / 2, 10, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return b


def brush_holder():
    """Brush-station holder: 80 x 60 x 40 mm block with a 45 x 65 mm pocket for the brush head and
    a slot for the height screw."""
    b = Box(80, 60, 40, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b -= Pos(0, 0, 10) * Box(45, 65, 30, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b -= Pos(0, 0, 0) * Cylinder(2.2, 10, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return b


PARTS = {
    "P1_tile_corner_stop": (tile_corner_stop, "pla"),
    "P2_pipe_cradle": (pipe_cradle, "pla"),
    "P3_corner_holder": (corner_holder, "pla"),
    "P4_bowl_ring": (bowl_ring, "pla"),
    "P5_stencil_tile_10x10": (lambda: stencil(10, 10), "pla"),
    "P7_stencil_pipe_10x5_tpu": (lambda: stencil(10, 5, thick=0.8), "tpu95a"),
    "P8_stencil_corner_10x5": (lambda: stencil(10, 5), "pla"),
    "P9_spatula_support": (spatula_support, "pla"),
    "P10_brush_holder": (brush_holder, "pla"),
}


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "build/fixtures")
    out.mkdir(parents=True, exist_ok=True)
    for name, (fn, mat) in PARTS.items():
        part = fn()
        path = out / f"{name}.stl"
        export_stl(part, str(path))
        print(name, mat, f"{part.volume / 1000:.1f} cm3", path)
