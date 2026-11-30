"""The model follows the print: a part without an explicit `infill_pct` is modelled at its
material profile's infill (materials.yaml), not at the brick YAML default; an explicit value
wins; the slicer still receives explicit values only. docs/decisions/2026-10-20-default-infill.md"""

from __future__ import annotations

import json
import pathlib
import re

import pytest
import yaml

from biogripper.compiler.cad.assemble import _mass
from biogripper.compiler.cad.base import DENSITY, slicer_settings
from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import (
    MATERIALS_YAML,
    SYSTEM_INFILL_PCT,
    fill_fraction,
    print_infill_pct,
    profile_infill_pct,
)
from biogripper.grammar.schema import Brick, Design
from biogripper.grammar.validate import segment_mass_g

FIXTURE = pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def _yaml_pct(material: str) -> float | None:
    data = yaml.safe_load(MATERIALS_YAML.read_text())
    v = data[material].get("overrides", {}).get("process", {}).get("sparse_infill_density")
    return None if v is None else float(str(v).rstrip("%"))


def test_profile_infill_is_read_from_materials_yaml():
    assert profile_infill_pct("tpu95a") == _yaml_pct("tpu95a") == 8.0
    # no override: the H2D system process default
    assert _yaml_pct("pla") is None and profile_infill_pct("pla") == SYSTEM_INFILL_PCT == 15.0
    assert profile_infill_pct("petg") == 15.0


def test_part_without_infill_gets_the_profile_value(reg):
    # the vertebra YAML default (15) is in the effective parameters but is not the print
    b = Brick(type="vertebra", params={"material": "tpu95a"})
    p = with_defaults(b, reg["vertebra"])
    assert p["infill_pct"] == 15
    assert print_infill_pct("tpu95a", b.params) == 8.0
    assert _mass(1000.0, p, "tpu95a", b.params) == pytest.approx(
        1000.0 * (0.35 + 0.65 * 0.08) * DENSITY["tpu95a"])
    want = segment_mass_g("vertebra", {**p, "infill_pct": 8}, {"infill_pct": 8})
    assert segment_mass_g("vertebra", p, b.params) == pytest.approx(want)


def test_explicit_infill_wins(reg):
    b = Brick(type="vertebra", params={"material": "tpu95a", "infill_pct": 30})
    p = with_defaults(b, reg["vertebra"])
    assert print_infill_pct("tpu95a", b.params) == 30.0
    assert fill_fraction("tpu95a", b.params) == pytest.approx(0.35 + 0.65 * 0.30)
    assert _mass(1000.0, p, "tpu95a", b.params) == pytest.approx(
        1000.0 * (0.35 + 0.65 * 0.30) * DENSITY["tpu95a"])
    # PLA without an override prints at the system default, as before
    assert _mass(1000.0, {"material": "pla"}, "pla", {}) == pytest.approx(
        1000.0 * (0.35 + 0.65 * 0.15) * DENSITY["pla"])


def _densities(d: Design, reg) -> dict[str, float]:
    xml = build_mjcf(d, reg, CalibParams.load())
    return {m.group(1): float(m.group(2))
            for m in re.finditer(r'<geom name="(f0_[a-z0-9_]+_geom)"[^>]*?density="([0-9.e+-]+)"', xml)}


def test_mjcf_density_follows_the_profile(reg):
    raw = json.loads(FIXTURE.read_text())
    base = _densities(Design.model_validate(raw), reg)
    # writing the profile's own value explicitly changes nothing
    raw8 = json.loads(FIXTURE.read_text())
    raw8["fingers"][0]["tip"]["params"]["infill_pct"] = 8
    raw8["fingers"][0]["segments"][0]["params"]["infill_pct"] = 8
    assert _densities(Design.model_validate(raw8), reg) == base
    # an explicit 30 % makes the tip and segment 0 denser, nothing else
    raw30 = json.loads(FIXTURE.read_text())
    raw30["fingers"][0]["tip"]["params"]["infill_pct"] = 30
    raw30["fingers"][0]["segments"][0]["params"]["infill_pct"] = 30
    d30 = _densities(Design.model_validate(raw30), reg)
    changed = {k for k in base if d30[k] != base[k]}
    assert changed == {"f0_tip_geom", "f0_seg0_geom"}
    assert all(d30[k] > base[k] for k in changed)


def test_slicer_still_gets_explicit_values_only(reg):
    b = Brick(type="vertebra", params={"material": "tpu95a"})
    assert slicer_settings(b.params) == {}            # the profile prints it; nothing sent
    assert slicer_settings(with_defaults(b, reg["vertebra"])) != {}   # why defaults never go
    assert slicer_settings({"infill_pct": 30}) == {"sparse_infill_density": "30%"}
