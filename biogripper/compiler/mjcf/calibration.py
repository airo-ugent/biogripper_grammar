"""Calibrated simulation parameters (`hardware/calibration/params.yaml`).

Every leaf in the file is `{value, source}`; the accessors return the value in SI-friendly units
as named (N mm/rad for joint stiffness, as in the plan), and `source_of` returns where a value
came from. Servo constants merge the datasheet (`hardware/servos.yaml`) with overrides in
`params.yaml` under `servos:` (Task 18 writes fitted overrides there).
"""

from __future__ import annotations

import math
import warnings
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import yaml

PARAMS_PATH = "hardware/calibration/params.yaml"
SERVOS_PATH = "hardware/servos.yaml"
# placeholders when params.yaml has no `wrist_axial_force.<family>` (the same as the file's
# defaults: the source's 20 N module, Ni 2025; the force_compression coupon fits them)
AXIAL_DEFAULTS = {"plateau_n": 20.0, "onset_strain": 0.1, "end_strain": 0.6, "densify_ratio": 1.0,
                  "stop_strain": 0.75, "damping_n_s_per_m": 20.0}

# tilt stiffness of a passive wrist family with neither a law nor a table entry, N mm/rad per
# hinge (the batch-1 placeholder; build_mjcf re-exports it)
PASSIVE_WRIST_K_NMM = 500.0
# waterbomb crease band: the crease is a hinge of this length across the fold
# (compiler/cad/passive_wrist.py CREASE_BAND_MM; a test keeps the two equal)
WB_CREASE_BAND_MM = 1.2


def cross_pivot_stiffness_nmm(E: float, w: float, t: float, L: float, taper: float = 1.0) -> float:
    """Rotational stiffness of one cross-axis flexural pivot of `wrist_cross_flexure`, N mm/rad
    (E in MPa, lengths in mm): two blades of free length L crossing at their midpoints and
    joined there (one printed X), thickness t at the roots and taper x t at the crossing, width
    w along the pivot axis. Euler-Bernoulli, small rotation, blades inextensible: the crossing
    stays fixed and turns by half the pivot angle, so each half-blade is clamped at its root
    and turned at the crossing with no transverse motion. Its end stiffness is
    1 / (C22 - C12^2 / C11) with C_ij the flexibility integrals of a cantilever from the root
    (C11 = int x^2 / EI, C12 = int x / EI, C22 = int 1 / EI, x from the crossing), and the four
    half-blades give the pivot that same value. Uniform blades (taper 1): 8 E I / L, four times
    the 2 E I / L of a crossed-strip pivot whose strips are not joined at the crossing."""
    l = L / 2
    xg, wg = np.polynomial.legendre.leggauss(48)
    x = (xg + 1) * l / 2
    wx = wg * l / 2
    th = t * (taper + (1 - taper) * x / l)
    inv_ei = 12.0 / (E * w * th ** 3)
    c11, c12, c22 = (float(np.sum(wx * x ** 2 * inv_ei)), float(np.sum(wx * x * inv_ei)), float(np.sum(wx * inv_ei)))
    return 1.0 / (c22 - c12 ** 2 / c11)


def waterbomb_ring(E: float, p: dict) -> dict[str, float]:
    """Plate-and-hinge estimate of a `wrist_waterbomb` ring (E in MPa, lengths in mm): panel
    geometry as `WristWaterbombCAD.geometry`, then per panel the midline chevron (vertex C
    pushed `protrusion_mm` = d in at mid-height) compressed along its slant height.

    - Creases: hinges of thickness c = `crease_mm` bent over the band WB_CREASE_BAND_MM, E c^3 /
      (12 band) N mm/rad per mm of crease. A compression dq turns the bottom and top edge
      creases (lengths b and b_u) by dq / (2 d) and the horizontal crease through C (length
      the mid width b_m) by dq / d, so k_c = (E c^3 / (12 band)) ((b + b_u) / (4 d^2) + b_m / d^2).
    - Facets: plates of thickness f = `facet_mm` and width b_m; with the creases free, the
      axial force F bends each chevron arm (length h = slant / 2) under F d y / h, so
      k_f = 3 E (b_m f^3 / 12) / (2 d^2 h). Facets and creases act in series: k_p = 1 / (1/k_c + 1/k_f).
    - Ring: axial n k_p (N/mm); tilt about any transverse axis n k_p r_m^2 / 2 (N mm/rad),
      the panels' midlines at the mid-height apothem r_m stretched or shortened by r_m cos(phi)
      per radian (sum of cos^2 over n >= 3 equally spaced panels = n / 2)."""
    def g(key: str, default: float) -> float:
        v = p.get(key, default)
        return float(default if v is None else v)

    n = int(g("panels", 4))
    H, b = g("height_mm", 32.5), g("base_mm", 40.0)
    tau = math.radians(g("taper_deg", 4.0))
    d, c, f = g("protrusion_mm", 3.0), g("crease_mm", 0.54), g("facet_mm", 1.5)
    tp = math.tan(math.pi / n)
    hs = H / math.sqrt(1 - (math.tan(tau) / tp) ** 2)   # slant height of a panel
    bu = b - 2 * hs * math.tan(tau)                      # upper side
    bm = (b + bu) / 2
    r_m = (b + bu) / (4 * tp)                            # mid-height apothem
    kc_l = E * c ** 3 / (12 * WB_CREASE_BAND_MM)
    k_c = kc_l * ((b + bu) / (4 * d ** 2) + bm / d ** 2)
    k_f = 3 * E * (bm * f ** 3 / 12) / (2 * d ** 2 * (hs / 2))
    k_p = 1.0 / (1.0 / k_c + 1.0 / k_f)
    return {"panels": n, "slant_mm": hs, "upper_mm": bu, "mid_width_mm": bm, "apothem_mm": r_m,
            "crease_n_per_mm": k_c, "facet_n_per_mm": k_f, "panel_n_per_mm": k_p,
            "axial_n_per_mm": n * k_p, "tilt_nmm_per_rad": n * k_p * r_m ** 2 / 2}


