"""scripts/fit_coupons.py on fabricated measurements: recovers a known scale factor, reports
the held-out error, writes the leaf in place with its comments, and the dry run writes nothing."""

import importlib.util
import pathlib

import numpy as np
import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("fit_coupons", ROOT / "scripts" / "fit_coupons.py")
fc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc)

PARAMS = """\
# header comment
joint_stiffness_law:
  flexure:          # E w t^3 / (12 l)
    factor: {value: 1.0, source: default-law}
  vertebra:
    factor: {value: 1.0, source: default-law}
    half_round_lock: {value: 1.5, source: default-law}   # 60 / 40
pad_friction:
  pad_plain: {value: 0.6, source: default}
antagonist_modulus_mpa:
  tpu95a: {value: 26.0, source: default}
"""

MANIFEST = {"coupons": {
    "flexure_e1": {"test": "press", "held_out": False, "fits": "joint_stiffness_law.flexure.factor",
                   "prediction": {"tip_stiffness_n_per_mm": 0.02}},
    "flexure_e2": {"test": "press", "held_out": False, "fits": "joint_stiffness_law.flexure.factor",
                   "prediction": {"tip_stiffness_n_per_mm": 0.5}},
    "flexure_e3": {"test": "press", "held_out": True, "fits": "joint_stiffness_law.flexure.factor",
                   "prediction": {"tip_stiffness_n_per_mm": 0.1}},
    "pad_plain_e1": {"test": "tip_drag", "held_out": False, "fits": "pad_friction.pad_plain",
                     "prediction": {"pad_friction": 0.6}},
    "strip_tensile": {"test": "tensile", "held_out": False, "fits": "antagonist_modulus_mpa.tpu95a",
                      "prediction": {"modulus_mpa": 26.0}},
    "wipe_pinch": {"test": "wipe", "held_out": False, "fits": "media.pad_friction",
                   "prediction": {}},
}}


def press(k: float, noise: float = 0.0, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    x = np.arange(0, 21, 1.0)
    return {"repeats": [{"displacement_mm": x.tolist(),
                         "force_n": (k * x * (1 + noise * rng.standard_normal(x.size))).tolist()}
                        for _ in range(3)]}


def measurements(true_factor: float = 1.8, held_err: float = 0.0) -> dict:
    E = 31.0
    ext = np.linspace(0, 2.0, 9)
    return {"date": "2026-11-05", "coupons": {
        "flexure_e1": press(0.02 * true_factor),
        "flexure_e2": press(0.5 * true_factor),
        "flexure_e3": press(0.1 * true_factor * (1 + held_err)),
        "pad_plain_e1": {"repeats": [{"normal_n": [5.0, 5.0], "tangential_n": [3.6, 3.4]}]},
        "strip_tensile": {"gauge_mm": 60.0, "width_mm": 6.0, "thickness_mm": 3.5,
                          "repeats": [{"extension_mm": ext.tolist(),
                                       "force_n": (E * 21.0 / 60.0 * ext).tolist()}]},
        "wipe_pinch": {"runs": [{"commanded_n": 5.0, "measured_n": [4.6]}]},
    }}


def test_fit_recovers_factor_and_held_out_error():
    fits, skipped = fc.fit(measurements(1.8, held_err=0.10), MANIFEST)
    f = fits["joint_stiffness_law.flexure.factor"]
    assert f["factor"] == pytest.approx(1.8, rel=1e-6)
    assert f["coupons"] == ["flexure_e1", "flexure_e2"] and f["held_out"] == ["flexure_e3"]
    # predicted x factor = 0.18, measured 0.198: -9.09 %
    assert f["residual_pct"] == pytest.approx(-9.09, abs=0.01)
    assert fits["pad_friction.pad_plain"]["factor"] == pytest.approx(0.7 / 0.6)
    assert fits["antagonist_modulus_mpa.tpu95a"]["factor"] == pytest.approx(31.0 / 26.0)
    assert [s["id"] for s in skipped] == ["wipe_pinch"]


def test_noisy_press_within_ten_percent():
    m = measurements(1.0)
    m["coupons"]["flexure_e1"] = press(0.02 * 0.7, noise=0.05, seed=1)
    m["coupons"]["flexure_e2"] = press(0.5 * 0.7, noise=0.05, seed=2)
    fits, _ = fc.fit(m, MANIFEST)
    assert abs(fits["joint_stiffness_law.flexure.factor"]["factor"] - 0.7) / 0.7 < 0.10


def test_write_keeps_comments_and_dry_run_writes_nothing(tmp_path):
    p, mf, ms = tmp_path / "params.yaml", tmp_path / "manifest.yaml", tmp_path / "m.yaml"
    p.write_text(PARAMS)
    mf.write_text(yaml.safe_dump(MANIFEST))
    ms.write_text(yaml.safe_dump(measurements(1.8)))
    assert fc.main([str(ms), "--manifest", str(mf), "--params", str(p), "--dry-run"]) == 0
    assert p.read_text() == PARAMS
    assert fc.main([str(ms), "--manifest", str(mf), "--params", str(p)]) == 0
    text = p.read_text()
    doc = yaml.safe_load(text)
    leaf = doc["joint_stiffness_law"]["flexure"]["factor"]
    assert leaf["value"] == pytest.approx(1.8, rel=1e-5)
    assert leaf["source"] == "coupon-2026-11-05" and leaf["previous"] == 1.0
    assert "residual_pct" in leaf
    # untouched leaves and comments stay
    assert doc["joint_stiffness_law"]["vertebra"]["half_round_lock"] == {"value": 1.5, "source": "default-law"}
    assert "# header comment" in text and "# E w t^3 / (12 l)" in text and "# 60 / 40" in text


def test_update_rejects_missing_key():
    with pytest.raises(KeyError):
        fc.update_params_text(PARAMS, "joint_stiffness_law.fin_ray.factor", {"value": 1.0})


def test_real_params_leaves_are_inline():
    """Every key the coupon manifest fits is an inline {value, source} leaf of params.yaml."""
    text = (ROOT / "hardware/calibration/params.yaml").read_text()
    for key in ("joint_stiffness_law.flexure.factor", "joint_stiffness_law.vertebra.half_round_lock",
                "joint_stiffness_law.wrist_buckle_ring.factor", "pad_friction.pad_microspine",
                "antagonist_modulus_mpa.tpu95a", "wrist_axial_force.wrist_waterbomb.plateau_n",
                "joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default",
                "joint_stiffness_nmm_per_rad.wrist.tpu95a.default"):
        out = fc.update_params_text(text, key, {"value": 2.0, "source": "coupon-2026-11-05"})
        node = yaml.safe_load(out)
        for k in key.split("."):
            node = node[k]
        assert node == {"value": 2.0, "source": "coupon-2026-11-05"}


def test_gravity_dominated_press_is_not_fitted_here():
    man = {"coupons": {**MANIFEST["coupons"],
                       "fin_ray_e2": {"test": "press", "held_out": False,
                                      "fits": "joint_stiffness_law.fin_ray.factor",
                                      "prediction": {"tip_stiffness_n_per_mm": 3e-5, "method": "tendon_curl"}}}}
    m = measurements(1.8)
    m["coupons"]["fin_ray_e2"] = press(3e-5)
    fits, skipped = fc.fit(m, man)
    assert "joint_stiffness_law.fin_ray.factor" not in fits
    assert any(s["id"] == "fin_ray_e2" and "gravity" in s["reason"] for s in skipped)
