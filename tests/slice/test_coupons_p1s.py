"""scripts/coupons_p1s.py (tranche-1 TPU plates for the P1S, docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md)
and its mapping hardware/print-profiles/materials-p1s.yaml."""

import importlib.util
import pathlib

import pytest
import yaml

from biogripper.compiler.slice.slice_sh import bed_limits, layer_mm, load_materials

ROOT = pathlib.Path(__file__).resolve().parents[2]
P1S = "hardware/print-profiles/materials-p1s.yaml"


def _script():
    spec = importlib.util.spec_from_file_location("coupons_p1s", ROOT / "scripts" / "coupons_p1s.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_p1s_mapping_is_the_h2d_tpu_entry_on_the_p1s():
    h2d = load_materials("hardware/print-profiles/materials.yaml")["tpu95a"]
    p1s = load_materials(P1S)
    assert set(p1s) == {"tpu95a"}
    assert p1s["tpu95a"]["overrides"] == h2d["overrides"]
    assert p1s["tpu95a"]["PRINTER"] == "Bambu Lab P1S 0.4 nozzle"
    assert layer_mm(p1s["tpu95a"]) == 0.15
    (x, y), z, _ = bed_limits("tpu95a", P1S)
    assert (x, y, z) == (256.0, 256.0, 250.0)
    machine = yaml.safe_load((ROOT / P1S).read_text())["machine"]
    assert machine["bed_exclude_area_mm"] == {"x": [0, 18], "y": [0, 28]}


def test_plate_order_mixed_then_infill_by_value():
    m = _script()
    tags = ["tpu95a-infill45", "tpu95a-infill5", "tpu95a-2", "tpu95a-infill15", "tpu95a",
            "tpu95a-infill10", "tpu95a-infill12"]
    assert sorted(tags, key=m.plate_order) == ["tpu95a", "tpu95a-2", "tpu95a-infill5", "tpu95a-infill10",
                                               "tpu95a-infill12", "tpu95a-infill15", "tpu95a-infill45"]


def test_gcode_bounds_lines_arcs_exclusion_and_start_gcode():
    m = _script()
    g = "\n".join([
        "G1 X1 Y1 E5 ; purge in the start G-code, not counted",
        "; MACHINE_START_GCODE_END",
        "G90", "M83",
        "G1 Z0.2", "G1 X100 Y100", "G1 X120 Y100 E1",
        # counter-clockwise half circle from (120,100) round (110,100): passes Y 110 at X 110
        "G3 X100 Y100 I-10 J0 E1",
        "G1 Z0.35", "G1 X130 Y100 E1",
        "G1 X10 Y10 ; travel into the exclusion zone, no extrusion",
        "; MACHINE_END_GCODE_START",
        "G1 X250 Y250 E5",
    ])
    b = m.gcode_bounds(g)
    assert b["all"] == [100.0, 100.0, 130.0, 110.0]
    assert b["first_layer"] == [100.0, 100.0, 120.0, 110.0]
    assert b["in_exclusion"] == 0
    assert b["z_max"] in (0.3, 0.4)  # 0.35 rounded to 0.1 mm
    assert m.margins(b["all"]) == {"left": 100.0, "right": 126.0, "front": 100.0, "back": 146.0}
    hit = m.gcode_bounds("; MACHINE_START_GCODE_END\nG90\nG1 Z0.2\nG1 X5 Y5\nG1 X6 Y6 E1\n")
    assert hit["in_exclusion"] == 2


@pytest.mark.skipif(not (ROOT / "hardware/calibration/coupon-plates/tranche-1-p1s.yaml").exists(),
                    reason="no P1S manifest")
def test_committed_p1s_manifest_drops_only_the_miura_reference():
    d = yaml.safe_load((ROOT / "hardware/calibration/coupon-plates/tranche-1-p1s.yaml").read_text())
    names = [f"{c['id']}__{p}" for pl in d["plates"] for c in pl["coupons"] for p in c["parts"]]
    assert len(names) == len(set(names)) == d["totals"]["parts"] == 96
    assert not [n for n in names if n.startswith("mi_")]
    assert [pl["order"] for pl in d["plates"]] == list(range(1, len(d["plates"]) + 1))
    for pl in d["plates"]:
        assert pl["exclusion_zone_clear"] and not pl["slicer_outside_flag"]
        assert min(pl["bed_margins_mm"].values()) >= 10.0
        assert pl["layer_height_mm"] == 0.15 and pl["printer"] == "Bambu Lab P1S 0.4 nozzle"
        assert pl["file"].startswith(f"t1-p1s-{pl['order']:02d}-")