def _leaf(x: Any) -> tuple[float | None, str | None]:
    if isinstance(x, dict) and "value" in x:
        return float(x["value"]), str(x.get("source", "default"))
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return float(x), None
    return None, None


@dataclass
class ServoModel:
    name: str
    stall_torque_nm: float
    no_load_speed_rad_s: float
    mass_kg: float
    body_m: tuple[float, float, float]
    kp_nm_per_rad: float
    armature_kgm2: float
    supply_v: float
    sources: dict[str, str] = field(default_factory=dict)

    @property
    def back_emf_damping(self) -> float:
        """N m s/rad that makes the clipped-torque servo follow its torque-speed line."""
        return self.stall_torque_nm / self.no_load_speed_rad_s


@dataclass
class CalibParams:
    data: dict
    servo_data: dict = field(default_factory=dict)

    @classmethod
    def load(cls, path: str = PARAMS_PATH, servos_path: str = SERVOS_PATH) -> CalibParams:
        with open(path) as f:
            data = yaml.safe_load(f)
        try:
            with open(servos_path) as f:
                servo_data = yaml.safe_load(f) or {}
        except FileNotFoundError:
            servo_data = {}
        return cls(data, servo_data)

    # --- generic lookup ---------------------------------------------------------------
    def _get(self, *keys: str) -> Any:
        node: Any = self.data
        for k in keys:
            if not isinstance(node, dict) or k not in node:
                return None
            node = node[k]
        return node

    def source_of(self, *keys: str) -> str | None:
        return _leaf(self._get(*keys))[1]

    def leaves(self) -> list[tuple[tuple[str, ...], Any]]:
        """Every `{value, source}` leaf with its key path (for audits and tests)."""
        out: list[tuple[tuple[str, ...], Any]] = []

        def walk(node: Any, path: tuple[str, ...]) -> None:
            if isinstance(node, dict) and "value" in node:
                out.append((path, node))
            elif isinstance(node, dict):
                for k, v in node.items():
                    walk(v, path + (str(k),))

        walk({k: v for k, v in self.data.items() if k != "source"}, ())
        return out

    def _value(self, default: float, *keys: str) -> float:
        v, _ = _leaf(self._get(*keys))
        return default if v is None else v

    # --- plan interface ---------------------------------------------------------------
    def joint_stiffness(self, family: str, material: str, joint: str = "default") -> float:
        """N mm/rad."""
        fam = self._get("joint_stiffness_nmm_per_rad", family) or {}
        mat = fam.get(material, fam.get("default", {})) or {}
        v, _ = _leaf(mat.get(joint, mat.get("default")))
        return 50.0 if v is None else v

    def joint_damping(self, family: str, material: str) -> float:
        """N mm s/rad."""
        fam = self._get("joint_damping_nmm_s_per_rad", family)
        if isinstance(fam, dict) and material in fam:
            v, _ = _leaf(fam[material])
            if v is not None:
                return v
        return self._value(1.0, "joint_damping_nmm_s_per_rad", "default")

    def tendon_friction(self, tendon_type: str) -> float:
        return self._value(0.15, "tendon_friction", tendon_type)

    def pad_friction(self, tip_type: str, params: dict | None = None) -> float:
        """Sliding friction of the tip geom. `pad_tread` with its `params`: the base value times
        `pad_tread_friction_multiplier.<pattern>` (docs/decisions/2026-10-20-pad_tread-template.md).
        `tip_corner_scraper` in PETG (`params["material"]`): `segment_friction.petg`, as the PETG nail of
        `tip_nail_scoop` (docs/decisions/2026-10-26-tip-corner-scraper-bench.md)."""
        if tip_type == "tip_corner_scraper" and params is not None and str(params.get("material") or "tpu95a") != "tpu95a":
            return self.segment_friction(str(params["material"]))
        mu = self._value(0.8, "pad_friction", tip_type)
        if tip_type == "pad_tread" and params is not None:
            mu *= self._value(1.0, "pad_tread_friction_multiplier",
                              str(params.get("pattern") or "knurl"))
        return mu

    # --- additions (Task 14) ----------------------------------------------------------
    def segment_friction(self, material: str) -> float:
        return self._value(0.6, "segment_friction", material)

    def density(self, material: str) -> float:
        return self._value(1200.0, "material_density_kg_m3", material)

    def antagonist_modulus_pa(self, material: str) -> float:
        return self._value(26.0, "antagonist_modulus_mpa", material) * 1e6

    def joint_armature(self) -> float:
        """kg m^2 on every printed (passive) joint; numerical regularisation, no static effect."""
        return self._value(0.0, "joint_armature_kgm2")

    # --- geometry laws (Task 14b, docs/decisions/2026-10-14-brick-benches.md) ----------
    def modulus_mpa(self, material: str) -> float:
        """Modulus of a printed material, MPa (`materials:`)."""
        return self._value(26.0, "materials", material, "modulus_mpa")

    def pad_core_factor(self) -> float:
        """`pad_core_stiffness_law.factor`: scales the profile's normal stiffness (tips bench)."""
        return self._value(1.0, "pad_core_stiffness_law", "factor")

    def stiffness_law(self, family: str) -> dict | None:
        law = self._get("joint_stiffness_law", family)
        return law if isinstance(law, dict) else None

    def corner_neck_stiffness(self, material: str, width_mm: float, neck_mm: float,
                              neck_len_mm: float) -> float:
        """N mm/rad of the `tip_corner_scraper` lip's neck (form tooth): the neck as a beam,
        factor x E w t^3 / (12 l), w `lip_width_mm`, t `neck_mm`, l the keyhole diameter
        (tips.NECK_KEY_MM), E of `material` (`materials:`); factor
        `joint_stiffness_law.tip_corner_scraper.factor` (1, a prior until the neck_bend coupon
        fits it; docs/decisions/2026-11-16-scraper-lip-hinge-sim.md)."""
        law = self.stiffness_law("tip_corner_scraper") or {}
        k0 = _leaf(law.get("factor"))[0]
        k0 = 1.0 if k0 is None else k0
        return k0 * self.modulus_mpa(material) * width_mm * neck_mm ** 3 / (12 * neck_len_mm)

    def segment_stiffness(self, family: str, p: dict, joint: str = "default",
                          explicit: dict | None = None) -> float:
        """Joint stiffness of one segment, N mm/rad, from its effective parameters `p`: the
        family's law in `joint_stiffness_law` when it has one, else the table
        (`joint_stiffness`). Formulas: the comments in params.yaml and the decision entry.

        `explicit` (the design's `Brick.params`) decides the print infill where a law reads
        one (vertebra): its `infill_pct`, else the material profile's, never the YAML
        default that `p` carries (`effective.print_infill_pct`)."""
        law = self.stiffness_law(family)
        mat = str(p.get("material", "tpu95a"))
        if law is None:
            return self.joint_stiffness(family, mat, joint)
        from biogripper.grammar.effective import section_mm, web_fill_fraction

        k0 = _leaf(law.get("factor"))[0]
        k0 = 1.0 if k0 is None else k0
        E = self.modulus_mpa(mat)

        def g(key: str, default: float) -> float:
            v = p.get(key, default)
            return float(default if v is None else v)

        if family == "flexure":
            return k0 * E * g("width_mm", 16.0) * g("hinge_mm", 0.8) ** 3 / (12 * g("hinge_len_mm", 2.5))
        if family == "vertebra":
            # phi: solid fraction of the web of thickness wall_mm as it prints (the shared mass
            # model, `effective.web_fill_fraction`). Until 2026-10-20 phi was 0.35 + 0.65 x the
            # YAML infill_pct (15): 0.4475, so the old law equals this one with
            # k0 x 0.4475 / phi (TPU 95A webs up to 1.94 mm print solid, phi = 1: k0 0.4475).
            phi = web_fill_fraction(mat, explicit, thickness_mm=g("wall_mm", 1.2))
            k = k0 * E * phi * g("width_mm", 18.0) * g("wall_mm", 1.2) ** 3 / (12 * g("pitch_mm", 10.0))
            if joint == "half_round_lock":
                f = _leaf(law.get("half_round_lock"))[0]
                k *= 1.0 if f is None else f
            return k
        if family == "fin_ray":
            # w: the ray's width as the template builds it (FinRayCAD, 18 mm; the MJCF box's
            # since 2026-10-26, docs/decisions/2026-10-26-finray-dxl-archive-rerun.md; 20 before)
            from biogripper.compiler.cad.fin_ray import FinRayCAD

            ribs = g("rib_count", 8) * g("pitch_mm", 12.5) / g("length_mm", 80.0)
            w = FinRayCAD().distal_section(p)[0]
            return k0 * ribs * E * w * g("rib_mm", 1.2) ** 3 / (12 * g("base_mm", 25.0))
        if family == "jamming_string":
            mu = self.segment_friction(mat)
            return k0 * g("bead_count", 8) * mu * math.pi * g("string_mm", 0.7) ** 2 / 4 * g("bead_mm", 8.0) / 2
        if family == "log_spiral":
            s = section_mm(p)[1] or g("start_mm", 18.0)
            return k0 * E * s ** 4 / (12 * g("pitch_mm", 9.0))
        if family == "wrist_cross_flexure":
            return k0 * cross_pivot_stiffness_nmm(self.modulus_mpa(str(p.get("material", "petg"))),
                                                  g("blade_w_mm", 8.0), g("blade_t_mm", 1.2),
                                                  g("blade_len_mm", 20.0), g("taper", 1.0))
        if family == "wrist_waterbomb":
            wb = waterbomb_ring(self.modulus_mpa(str(p.get("material", "tpu95a"))), p)
            return k0 * wb["tilt_nmm_per_rad"]
        if family == "wrist_buckle_ring":
            return self.buckle_ring_law(p)["k_stiff_nmm_per_rad"]
        raise KeyError(f"joint_stiffness_law.{family}: no formula in calibration.py")

    # --- passive wrists (docs/decisions/2026-10-14-passive-wrist-stiffness-laws.md) -----
    def passive_wrist_stiffness(self, family: str, p: dict) -> tuple[float, str]:
        """Tilt stiffness of one hinge of a passive wrist, N mm/rad, and where it came from:
        the family's geometry law (`joint_stiffness_law.<family>`, x its factor), else a
        per-family table entry (`joint_stiffness_nmm_per_rad.<family>`), else the placeholder
        `PASSIVE_WRIST_K_NMM` with a warning."""
        mat = str(p.get("material", "petg"))
        if self.stiffness_law(family) is not None:
            return self.segment_stiffness(family, p), f"law:{family}"
        if self._get("joint_stiffness_nmm_per_rad", family):
            return self.joint_stiffness(family, mat), f"table:{family}"
        warnings.warn(f"{family}: no tilt-stiffness law or table entry in params.yaml; "
                      f"placeholder {PASSIVE_WRIST_K_NMM} N mm/rad", stacklevel=2)
        return PASSIVE_WRIST_K_NMM, "placeholder"

    def buckle_ring_law(self, p: dict) -> dict[str, float]:
        """Two-branch tilt law of one hinge of `wrist_buckle_ring` (params.yaml
        `joint_stiffness_law.wrist_buckle_ring`): `WristBuckleRingCAD.buckle_model` with the
        modulus of the ring material and the law's `factor` (it scales the stiffness and the
        buckling moment together, as in the template), the compliant branch
        `post_buckle_ratio` x the stiff one. N mm/rad, N mm and degrees."""
        from biogripper.compiler.cad.buckle_ring import WristBuckleRingCAD

        law = self.stiffness_law("wrist_buckle_ring") or {}
        f = _leaf(law.get("factor"))[0]
        r = _leaf(law.get("post_buckle_ratio"))[0]
        f = 1.0 if f is None else f
        r = 0.1 if r is None else r
        bm = WristBuckleRingCAD().buckle_model(p, self.modulus_mpa(str(p.get("material", "tpu95a"))), f)
        k = bm["k_tilt_nmm_rad"]
        return {"k_stiff_nmm_per_rad": k, "k_soft_nmm_per_rad": r * k, "post_buckle_ratio": r,
                "threshold_nmm": bm["threshold_nmm"], "threshold_deg": bm["threshold_deg"], "factor": f}

    def wrist_tendon_force(self, servo: str, drum_radius_mm: float) -> float:
        """Maximum pull of each tendon of a `wrist` pair (w_act_a, w_act_b), N: the drive
        servo's stall torque at its supply voltage over the drum radius (`WristCAD.drive`,
        docs/decisions/2026-10-21-wrist-drive-sim.md). A `wrist_tendon_force_n` leaf in
        params.yaml (a fitted current limit, say) overrides it; the fixed 30 N default of
        2026-10-14 is gone."""
        v, _ = _leaf(self._get("wrist_tendon_force_n"))
        if v is not None:
            return v
        return self.servo(servo).stall_torque_nm / (float(drum_radius_mm) / 1000.0)

    def wrist_axial_law(self, family: str, p: dict | None = None) -> dict[str, float]:
        """Axial constant-force law of a passive wrist (`wrist_axial_force.<family>`): plateau
        force N, onset, end and stop strains, densification stiffness ratio, damping N s/m.
        With the brick's effective parameters `p` and a `plateau_law` entry, the plateau
        scales from `plateau_n` (the reference module's force) with the geometry
        (`waterbomb_plateau_n`)."""
        law = {k: self._value(v, "wrist_axial_force", family, k) for k, v in AXIAL_DEFAULTS.items()}
        pl = self._get("wrist_axial_force", family, "plateau_law")
        if p is not None and isinstance(pl, dict) and family == "wrist_waterbomb":
            law["plateau_n"] = self.waterbomb_plateau_n(p, law["plateau_n"], pl)
        return law

    def waterbomb_plateau_n(self, p: dict, f_ref: float, pl: dict) -> float:
        """Plateau force of a waterbomb ring, N: f_ref x (S(p) / S(ref)) x (d / d_ref)^a, where
        S is the ring's plate-and-hinge axial stiffness (`waterbomb_ring`) evaluated at the
        reference protrusion d_ref (so crease, facet, panels, height, base and taper act through
        the crease and facet mechanics), and the protrusion d enters through the exponent a
        fitted to the source's two TPU modules (Ni 2025: 15 N at 2.25 mm, 20 N at 3.0 mm)."""
        ref = {k: float(_leaf(v)[0] if isinstance(v, dict) else v) for k, v in (pl.get("reference") or {}).items()}
        a = _leaf(pl.get("protrusion_exponent"))[0]
        a = 1.0 if a is None else a
        E = self.modulus_mpa(str(p.get("material", "tpu95a")))
        d_ref = ref.get("protrusion_mm", 3.0)
        s_p = waterbomb_ring(E, {**p, "protrusion_mm": d_ref})["axial_n_per_mm"]
        s_ref = waterbomb_ring(E, ref)["axial_n_per_mm"]
        d = float(p.get("protrusion_mm", d_ref))
        return f_ref * s_p / s_ref * (d / d_ref) ** a

    def host(self, name: str, key: str, default: float) -> float:
        return self._value(default, "hosts", name, key)

    def servo(self, name: str) -> ServoModel:
        ds = (self.servo_data.get("servos") or {}).get(name)
        if ds is None:
            raise KeyError(f"servo {name!r} not in {SERVOS_PATH}")
        over = self._get("servos", name) or {}
        sources: dict[str, str] = {}

        def pick(key: str, datasheet: float | None) -> float:
            v, src = _leaf(over.get(key))
            if v is not None:
                sources[key] = src or "default"
                return v
            if datasheet is None:
                raise KeyError(f"servo {name}: no value for {key}")
            sources[key] = "datasheet"
            return float(datasheet)

        supply = float(ds["supply_v"])

        def at_supply(table: dict) -> float:
            for k, v in table.items():
                if abs(float(k) - supply) < 1e-6:
                    return float(v)
            raise KeyError(f"servo {name}: no entry at {supply} V")

        stall = pick("stall_torque_nm", at_supply(ds["stall_torque_nm"]))
        rpm = pick("no_load_speed_rpm", at_supply(ds["no_load_speed_rpm"]))
        mass = pick("mass_g", ds.get("mass_g")) / 1000.0
        body = tuple(float(x) / 1000.0 for x in ds.get("body_mm", [20.0, 34.0, 26.0]))
        return ServoModel(
            name=name,
            stall_torque_nm=stall,
            no_load_speed_rad_s=rpm * 2 * math.pi / 60.0,
            mass_kg=mass,
            body_m=body,  # type: ignore[arg-type]
            kp_nm_per_rad=pick("kp_nm_per_rad", None),
            armature_kgm2=pick("armature_kgm2", None),
            supply_v=supply,
            sources=sources,
        )
