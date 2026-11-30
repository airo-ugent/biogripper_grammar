"""The shell-area mass model (`effective.fill_fraction` with volume and area), fitted to the
slicer's per-part extrusion on 2026-10-20 (docs/research/2026-10-20-mass-model.md)."""

from __future__ import annotations

import importlib.util
import pathlib

import numpy as np
import pytest

from biogripper.compiler.cad.assemble import _mass
from biogripper.compiler.cad.base import DENSITY
from biogripper.grammar import effective as E
from biogripper.grammar.validate import segment_mass_g

ROOT = pathlib.Path(__file__).resolve().parents[2]
CSV = ROOT / "experiments/mass-model/slicer-parts-2026-10-20.csv"


def test_profile_process_and_wall_thickness():
    assert E.profile_process("tpu95a") == {"layer_height": 0.15, "wall_loops": 3.0}
    assert E.profile_process("pla") == E.profile_process("petg") == {"layer_height": 0.2, "wall_loops": 2.0}
    # deposited thickness per loop (w - h) + pi h / 4: 0.42 outer, 0.45 inner
    assert E.wall_mm("tpu95a") == pytest.approx(0.27 + 0.0375 * np.pi + 2 * (0.30 + 0.0375 * np.pi))
    assert E.wall_mm("pla") == pytest.approx(0.22 + 0.05 * np.pi + 0.25 + 0.05 * np.pi)
    assert E.wall_mm("pla", {"wall_loops": 3}) > E.wall_mm("pla")
    assert E.shell_mm("tpu95a") == pytest.approx(0.971, abs=1e-3)
    assert E.shell_mm("pla") == pytest.approx(0.622, abs=1e-3)


def test_fill_fraction_rules():
    # without geometry, or asked for, the old rule
    assert E.fill_fraction("tpu95a") == pytest.approx(0.35 + 0.65 * 0.08)
    assert E.fill_fraction("tpu95a", volume_mm3=1000, area_mm2=600, rule="shell35") == pytest.approx(0.402)
    with pytest.raises(ValueError):
        E.fill_fraction("tpu95a", volume_mm3=1.0, area_mm2=1.0, rule="nope")
    # a 10 mm cube in TPU: shell 600 x 0.971 / 1000, core at 1.655 x 8 %
    s = 600 * E.shell_mm("tpu95a") / 1000
    assert E.fill_fraction("tpu95a", volume_mm3=1000, area_mm2=600) == pytest.approx(s + (1 - s) * 1.655 * 0.08)
    # small and thin parts print solid; 100 % infill is solid whatever the shape
    assert E.fill_fraction("tpu95a", volume_mm3=10, area_mm2=40) == 1.0
    assert E.fill_fraction("pla", {"infill_pct": 100}, volume_mm3=1e6, area_mm2=6e4) == pytest.approx(1.0)
    # an explicit infill raises the core only
    lo = E.fill_fraction("pla", volume_mm3=8000, area_mm2=2400)
    hi = E.fill_fraction("pla", {"infill_pct": 40}, volume_mm3=8000, area_mm2=2400)
    assert hi > lo


def test_web_fill_fraction():
    # TPU webs up to 2 x 0.971 mm print solid, at any infill
    for t in (0.8, 1.2, 1.9):
        assert E.web_fill_fraction("tpu95a", thickness_mm=t) == 1.0
        assert E.web_fill_fraction("tpu95a", {"infill_pct": 30}, thickness_mm=t) == 1.0
    s = 2 * E.shell_mm("tpu95a") / 3.0
    assert E.web_fill_fraction("tpu95a", thickness_mm=3.0) == pytest.approx(s + (1 - s) * 1.655 * 0.08)


def test_compile_and_validator_read_the_area():
    v, a = 1000.0, 600.0
    want = v * E.fill_fraction("tpu95a", volume_mm3=v, area_mm2=a) * DENSITY["tpu95a"]
    assert _mass(v, {}, "tpu95a", {}, a) == pytest.approx(want)
    assert _mass(v, {}, "tpu95a", {}) == pytest.approx(v * 0.402 * DENSITY["tpu95a"])   # no area: old rule
    p = {"pitch_mm": 10.0, "width_mm": 18.0, "height_mm": 12.0, "material": "tpu95a"}
    vol = 10 * 18 * 12
    f = E.fill_fraction("tpu95a", volume_mm3=vol, area_mm2=E.box_area_mm2(10, 18, 12))
    assert segment_mass_g("vertebra", p, {}) == pytest.approx(vol * f * DENSITY["tpu95a"])


@pytest.mark.skipif(not CSV.exists(), reason="no fit data")
def test_fit_reproduces_the_constants_and_its_error():
    spec = importlib.util.spec_from_file_location("mass_model_fit", ROOT / "scripts/mass_model_fit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    d = mod.load(CSV)
    assert len(d["part"]) >= 600
    p = mod.fit_scales(d)
    assert p[0] == pytest.approx(E.SHELL_SCALE, abs=2e-3)
    assert p[1] == pytest.approx(E.INFILL_SCALE, abs=5e-3)
    e = mod.predict(d, E.SHELL_SCALE, E.INFILL_SCALE) / d["target_mm3"] - 1
    old = d["volume_mm3"] * (0.35 + 0.65 * d["infill_pct"] / 100) / d["target_mm3"] - 1
    assert np.median(np.abs(e)) < 0.06 and np.percentile(np.abs(e), 90) < 0.12
    assert np.median(np.abs(old)) > 0.3
    # the model in effective.py is the one fitted: same prediction from the profile functions
    i = int(np.flatnonzero(d["material"] == "tpu95a")[0])
    f = E.fill_fraction("tpu95a", {"infill_pct": d["infill_pct"][i]}, volume_mm3=d["volume_mm3"][i],
                        area_mm2=d["area_mm2"][i])
    assert f * d["volume_mm3"][i] == pytest.approx(mod.predict(d, E.SHELL_SCALE, E.INFILL_SCALE)[i], rel=1e-6)
