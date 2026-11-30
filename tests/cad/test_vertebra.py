import pytest

from biogripper.compiler.cad.vertebra import VertebraCAD

P = {"pitch_mm": 10.0, "height_mm": 20.0, "width_mm": 18.0, "wedge_deg": 60, "joint": "round",
         "wall_mm": 1.2, "infill_pct": 15, "material": "tpu95a", "channel_mm": 1.5}


def _size(part):
    bb = part.bounding_box()
    return bb.size.X, bb.size.Y, bb.size.Z


def test_vertebra_bbox_and_cuts():
    part = VertebraCAD().build(P)
    x, y, z = _size(part)
    assert abs(x - 10.0) < 0.3 and abs(y - 18.0) < 0.3 and abs(z - 20.0) < 0.3
    assert part.volume < 10 * 18 * 20 * 0.95      # wedge, pin holes and channel removed material
    assert part.is_valid                          # a property in build123d 0.11


def test_lock_boss_protrudes_in_x_only():
    part = VertebraCAD().build({**P, "joint": "half_round_lock"})
    x, y, z = _size(part)
    assert x > 10.3 and abs(y - 18.0) < 0.3 and abs(z - 20.0) < 0.3


@pytest.mark.parametrize("joint", ["round", "rectangular", "full_width", "half_round_lock"])
def test_every_joint_is_one_valid_solid(joint):
    part = VertebraCAD().build({**P, "joint": joint})
    assert part.is_valid and len(part.solids()) == 1


def test_contact_band_orders_volume():
    vol = {j: VertebraCAD().build({**P, "joint": j}).volume
           for j in ["round", "rectangular", "full_width"]}
    assert vol["round"] < vol["rectangular"] < vol["full_width"]


def test_lock_halves_split_boss_and_recess():
    v = VertebraCAD()
    plain = v.build(P).volume
    boss = v.build({**P, "lock_out": True})
    recess = v.build({**P, "lock_in": True})
    assert _size(boss)[0] > 10.3 and boss.volume > plain
    assert abs(_size(recess)[0] - 10.0) < 0.3 and recess.volume < plain


@pytest.mark.parametrize("pitch,height,width", [(3.0, 6.0, 6.0), (16.0, 30.0, 25.0),
                                                (9.1, 7.5, 6.4), (15.0, 14.7, 11.2)])
def test_range_corners_build(pitch, height, width):
    p = {**P, "pitch_mm": pitch, "height_mm": height, "width_mm": width}
    for joint in ["round", "half_round_lock"]:
        part = VertebraCAD().build({**p, "joint": joint})
        x, y, z = _size(part)
        assert part.is_valid and len(part.solids()) == 1
        assert abs(y - width) < 0.3 and abs(z - height) < 0.3 and x > pitch - 0.3


def test_channel_ports_line_up_across_a_taper():
    v = VertebraCAD()
    a = {**P, "pitch_mm": 12.0, "height_mm": 20.0}
    b = {**P, "pitch_mm": 10.0, "height_mm": 16.0}
    out_a = v.channel_ports(a)[1]["point"]
    in_b = v.channel_ports(b)[0]["point"]
    in_b = [in_b[0] + 12.0, in_b[1], in_b[2]]          # b follows a along the chain
    assert max(abs(p - q) for p, q in zip(out_a, in_b)) < 0.3
    assert out_a[2] == pytest.approx(-(1.2 + 0.75))     # wall_mm below the flexion face


def test_default_has_moment_arm_and_check_flags_infeasible():
    v = VertebraCAD()
    assert v.check(P) == []
    assert v.geometry(P)["moment_arm_mm"] > 0.75 + 0.5
    short = {**P, "pitch_mm": 3.0, "wedge_deg": 90, "channel_mm": 3.0}
    assert any("channel" in w for w in v.check(short))


@pytest.mark.parametrize("extra", [{"joint": "round"}, {"lock_out": True}, {"lock_in": True},
                                   {"joint": "half_round_lock"}])
def test_exported_stl_is_watertight(tmp_path, extra):
    import trimesh
    from build123d import export_stl

    f = tmp_path / "v.stl"
    export_stl(VertebraCAD().build({**P, **extra}), str(f), tolerance=0.02)
    assert trimesh.load(f, force="mesh").is_watertight


def test_p5_proximal_pitch_builds():
    # measured P5 hinge pitches 20.0 to 16.0 mm, base 27 x 20 mm (assets/nijs/README.md)
    part = VertebraCAD().build({**P, "pitch_mm": 20.0, "height_mm": 27.0, "width_mm": 20.0})
    x, y, z = _size(part)
    assert part.is_valid and abs(x - 20) < 0.3 and abs(y - 20) < 0.3 and abs(z - 27) < 0.3
