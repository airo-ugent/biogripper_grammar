"""scripts/coupons_h2d_plates.py and its committed manifest of the tranche 2 and 3 H2D coupon plates
(docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md)."""

import importlib.util
import pathlib

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
COMMITTED = ROOT / "hardware/calibration/coupon-plates/tranches-2-3-h2d.yaml"


def _script():
    spec = importlib.util.spec_from_file_location("coupons_h2d_plates", ROOT / "scripts" / "coupons_h2d_plates.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_nozzle_area_and_exclusion_from_project_settings():
    m = _script()
    ps = {"printable_area": ["0x0", "350x0", "350x320", "0x320"],
          "extruder_printable_area": ["0x0,325x0,325x320,0x320", "25x0,350x0,350x320,25x320"],
          "bed_exclude_area": []}
    assert m.nozzle_area(ps, 1) == (0.0, 0.0, 325.0, 320.0)
    assert m.nozzle_area(ps, 2) == (25.0, 0.0, 350.0, 320.0)
    assert m.exclusion_rect(ps) is None
    assert m.exclusion_rect({"bed_exclude_area": ["0x0", "18x0", "18x28", "0x28"]}) == ((0.0, 18.0), (0.0, 28.0))


@pytest.mark.skipif(not COMMITTED.exists(), reason="no H2D tranche 2 and 3 manifest")
def test_committed_manifest_t2_t3():
    d = yaml.safe_load(COMMITTED.read_text())
    assert d["status"].startswith("draft") and d["printer"] == "h2d"
    assert set(d["tranches"]) == {"t2", "t3"}
    names = [f"{c['id']}__{p}" for t in d["tranches"].values() for pl in t["plates"]
             for c in pl["coupons"] for p in c["parts"]]
    assert len(names) == len(set(names))
    for t in d["tranches"].values():
        assert t["totals"]["parts"] == sum(pl["parts"] for pl in t["plates"])
        for pl in t["plates"]:
            assert pl["exclusion_zone_clear"] and not pl["slicer_outside_flag"]
            assert not pl["packed_bbox_overlaps"]
            assert min(pl["margins_to_nozzle_area_mm"].values()) >= 10.0
            assert pl["printer"] == "Bambu Lab H2D 0.4 nozzle"
            assert pl["nozzle"] == ("left" if pl["material"] == "PLA" else "right")
            assert (ROOT / pl["render"]).exists()
    # the scraper coupons of 2026-11-17: the three archive elites and the pre-bent lip beside csl_tpu_default
    for n in ("tip_corner_scraper_e1__tip", "tip_corner_scraper_e2__tip", "tip_corner_scraper_e3__tip",
              "csl_tpu_prebent__tip_1", "csl_tpu_prebent__tip_2", "csl_tpu_default__tip_1",
              "csl_tpu_neck08__tip_1", "csl_tpu_neck20__tip_1", "csl_petg_default__tip_1"):
        assert n in names, n
    assert not [n for n in names if n.startswith(("csc_tpu", "csc_petg", "wb_", "mi_", "wrist_waterbomb"))]
    t3 = [f"{c['id']}__{p}" for pl in d["tranches"]["t3"]["plates"] for c in pl["coupons"] for p in c["parts"]]
    assert {"tip_corner_scraper_e1__tip", "tip_corner_scraper_e2__tip"} <= set(t3)
    assert {pl["material"] for pl in d["tranches"]["t3"]["plates"]} == {"PETG"}
