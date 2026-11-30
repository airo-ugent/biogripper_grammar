import pathlib

import yaml

from biogripper.grammar.bricks import (
    STATUSES,
    check_params,
    check_sources,
    load_blocks,
    load_registry,
    with_defaults,
)
from biogripper.grammar.schema import Brick, Design

# Promotion stubs (batch 1, docs/decisions/2026-10-14-promotions-batch-01.md): status
# `template`, no CAD until the cad-engineer implements each one.
STUBS = ["tip_nail_scoop", "wrist_cross_flexure", "wrist_waterbomb", "pad_microspine", "pad_core",
         "rolling_contact", "wrist_buckle_ring", "pad_tread", "pad_miura"]
ALL = ["vertebra", "fin_ray", "flexure", "log_spiral", "jamming_string",
       "intervertebral", "ratchet", "pad_plain", "pad_scales", "pad_pocket", "pad_bristle",
       "tip_bistable", "route", "return_strip", "spool", "host_jaw", "palm", "finger_root",
       "taper", "wrist", "dxl_joint", "dxl_wrist", "iso50", "rm49", "rq85_finger", "dg2f_tip",
       "link_loop", "coupler", *STUBS,   # coupler: 2026-10-20-palm-fit.md, status template
       "tip_corner_scraper"]             # engineered, 2026-10-26-tip-corner-scraper.md, status template
SEGMENTS = ["vertebra", "fin_ray", "flexure", "log_spiral", "jamming_string",
            "dxl_joint"]
MOUNTS = ["iso50", "rm49", "rq85_finger", "dg2f_tip"]
KEYS = {"name", "family", "restricted", "status", "sources", "biology", "ports", "params",
        "printability", "cad", "mjcf"}


def test_registry_has_every_family():
    reg = load_registry()
    assert len(reg) == 38
    for name in ALL:
        assert name in reg, name
    assert set(reg) == set(ALL)


def test_every_yaml_has_the_pattern_keys_and_its_file_name():
    for p in sorted(pathlib.Path("grammar/bricks").glob("*.yaml")):
        raw = yaml.safe_load(p.read_text())
        assert KEYS <= set(raw), (p.name, KEYS - set(raw))
        assert raw["name"] == p.stem


def test_out_of_range_names_the_bound():
    reg = load_registry()
    errs = check_params(Brick(type="vertebra", params={"wall_mm": 0.3, "material": "tpu95a"}), reg["vertebra"])
    assert any("wall_mm" in e and "0.8" in e for e in errs)


def test_enum_checked():
    reg = load_registry()
    errs = check_params(Brick(type="vertebra", params={"joint": "hexagonal"}), reg["vertebra"])
    assert errs and "joint" in errs[0]


def test_unknown_param_and_type_mismatch():
    reg = load_registry()
    errs = check_params(Brick(type="vertebra", params={"colour": "red", "pitch_mm": "big"}), reg["vertebra"])
    assert any("colour" in e for e in errs) and any("pitch_mm" in e for e in errs)


def test_defaults_are_in_range():
    for spec in load_registry().values():
        assert check_params(Brick(type=spec.name, params=with_defaults(Brick(type=spec.name), spec)), spec) == [], spec.name


def test_dxl_bricks_name_their_servo():
    reg = load_registry()
    for name in ["dxl_joint", "dxl_wrist"]:
        assert set(reg[name].params["servo"].enum) >= {"xl330_m288", "xm430_w350"}
        # plan Task 7 says template; the orchestrator's dispatch (2026-10-14) keeps them
        # pending_drawing until the servo inventory and the vendor drawings arrive
        assert reg[name].status == "pending_drawing"
        masses = reg[name].model_extra["mass_servo_g"]
        assert set(masses) == set(reg[name].params["servo"].enum)
        assert reg[name].ports["cable_in"] == reg[name].ports["cable_out"] == "dxl3"


def test_dg2f_pending():
    reg = load_registry()
    assert reg["dg2f_tip"].status == "pending_drawing"
    assert reg["wrist"].status == "available"


def test_segments_carry_pitch_and_pin_ports():
    reg = load_registry()
    for name in SEGMENTS:
        assert reg[name].family == "segment"
        assert "pitch_mm" in reg[name].params, name
        assert reg[name].ports["mech_in"] == reg[name].ports["mech_out"] == "pin2", name


def test_mount_and_hub_ports():
    reg = load_registry()
    for name in MOUNTS:
        assert reg[name].family == "mount" and reg[name].params == {}
        assert reg[name].ports["mech_out"] == "m3insert"
    # palm mech_out pin2 -> m3insert on 2026-10-14: roots bolt onto the palm with two M3
    assert reg["palm"].ports["mech_in"] == reg["palm"].ports["mech_out"] == "m3insert"
    assert reg["finger_root"].ports["mech_in"] == "m3insert"
    assert reg["finger_root"].ports["mech_out"] == "pin2"
    assert reg["wrist"].ports["mech_in"] == reg["wrist"].ports["mech_out"] == "m3insert"
    assert reg["dxl_wrist"].ports["mech_in"] == reg["dxl_wrist"].ports["mech_out"] == "m3insert"


def test_statuses_and_sources():
    reg = load_registry()
    assert reg["pad_bristle"].status == "template"
    assert all(s.status in STATUSES for s in reg.values())
    assert check_sources(reg, load_blocks()) == []


def test_check_sources_names_the_missing_card():
    reg = load_registry()
    errs = check_sources({"vertebra": reg["vertebra"].model_copy(update={"sources": ["blk_nope"]})}, load_blocks())
    assert errs and "vertebra" in errs[0] and "blk_nope" in errs[0]


def test_fixture_params_within_ranges():
    d = Design.model_validate_json(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    reg = load_registry()
    f = d.fingers[0]
    bricks = [d.mount, d.hub, f.root, f.taper, *f.segments, *f.locks, f.tip, f.antagonist]
    for t in f.tendons:
        bricks += [t.actuator, t.route]
    for b in bricks:
        assert check_params(b, reg[b.type]) == [], b.type


def test_taper_is_a_rule_not_a_missing_template():
    """docs/decisions/2026-10-19-taper-template.md: `taper` has `rule:` and no `cad:`, so it is
    not counted as a missing template; the rule names a function that exists."""
    import importlib

    from biogripper.grammar.bricks import is_rule

    reg = load_registry()
    rules = {n for n, s in reg.items() if is_rule(s)}
    assert rules == {"taper"}
    mod, _, fn = reg["taper"].rule.partition(":")
    assert callable(getattr(importlib.import_module(mod), fn))
    assert not any(s.rule and s.cad for s in reg.values())
