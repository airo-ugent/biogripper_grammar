"""Palm root-pocket overlap on the real footprints (docs/decisions/2026-10-20-palm-fit.md).

Two fingers face each other radially: overlap when spacing / 2 < root depth / 2 + 0.5 mm.
Three fingers meet with their inner corners on the 60 degree bisector. The yaw (`angle_deg`)
turns every footprint about its own centre.
"""

import math

import pytest

from biogripper.compiler.cad.hub import (
    ROOT_GAP_MM,
    PalmCAD,
    min_spacing,
    polygon_gap,
    root_footprints,
    root_gap,
)

CAD = PalmCAD()
OVERLAP = "neighbouring root pockets overlap"


def palm(n, spacing, rd=20.0, rw=18.0, yaw=0.0, D=90.0):
    return {"finger_count": n, "spacing_mm": spacing, "root_depth_mm": rd,
            "root_width_mm": rw, "angle_deg": yaw, "diameter_mm": D}


def overlaps(p) -> bool:
    return any(OVERLAP in m for m in CAD.check(p))


def test_polygon_gap_of_two_squares():
    a = [(0, 0), (1, 0), (1, 1), (0, 1)]
    b = [(x + 3, y) for x, y in a]
    assert polygon_gap(a, b) == pytest.approx(2.0)
    assert polygon_gap(a, [(x + 0.5, y) for x, y in a]) == 0.0


@pytest.mark.parametrize("rd", [20.0, 24.5, 30.0])
def test_two_fingers_overlap_radially(rd):
    # the documented numbers: overlap when spacing / 2 < rd / 2 + 0.5 mm, whatever the width;
    # the old tangential test passed every one of these at spacing > rw + 1
    edge = rd + ROOT_GAP_MM
    assert overlaps(palm(2, edge - 0.1, rd=rd))
    assert not overlaps(palm(2, edge + 0.1, rd=rd))
    assert min_spacing(2, rd, 18.0) == pytest.approx(edge, abs=0.015)
    # a 20 mm deep pair at 20 mm spacing (old test: 10 >= 9.5, pass) touches face to face
    assert overlaps(palm(2, 20.0, rd=20.0))


def test_three_fingers_meet_on_the_bisector():
    rd, rw = 20.0, 18.0
    edge = math.sqrt(3) * (rd / 2 + (rw / 2 * 0.5 + ROOT_GAP_MM / 2) / math.sin(math.pi / 3))
    assert edge == pytest.approx(27.32, abs=0.01)
    assert overlaps(palm(3, edge - 0.1))
    assert not overlaps(palm(3, edge + 0.1))
    assert min_spacing(3, rd, rw) == pytest.approx(edge, abs=0.015)
    # the old test (rc sin 60 >= rw / 2 + 0.5, spacing >= 19) passed 19 to 27.3 mm
    assert overlaps(palm(3, 20.0))


def test_yaw_changes_the_spacing_needed():
    for n in (2, 3):
        s0 = min_spacing(n, 20.0, 18.0, 0.0)
        s30 = min_spacing(n, 20.0, 18.0, 30.0)
        assert s0 != pytest.approx(s30, abs=0.5)
        assert overlaps(palm(n, s30 - 0.1, yaw=30.0))
        assert not overlaps(palm(n, s30 + 0.1, yaw=30.0))
    # two fingers at 30 degrees stay parallel (point-symmetric); they separate along their
    # turned radial axis once spacing cos 30 >= rd + gap
    assert min_spacing(2, 20.0, 18.0, 30.0) == pytest.approx(21.0 / math.cos(math.radians(30)),
                                                             abs=0.015)


def test_footprints_follow_the_build():
    # the footprint corners are the pocket corners less the 0.3 mm clearance
    fp = root_footprints(2, 40.0, 20.0, 18.0)
    xs = sorted({round(x, 6) for x, _ in fp[0]})
    ys = sorted({round(y, 6) for _, y in fp[0]})
    assert xs == [-9.0, 9.0] and ys == [10.0, 30.0]          # finger 0 at 90 degrees, on +Y
    assert root_gap(2, 40.0, 20.0, 18.0) == pytest.approx(20.0)


def test_message_names_the_spacing_needed():
    msg = next(m for m in CAD.check(palm(3, 20.0)) if OVERLAP in m)
    assert "need spacing >= 27.33 mm" in msg
