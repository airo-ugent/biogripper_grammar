"""Print-readiness critic (plan Task 22, spec section 6.4, decisions D6 and D7).

Hard rules in code, each naming the part and the number; Qwen only phrases the assembly guide
and never changes a number. A rule without its input is `pending`, never `pass`. The report's
status is `fail` when any rule fails, `warn` when none fails and at least one is pending (the
slice, the simulation, the frozen library, the fit classes, the guide), and `pass` only when
every rule passes; `ok` is true only for `pass`.

Rules (the `rule` field of each `RuleResult`):

- `library`: every brick in the BOM is in the frozen library (`grammar/library-v1.yaml`, Task
  23) and `printed_ok`. Before the freeze: `pending` while every brick is usable, `fail` for an
  unknown, `unavailable` or `pending_drawing` brick.
- `slice`, `support`, `dfm`: the slicer ran (`ok`); per part, support grams over net part grams
  under 0.20 for TPU and 0.40 for PLA and PETG (same material, so the mass ratio is the volume
  ratio); the DfM report (walls, overhang per profile, watertight) passed.
- `channels`, `cables`: in `channels.json` each segment's `*_out` port meets the next
  segment's `*_in` port of the same kind within 0.3 mm (tendon ports); every `dxl_*` segment's
  `cable_in` meets the previous segment's `cable_out` (segment 0 hands the cable to the root),
  and a servo wrist has both cable ports in its brick YAML. Tendon-only fingers pass `cables`
  trivially. Pin holes are not in `channels.json`; the compiler places them from the same
  pitches, so they are not checked here.
- `strip_ports` (2026-10-21): a `tpu_strip` tendon's diagonal plus 2 x 0.15 mm play
  (`effective.STRIP_PLAY_MM`) fits every round tendon port on its route: the segments' ports in
  `channels.json`, the root's and the tip's ports, the palm's tendon hole; on the spool's flat
  drum its width plus the play fits the drum width. The failing port is named. The spool's
  `mech_in` is read as the servo horn interface (`PORT_INTERFACES`), not as an M3 insert port.
- `strip_strain` (2026-10-21): each `tpu_strip` tendon on a spool, strain at the servo's stall
  pull (stall / (r + t / 2) over E w t, E from params.yaml with its source) at most
  `STRIP_STRAIN_LIMIT` (10 %); above it a warning (`pending`) until E is fitted, then `fail`.
- `coupler_stretch` (2026-11-04, only for a coupler with `tpu_strip` inputs): the stretch of each
  coupled strip at the servo row's per-tendon limit, 0.6 x stall / (r n), over the strip's
  axial stiffness E w t / L as the MJCF builds it (`build_mjcf.coupler_strip_springs`); the
  largest difference between two inputs against the yoke's `equalise_mm`. Over it a warning
  (`pending`) while E is a default, `fail` once E is fitted.
- `fits`: every printed material has measured pin and insert fit classes in
  `hardware/calibration/params.yaml` `fits` (Task 18); `pending` until that key exists.
- Budgets (`parts`, `inserts`, `printed_mass`, `total_mass`, `payload`, `print_time`): 60 parts,
  24 inserts, printed mass under 400 g, total mass with servos, tendons and inserts under 1 kg,
  total plus the heaviest target (I3, 90 g) within the UR5e's 5 kg, print time under 30 h. A
  single-finger build (no `mount` part) is checked against the validator's whole-design
  estimate when the design JSON is known; its own print time cannot stand for the gripper's,
  so `print_time` is then `pending`.
- `servo`: one row per servo. Spool: tendon force at the force target under
  0.6 x stall torque / spool moment arm (the radius; r + t / 2 on a strip's flat drum). `dxl_joint` / `dxl_wrist`: peak joint torque under
  0.6 x stall torque. Tendon wrist drive (`wrist_drive_servo`, 2026-10-21): each tendon's pull
  under 0.6 x stall torque / drum radius (`WristCAD.drive`), the load from the simulation row
  (`wrist_tendon_force_n`) or, `pending`, the static pull that holds the whole design, the I3
  target and 5 N at the TCP with the tool axis horizontal. Coupler (`hub_coupler_servo`,
  2026-10-21): each coupled tendon's force under 0.6 x stall torque / (spool radius x n coupled
  tendons), the MJCF's per-tendon share; the load and the pending rule as for a spool (largest
  over the coupled fingers). Stall torque at the servo's `supply_v` from `hardware/servos.yaml`. The
  load comes from the simulation row (`tendon_force_n`, scalar or per finger `{"f0": N}`;
  `dxl_peak_torque_nm` per actuator `{"f0_dxl1": Nm, "w_dxl": Nm}`). Without it a static
  estimate is reported and the rule stays `pending`: the force target (10 N total fingertip
  normal force, spec section 6.3) split over the fingers, acting at the fingertip of a straight
  finger, against the tendon moment arm of the MJCF builder (`height/2 - route.offset_mm` of
  segment 0, at least 1 mm); for a servo joint the same tip force times the length distal of it.
- `reach` (D6): every approach pose solved by IK on the UR5e at the platform height with the
  design's TCP offset (`validate.tcp_offset_mm`, `validate.reach_errors`). Until Task 20 lands
  the task set, the poses are placeholders (the validator's placeholder centre and four 1 cm
  offsets, shared by all twelve pairs); the detail says so. A simulation row with
  `reach_failures` (list of "pair pose k") replaces the IK check.
- `guide`: the assembly guide has no step reading `unknown`.

The `assembly-guide` job (`biogripper/agents/prompts/assembly_guide.md`) gets a template of
numbered steps built here from the BOM; every number and name in the guide comes from that
template. Qwen writes the how-to text of each step; a step whose text contains a number that is
not in the input is replaced by `unknown` (and so fails the `guide` rule).
"""
from __future__ import annotations

import itertools
import json
import pathlib
import re
from dataclasses import asdict, dataclass, field
from types import SimpleNamespace
from typing import Annotated, Any

import typer
import yaml

from biogripper.compiler.cad.base import INSERT_MASS_G
from biogripper.grammar.effective import INSERTS
from biogripper.grammar.validate import (
    HEAVIEST_TARGET_G,
    MAX_INSERTS,
    MAX_PARTS,
    PLACEHOLDER_POSES,
    PRINTED_MASS_MAX_G,
    TOTAL_MASS_MAX_G,
    UR5E_PAYLOAD_G,
)

SERVOS_YAML = pathlib.Path("hardware/servos.yaml")
CALIB_YAML = pathlib.Path("hardware/calibration/params.yaml")
LIBRARY_YAML = pathlib.Path("grammar/library-v1.yaml")
PRINTS_DIR = pathlib.Path("hardware/prints")

SUPPORT_MAX = {"tpu95a": 0.20, "pla": 0.40, "petg": 0.40}
CHANNEL_TOL_MM = 0.3
PRINT_TIME_MAX_H = 30.0
SERVO_MARGIN = 0.6
FORCE_TARGET_N = 10.0   # total fingertip normal force on the rigid test cylinder, spec section 6.3
MIN_ARM_MM = 1.0        # the MJCF builder's minimum tendon moment arm
TASK_PAIRS = ("S1", "S2", "S3", "S4", "I1", "I2", "I3", "I4", "M1", "M2", "M3", "M4")
PLACEHOLDER_JITTER_M = 0.01
GUIDE_NAME = "assembly-guide.md"
PRINTED_STATUS = "printed_ok"
USABLE = {"available", "printed_ok", "template"}
# ports whose YAML name is a misnomer, read here as the interface they are (Research Plan
# follow-up; the YAML and the validator's port names change with Task 22)
PORT_INTERFACES = {("spool", "mech_in"): "dxl_horn"}   # the spool sits on the servo horn, no insert
SERVO_PART = re.compile(r"^(?:f(\d+)_servo(\d+)|f(\d+)_seg(\d+)_servo|wrist_servo|(wrist_drive_servo)|(hub_coupler_servo))$")
# the tendon wrist's drive (2026-10-21, docs/decisions/2026-10-21-wrist-drive-sim.md): the static
# load is the whole design plus the heaviest target (I3) hanging at the TCP with the tool axis
# horizontal, plus the 5 N wiping force of the G1 wrist exit rule (spec section 4, "Wrist"), all
# at the TCP offset: an upper bound, since the gripper's own mass sits closer to the wrist
WRIST_WIPE_FORCE_N = 5.0
G_M_S2 = 9.81
# strip strain at the servo's stall pull (2026-10-21, docs/decisions/2026-10-21-strip-strain-warning.md):
# a warning above 10 %, inside the 6 to 12 % band that the verified card
# blk_half_cycle_carpal_ligament_straps gives as TPU 95A's elastic working range, where the
# MJCF's linear E w t / L strip is used. Until the strip coupon fits E (params.yaml
# `materials.tpu95a.modulus_mpa` with `source: fitted <date>`) the rule warns (`pending`) and
# never fails; with a fitted E it fails above the limit.
STRIP_STRAIN_LIMIT = 0.10


@dataclass
class RuleResult:
    rule: str
    status: str  # pass | fail | pending
    value: Any = None
    limit: Any = None
    detail: str = ""


@dataclass
class ReadinessReport:
    ok: bool
    rules: list[RuleResult] = field(default_factory=list)
    print_time_h: float | None = None
    finger_proof: str | None = None
    status: str = "warn"
    design_id: str | None = None
    scope: str = "design"
    summary: dict = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)

    def failing(self) -> list[str]:
        return sorted({r.rule for r in self.rules if r.status == "fail"})


def _get(obj: Any, key: str, default=None):
    if obj is None:
        return default
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


# ---------------------------------------------------------------- inputs


def load_servo_specs(path: str | pathlib.Path = SERVOS_YAML) -> dict[str, dict]:
    """{model key: {"stall_nm", "supply_v", "mass_g", "model"}} at each servo's `supply_v`."""
    data = yaml.safe_load(pathlib.Path(path).read_text())
    out = {}
    for key, s in (data.get("servos") or {}).items():
        v = float(s["supply_v"])
        table = {float(k): float(t) for k, t in s["stall_torque_nm"].items()}
        out[key] = {"stall_nm": table[v], "supply_v": v, "mass_g": s.get("mass_g"), "model": s.get("model")}
    return out


def load_library(path: str | pathlib.Path = LIBRARY_YAML) -> set[str] | None:
    """Brick names of the frozen library, or None if it is not frozen yet. Accepts a list, a
    mapping of names, or a mapping with a `bricks` list or mapping."""
    p = pathlib.Path(path)
    if not p.exists():
        return None
    data = yaml.safe_load(p.read_text())
    if isinstance(data, dict) and "bricks" in data:
        data = data["bricks"]
    if isinstance(data, dict):
        return set(data)
    return {b["name"] if isinstance(b, dict) else str(b) for b in data or []}


def load_fits(path: str | pathlib.Path = CALIB_YAML) -> dict | None:
    p = pathlib.Path(path)
    if not p.exists():
        return None
    return (yaml.safe_load(p.read_text()) or {}).get("fits")


def find_finger_proof(design_id: str | None, prints_dir: str | pathlib.Path = PRINTS_DIR) -> str | None:
    """The first confirmed `finger_proof` print job of this design in the print log."""
    if not design_id:
        return None
    for f in sorted(pathlib.Path(prints_dir).glob("*.yaml")):
        try:
            log = yaml.safe_load(f.read_text()) or {}
        except yaml.YAMLError:
            continue
        if (str(log.get("design_id")) == design_id and log.get("print_class") == "finger_proof"
                and log.get("status") == "confirmed_ok"):
            return str(log.get("job") or f.stem)
    return None


def placeholder_poses() -> dict[str, list]:
    """Five placeholder approach poses (the validator's placeholder centre and +-1 cm in x and
    y, tool pointing down), one set standing in for all twelve pairs until Task 20."""
    (centre, approach), = PLACEHOLDER_POSES["fixed"]
    x, y, z = centre
    j = PLACEHOLDER_JITTER_M
    pts = [(x, y, z), (x + j, y, z), (x - j, y, z), (x, y + j, z), (x, y - j, z)]
    return {"placeholder": [(p, approach) for p in pts]}


# ---------------------------------------------------------------- rules


def _bricks_in(compile_res) -> list[str]:
    seen: list[str] = []
    for row in _get(compile_res, "bom") or []:
        b = _get(row, "brick")
        if b and b != "interface" and b not in seen:
            seen.append(b)
    for p in _get(compile_res, "parts") or []:
        b = _get(p, "brick")
        if b and b not in seen:
            seen.append(b)
    return seen


def rule_library(compile_res, library: set[str] | None, reg: dict | None) -> list[RuleResult]:
    bricks = _bricks_in(compile_res)
    reg = reg or {}
    if library is not None:
        out = [b for b in bricks if b not in library]
        not_ok = [f"{b} ({reg[b].status})" for b in bricks if b in reg and reg[b].status != PRINTED_STATUS]
        if out or not_ok:
            return [RuleResult("library", "fail", len(out) + len(not_ok), 0,
                               "; ".join(filter(None, [
                                   f"not in the frozen library: {', '.join(out)}" if out else "",
                                   f"not printed_ok: {', '.join(not_ok)}" if not_ok else ""])))]
        return [RuleResult("library", "pass", len(bricks), None, f"{len(bricks)} bricks, all in the frozen library and printed_ok")]
    bad = [f"{b} (unknown brick)" for b in bricks if b not in reg]
    bad += [f"{b} ({reg[b].status})" for b in bricks if b in reg and reg[b].status not in USABLE]
    if bad:
        return [RuleResult("library", "fail", len(bad), 0, f"unusable bricks: {', '.join(bad)}")]
    statuses = ", ".join(f"{b} {reg[b].status}" for b in bricks if b in reg)
    return [RuleResult("library", "pending", None, None,
                       f"library-v1 not frozen yet (Task 23); statuses: {statuses}")]


def rule_slice(slice_res) -> list[RuleResult]:
    if slice_res is None:
        return [RuleResult("slice", "pending", None, "ok", "no slice result"),
                RuleResult("support", "pending", None, None, "no slice result")]
    st = _get(slice_res, "status")
    rules = []
    if st == "ok":
        rules.append(RuleResult("slice", "pass", st, "ok", f"{_get(slice_res, 'grams', 0):.1f} g filament"))
    elif st == "unavailable":
        return [RuleResult("slice", "pending", st, "ok", f"slicer unavailable: {_get(slice_res, 'reason', '')}"),
                RuleResult("support", "pending", None, None, "slicer unavailable")]
    else:
        rules.append(RuleResult("slice", "fail", st, "ok", f"slicer {st}: {_get(slice_res, 'reason', '')}"))
    per_part = _get(slice_res, "per_part") or []
    by_mat: dict[str, list[tuple[float, str]]] = {}
    for row in per_part:
        grams, sup = float(_get(row, "grams", 0) or 0), float(_get(row, "support_g", 0) or 0)
        mat = str(_get(row, "material", "pla"))
        frac = sup / max(grams - sup, 1e-6) if grams > 0 else 0.0
        by_mat.setdefault(mat, []).append((frac, str(_get(row, "part"))))
    if not by_mat:  # totals only
        grams, sup = float(_get(slice_res, "grams", 0) or 0), float(_get(slice_res, "support_g", 0) or 0)
        if grams <= 0:
            return [*rules, RuleResult("support", "pending", None, None, "no per-part slice figures")]
        by_mat["pla"] = [(sup / max(grams - sup, 1e-6), "all parts (totals, material unknown)")]
    for mat, rows in sorted(by_mat.items()):
        lim = SUPPORT_MAX.get(mat, 0.40)
        bad = [(f, n) for f, n in rows if f >= lim]
        worst = max(rows)
        if bad:
            rules.append(RuleResult("support", "fail", round(max(bad)[0], 3), lim,
                                    f"{mat}: support over {lim:.0%} of part mass on "
                                    + ", ".join(f"{n} {f:.0%}" for f, n in sorted(bad, reverse=True))))
        else:
            rules.append(RuleResult("support", "pass", round(worst[0], 3), lim,
                                    f"{mat}: worst {worst[1]} {worst[0]:.1%} of part mass, limit {lim:.0%}"))
    return rules


def rule_dfm(dfm: dict | None) -> list[RuleResult]:
    if dfm is None:
        return [RuleResult("dfm", "pending", None, "pass", "no DfM report")]
    st = _get(dfm, "status")
    reasons = "; ".join(_get(dfm, "reasons") or [])
    if st == "pass":
        return [RuleResult("dfm", "pass", st, "pass", "walls, overhang and watertightness within the profiles")]
    if st == "fail":
        return [RuleResult("dfm", "fail", st, "pass", reasons)]
    return [RuleResult("dfm", "pending", st, "pass", reasons or f"DfM status {st}")]


def _dist(a, b) -> float:
    return sum((float(x) - float(y)) ** 2 for x, y in zip(a, b, strict=True)) ** 0.5


def rule_channels(channels: dict | None, compile_res=None, reg: dict | None = None) -> list[RuleResult]:
    if channels is None:
        return [RuleResult("channels", "pending", None, CHANNEL_TOL_MM, "no channels.json"),
                RuleResult("cables", "pending", None, CHANNEL_TOL_MM, "no channels.json")]
    t_bad, t_worst, t_n = [], 0.0, 0
    c_bad, c_n = [], 0
    for fing in _get(channels, "fingers") or []:
        segs = _get(fing, "segments") or []
        for a, b in itertools.pairwise(segs):
            outs = {p["name"][:-4]: p for p in a.get("ports", []) if p["name"].endswith("_out")}
            ins = {p["name"][:-3]: p for p in b.get("ports", []) if p["name"].endswith("_in")}
            for stem, pin in ins.items():
                kind = "cables" if stem == "cable" else "channels"
                pout = outs.get(stem)
                if kind == "cables":
                    c_n += 1
                    if pout is None:
                        c_bad.append(f"{b['part']} cable_in meets {a['part']} without cable_out")
                        continue
                else:
                    if pout is None:  # a tendon_in with no tendon_out before it: route ends
                        t_bad.append(f"{b['part']} {stem}_in meets {a['part']} without {stem}_out")
                        continue
                    t_n += 1
                gap = _dist(pout["point"], pin["point"])
                if pout.get("kind") != pin.get("kind"):
                    (c_bad if kind == "cables" else t_bad).append(
                        f"{a['part']} {stem}_out {pout.get('kind')} does not fit {b['part']} {stem}_in {pin.get('kind')}")
                elif gap > CHANNEL_TOL_MM:
                    (c_bad if kind == "cables" else t_bad).append(
                        f"{a['part']} {stem}_out to {b['part']} {stem}_in gap {gap:.2f} mm")
                if kind == "channels":
                    t_worst = max(t_worst, gap)
    rules = []
    if t_bad:
        rules.append(RuleResult("channels", "fail", round(t_worst, 3), CHANNEL_TOL_MM, "; ".join(t_bad)))
    else:
        rules.append(RuleResult("channels", "pass", round(t_worst, 3), CHANNEL_TOL_MM,
                                f"{t_n} tendon port joints, worst gap {t_worst:.3f} mm"))
    # a servo wrist: its brick must carry both cable ports (its ports are not in channels.json)
    reg = reg or {}
    for row in _get(compile_res, "bom") or []:
        if _get(row, "part") == "wrist_servo":
            w = _get(row, "brick")
            ports = reg[w].ports if w in reg else {}
            c_n += 1
            if not (ports.get("cable_in") and ports.get("cable_out")):
                c_bad.append(f"wrist {w} lacks cable_in or cable_out")
    if c_bad:
        rules.append(RuleResult("cables", "fail", len(c_bad), 0, "; ".join(c_bad)))
    elif c_n:
        rules.append(RuleResult("cables", "pass", c_n, None, f"{c_n} servo cable joints continuous"))
    else:
        rules.append(RuleResult("cables", "pass", 0, None, "no servo cables in the chain (tendon-only)"))
    return rules


def interface_of(brick: str, port: str, reg: dict | None) -> str | None:
    """The interface a brick's port is read as here: the YAML's port name, except where the
    YAML name is a known misnomer (`PORT_INTERFACES`: the spool's `mech_in` sits on the servo
    horn, not on an M3 insert; the YAML keeps the name until the port validators get a horn
    interface, Task 22)."""
    if (brick, port) in PORT_INTERFACES:
        return PORT_INTERFACES[(brick, port)]
    spec = (reg or {}).get(brick)
    return spec.ports.get(port) if spec is not None else None


def _strip_route_ports(design, reg: dict, i: int, k: int) -> tuple[list[tuple[str, float]], list[str]]:
    """Tendon ports of finger i's strip tendon k outside the segments, as the compiler builds
    them (`assemble.compile_design`): the root's and the tip's channel ports from their templates
    with the compiler's context, the palm's tendon hole (`PalmCAD.tendon_hole_mm`) and the spool's
    flat drum (its width, the strip's entry on the horn-mounted spool). Returns ((label, mm), ...)
    and the ports that could not be read."""
    from biogripper.compiler.cad.base import load_cad
    from biogripper.grammar.effective import (
        finger_context,
        spool_context,
        tip_section_mm,
        with_context,
    )

    f = design.fingers[i]
    ctx = finger_context(f, reg)
    ch = ctx["ch"]
    w_last, h_last = tip_section_mm(f, reg)
    out, missing = [], []
    for name, brick, extra in (
            (f"f{i}_root", f.root, {"seg_height_mm": ctx["seg_h"], "channel_mm": ch}),
            (f"f{i}_tip", f.tip, {"width_mm": w_last, "height_mm": h_last, "channel_mm": ch})):
        try:
            cad = load_cad(reg[brick.type])
            ports = cad.channel_ports(with_context(brick, reg, extra)) if hasattr(cad, "channel_ports") else []
        except Exception as e:  # noqa: BLE001  a template error leaves the port unread
            missing.append(f"{name} ({e.__class__.__name__})")
            continue
        for p in ports:
            if p.get("kind") == "tendon" and "diameter_mm" in p:
                out.append((f"{name} {p['name']}", float(p["diameter_mm"])))
    if design.hub is not None and design.hub.type == "palm":
        # the hole the compiler cuts under root i (2026-10-21, cad-engineer: a strip route
        # widens it, docs/decisions/2026-10-21-palm-strip-hole.md)
        from biogripper.compiler.cad.hub import PalmCAD
        from biogripper.grammar.effective import hub_context

        hp = with_context(design.hub, reg, hub_context(design, reg))
        out.append((f"hub tendon hole of f{i}_root", PalmCAD().tendon_hole_mm(hp, i)))
    t = f.tendons[k]
    if t.actuator.type == "spool":
        from biogripper.compiler.cad.actuator import SpoolCAD

        sp = SpoolCAD().dims(with_context(t.actuator, reg, spool_context(with_context(t.route, reg, {}))))
        horn = interface_of("spool", "mech_in", reg)
        label = f"f{i}_spool{k} drum ({sp['pulley']} pulley, on the {horn} interface)"
        out.append((label, float(sp["drum_h"]) if sp["pulley"] == "flat" else 0.0))
    return out, missing


def rule_strip_ports(channels: dict | None, design=None, reg: dict | None = None) -> list[RuleResult]:
    """`strip_ports` (2026-10-21, docs/decisions/2026-10-21-strip-port-readiness.md): a
    `tpu_strip` tendon (w x t from `channels.json` `strip_tendons`, the compile's
    `strip_section_mm`) passes a round tendon port of diameter D only if its diagonal plus the
    play on both sides fits, sqrt(w^2 + t^2) + 2 x STRIP_PLAY_MM <= D; on the spool's flat drum
    it lies flat, so there the width plus the play must fit the drum width. Checked on every
    segment's tendon port in `channels.json`, the root's and the tip's ports, the palm's tendon
    hole and the spool drum; the failing ports are named with their diameter."""
    from biogripper.grammar.effective import STRIP_PLAY_MM

    if channels is None:
        return [RuleResult("strip_ports", "pending", None, None, "no channels.json")]
    strips = [(fing, s) for fing in _get(channels, "fingers") or [] for s in fing.get("strip_tendons") or []]
    if not strips:
        return [RuleResult("strip_ports", "pass", 0, None, "no tpu_strip tendon")]
    bad, notes, n_ports, worst = [], [], 0, None
    for fing, s in strips:
        i, k = int(fing["finger"]), int(s["tendon"])
        w, t = (float(x) for x in s["section_mm"])
        need = (w * w + t * t) ** 0.5 + 2 * STRIP_PLAY_MM
        need_flat = w + 2 * STRIP_PLAY_MM
        ports = [(f"{seg['part']} {p['name']}", float(p["diameter_mm"]))
                 for seg in fing.get("segments") or [] for p in seg.get("ports") or []
                 if p.get("kind") == "tendon" and "diameter_mm" in p]
        if design is not None and reg:
            extra, missing = _strip_route_ports(design, reg, i, k)
            ports += extra
            if missing:
                notes.append(f"f{i} tendon {k}: not read: {', '.join(missing)}")
        else:
            notes.append(f"f{i} tendon {k}: root, tip, palm and spool not checked (no design)")
        head = f"f{i} tendon {k} strip {w:g} x {t:g} mm"
        for label, dia in ports:
            n_ports += 1
            req = need_flat if "drum" in label else need
            margin = dia - req
            worst = margin if worst is None else min(worst, margin)
            if margin < -1e-9:
                what = "width" if "drum" in label else "diagonal"
                bad.append(f"{head}: {label} {dia:.2f} mm < {what} + 2 x {STRIP_PLAY_MM} mm play = {req:.2f} mm")
    if bad:
        return [RuleResult("strip_ports", "fail", round(worst, 3), 0.0, "; ".join(bad + notes))]
    detail = f"{len(strips)} strip tendons through {n_ports} ports, smallest margin {worst:.2f} mm" if worst is not None \
        else f"{len(strips)} strip tendons, no port read"
    if notes:
        return [RuleResult("strip_ports", "pending", None if worst is None else round(worst, 3), 0.0,
                           detail + "; " + "; ".join(notes))]
    return [RuleResult("strip_ports", "pass", round(worst, 3), 0.0, detail)]


def rule_fits(compile_res, fits: dict | None) -> list[RuleResult]:
    mats = sorted({str(_get(p, "material")) for p in _get(compile_res, "parts") or []})
    if not fits:
        return [RuleResult("fits", "pending", None, None,
                           f"no measured fit classes in {CALIB_YAML} `fits` yet (Task 18) for {', '.join(mats)}")]
    missing = [m for m in mats if not (isinstance(fits.get(m), dict) and {"pin", "insert"} <= set(fits[m]))]
    if missing:
        return [RuleResult("fits", "fail", len(missing), 0, f"no pin and insert fit class for {', '.join(missing)}")]
    return [RuleResult("fits", "pass", len(mats), None, f"fit classes measured for {', '.join(mats)}")]


def _servo_rows(compile_res) -> list[tuple[str, str, str]]:
    """(BOM part, servo model, kind) where kind is spool | joint | wrist (`dxl_wrist`) |
    wrist_drive (the `wrist` tendon pair's servo on its drum) | coupler (the `coupler`'s servo,
    one spool shared by the coupled tendons)."""
    out = []
    for row in _get(compile_res, "bom") or []:
        m = SERVO_PART.match(str(_get(row, "part")))
        if m:
            kind = ("spool" if m.group(1) is not None else "joint" if m.group(3) is not None
                    else "wrist_drive" if m.group(5) is not None
                    else "coupler" if m.group(6) is not None else "wrist")
            out.append((m.group(0), str(_get(row, "material")), kind))
    return out


def _finger_static(design, reg, i: int) -> dict | None:
    """Per-finger data of the static estimate from the design: finger length, segment pitches,
    tendon moment arm of segment 0, spool radius of tendon 0."""
    if design is None or reg is None or i >= len(design.fingers):
        return None
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.effective import first_segment_height_mm, segment_params

    f = design.fingers[i]
    sp = segment_params(f, reg)
    pitches = [float(p.get("pitch_mm", 8.0)) for p in sp]
    h0 = first_segment_height_mm(f, reg, sp)   # built proximal face (2026-10-27)
    out = {"pitches": pitches, "length_mm": sum(pitches), "arm_mm": None, "spool_r_mm": None}
    if f.tendons:
        t = f.tendons[0]
        rp = with_defaults(t.route, reg[t.route.type]) if t.route.type in reg else dict(t.route.params)
        if h0 is not None:
            out["arm_mm"] = max(float(h0) / 2 - float(rp.get("offset_mm", 3.0)), MIN_ARM_MM)
        if t.actuator.type in reg:
            out["spool_r_mm"] = float(with_defaults(t.actuator, reg[t.actuator.type]).get("spool_radius_mm", 10.0))
            if t.actuator.type == "spool" and str(rp.get("tendon")) == "tpu_strip":
                from biogripper.grammar.effective import spool_context

                # the strip's centre line on the flat drum (SpoolCAD dims r_eff)
                out["strip_t_mm"] = float(spool_context(rp)["strip_t_mm"])
    return out


def _per_finger(value, i: int):
    if isinstance(value, dict):
        return value.get(f"f{i}", value.get(str(i)))
    return value


def rule_servo(compile_res, sim_row: dict | None, servo_specs: dict, design=None, reg=None) -> list[RuleResult]:
    rows = _servo_rows(compile_res)
    if not rows:
        return [RuleResult("servo", "pass", None, None, "no servo in the build (host-driven)")]
    n_fingers = len(design.fingers) if design is not None else None
    tip_n = FORCE_TARGET_N / n_fingers if n_fingers else None
    sim_t = _get(sim_row, "tendon_force_n")
    sim_q = _get(sim_row, "dxl_peak_torque_nm") or {}
    out = []
    for part, model, kind in rows:
        spec = servo_specs.get(model)
        if spec is None:
            out.append(RuleResult("servo", "fail", None, None, f"{part}: servo {model} not in {SERVOS_YAML}"))
            continue
        stall = float(spec["stall_nm"])
        m = SERVO_PART.match(part)
        if kind == "spool":
            i = int(m.group(1))
            fs = _finger_static(design, reg, i)
            r_mm = fs["spool_r_mm"] if fs and fs["spool_r_mm"] else None
            r_note, r_txt = "", None
            if r_mm is not None and fs.get("strip_t_mm"):
                r_txt = (f"spool r {r_mm:g} mm + strip t / 2 {fs['strip_t_mm'] / 2:g} mm = "
                         f"{r_mm + fs['strip_t_mm'] / 2:g} mm moment arm (flat drum)")
                r_mm += fs["strip_t_mm"] / 2
            if r_mm is None:
                r_mm = float(reg["spool"].params["spool_radius_mm"].default) if reg and "spool" in reg else 10.0
                r_note = " (spool radius: YAML default, design not given)"
            limit = SERVO_MARGIN * stall / (r_mm / 1000.0)
            load = _per_finger(sim_t, i)
            head = (f"{part} {model} {stall} N m at {spec['supply_v']} V, {r_txt or f'spool r {r_mm:g} mm'}: "
                    f"limit {limit:.1f} N{r_note}")
            if load is not None:
                st = "pass" if float(load) < limit else "fail"
                out.append(RuleResult("servo", st, round(float(load), 2), round(limit, 2),
                                      f"{head}; simulated tendon force {float(load):.1f} N"))
            elif fs and fs["arm_mm"] and tip_n:
                est = tip_n * fs["length_mm"] / fs["arm_mm"]
                side = "under" if est < limit else "OVER"
                out.append(RuleResult("servo", "pending", round(est, 2), round(limit, 2),
                                      f"{head}; static estimate {est:.1f} N ({side} the limit: {tip_n:.2f} N at the tip of "
                                      f"a {fs['length_mm']:.0f} mm finger, moment arm {fs['arm_mm']:.2f} mm); "
                                      "simulated tendon force needed"))
            else:
                out.append(RuleResult("servo", "pending", None, round(limit, 2),
                                      f"{head}; no simulated tendon force and no design for a static estimate"))
            continue
        if kind == "wrist_drive":
            out.append(_wrist_drive_rule(part, model, spec, sim_row, design, reg))
            continue
        if kind == "coupler":
            out.append(_coupler_rule(part, model, spec, sim_t, tip_n, design, reg))
            continue
        # direct-drive servo brick
        act = f"f{int(m.group(3))}_dxl{int(m.group(4))}" if kind == "joint" else "w_dxl"
        limit = SERVO_MARGIN * stall
        load = sim_q.get(act) if isinstance(sim_q, dict) else None
        head = f"{part} ({act}) {model} {stall} N m at {spec['supply_v']} V: limit {limit:.3f} N m"
        if load is not None:
            st = "pass" if float(load) < limit else "fail"
            out.append(RuleResult("servo", st, round(float(load), 4), round(limit, 4),
                                  f"{head}; simulated peak torque {float(load):.3f} N m"))
            continue
        est = None
        if kind == "joint" and tip_n:
            fs = _finger_static(design, reg, int(m.group(3)))
            if fs:
                est = tip_n * sum(fs["pitches"][int(m.group(4)):]) / 1000.0
        if est is not None:
            side = "under" if est < limit else "OVER"
            out.append(RuleResult("servo", "pending", round(est, 4), round(limit, 4),
                                  f"{head}; static estimate {est:.3f} N m ({side} the limit: {tip_n:.2f} N at the tip); "
                                  "simulated peak torque needed"))
        else:
            out.append(RuleResult("servo", "pending", None, round(limit, 4), f"{head}; simulated peak torque needed"))
    return out


def _coupler_drive(design, reg) -> dict:
    """The coupler's spool radius and the number n of coupled tendons as the compiler emits it
    (the first coupled tendon's parameters, `inputs` = n) and the coupled fingers; the YAML
    defaults (`inputs`, `spool_radius_mm`) without a design."""
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.schema import Brick

    if design is not None and reg is not None and "coupler" in reg:
        from biogripper.grammar.effective import coupler_tendons, with_context

        coupled = coupler_tendons(design)
        if coupled:
            cp = with_context(coupled[0].actuator, reg, {"inputs": len(coupled)})
            fingers = sorted({i for i, f in enumerate(design.fingers) for t in f.tendons
                              if t.actuator.type == "coupler"})
            return {"r_mm": float(cp.get("spool_radius_mm", 10.0)), "n": len(coupled),
                    "fingers": fingers, "note": ""}
    if reg is not None and "coupler" in reg:
        cp = with_defaults(Brick(type="coupler"), reg["coupler"])
        return {"r_mm": float(cp.get("spool_radius_mm", 10.0)), "n": int(cp.get("inputs", 3)),
                "fingers": None, "note": " (spool radius and inputs: YAML defaults, design not given)"}
    return {"r_mm": 10.0, "n": 3, "fingers": None,
            "note": " (spool radius 10 mm and 3 inputs assumed: no design, no registry)"}


def _coupler_rule(part: str, model: str, spec: dict, sim_t, tip_n: float | None, design, reg) -> RuleResult:
    """`servo` row of the coupler (2026-10-21, docs/decisions/2026-10-21-readiness-coupler-servo.md):
    one servo and one spool pull every coupled tendon through the floating yoke, so each tendon's
    limit is 0.6 x stall / (r n), the MJCF's stall / (r n) per tendon at the 0.6 margin. The
    simulated tendon force (`tendon_force_n`, the largest over the coupled fingers) decides;
    without it the spool rule's static estimate (the force target's share at the fingertip of a
    straight finger over the tendon moment arm, the largest over the coupled fingers) is
    reported, `pending`, as for `wrist_drive_servo`."""
    stall = float(spec["stall_nm"])
    c = _coupler_drive(design, reg)
    r_mm, n = c["r_mm"], c["n"]
    limit = SERVO_MARGIN * stall / (r_mm / 1000.0) / n
    head = (f"{part} {model} {stall} N m at {spec['supply_v']} V, spool r {r_mm:g} mm shared by {n} tendons: "
            f"limit {limit:.1f} N per tendon{c['note']}")
    fingers = c["fingers"]
    if sim_t is not None:
        if isinstance(sim_t, dict):
            idx = fingers if fingers is not None else range(len(sim_t))
            loads = {i: _per_finger(sim_t, i) for i in idx}
            loads = {i: float(v) for i, v in loads.items() if v is not None}
        else:
            loads = {-1: float(sim_t)}
        if loads:
            i, load = max(loads.items(), key=lambda kv: kv[1])
            who = f" (f{i})" if i >= 0 else ""
            st = "pass" if load < limit else "fail"
            return RuleResult("servo", st, round(load, 2), round(limit, 2),
                              f"{head}; simulated tendon force {load:.1f} N{who}")
    est = None
    if fingers and tip_n:
        for i in fingers:
            fs = _finger_static(design, reg, i)
            if fs and fs["arm_mm"]:
                e = tip_n * fs["length_mm"] / fs["arm_mm"]
                if est is None or e > est[1]:
                    est = (i, e, fs)
    if est is None:
        return RuleResult("servo", "pending", None, round(limit, 2),
                          f"{head}; no simulated tendon force and no design for a static estimate")
    i, e, fs = est
    side = "under" if e < limit else "OVER"
    return RuleResult("servo", "pending", round(e, 2), round(limit, 2),
                      f"{head}; static estimate {e:.1f} N on f{i} ({side} the limit: {tip_n:.2f} N at the tip of a "
                      f"{fs['length_mm']:.0f} mm finger, moment arm {fs['arm_mm']:.2f} mm); simulated tendon force needed")


def _wrist_drive_static(design, reg) -> dict | None:
    """The tendon wrist's drive and the pull that holds the static load (`WRIST_WIPE_FORCE_N`
    comment): drum radius and the pair's arm from `WristCAD.drive` with the compiler's hub
    diameter, moment = ((whole design + I3) g + 5 N) x TCP offset, pull = moment / arm."""
    if design is None or reg is None or design.wrist is None or design.wrist.type != "wrist":
        return None
    from biogripper.compiler.cad.wrist import WristCAD
    from biogripper.grammar.effective import brick_contexts
    from biogripper.grammar.validate import validate

    p = brick_contexts(design, reg, antagonists=False).get(id(design.wrist))
    if p is None:
        return None
    g = WristCAD().drive(p)
    v = validate(design, reg, geometry=False)
    load_n = (v.mass_total_g + HEAVIEST_TARGET_G) / 1000.0 * G_M_S2 + WRIST_WIPE_FORCE_N
    moment = load_n * v.tcp_offset_mm / 1000.0
    return {**g, "mass_total_g": v.mass_total_g, "tcp_mm": v.tcp_offset_mm, "load_n": load_n,
            "moment_needed_nm": moment, "pull_needed_n": moment / (g["arm_mm"] / 1000.0)}


def _wrist_drive_rule(part: str, model: str, spec: dict, sim_row: dict | None, design, reg) -> RuleResult:
    """`servo` row of a tendon wrist's drive (2026-10-21): each tendon's pull under
    0.6 x stall torque / drum radius (`WristCAD.drive`: 7.0 mm on the XL330 and XC330 horn,
    11.5 mm on the XM430). The simulated pull (`wrist_tendon_force_n`, the larger of the pair)
    decides; without it the static estimate of `_wrist_drive_static` is reported, `pending`."""
    from biogripper.compiler.cad.wrist import drum_radius_mm

    stall = float(spec["stall_nm"])
    r_mm = drum_radius_mm(model)
    limit = SERVO_MARGIN * stall / (r_mm / 1000.0)
    head = f"{part} {model} {stall} N m at {spec['supply_v']} V, drum r {r_mm:g} mm: limit {limit:.1f} N"
    load = _get(sim_row, "wrist_tendon_force_n")
    if load is not None:
        st = "pass" if float(load) < limit else "fail"
        return RuleResult("servo", st, round(float(load), 2), round(limit, 2),
                          f"{head}; simulated wrist tendon pull {float(load):.1f} N")
    try:
        est = _wrist_drive_static(design, reg)
    except Exception as e:  # noqa: BLE001  a template error leaves the estimate out
        est = None
        head += f" (no static estimate: {e.__class__.__name__})"
    if est is None:
        return RuleResult("servo", "pending", None, round(limit, 2), f"{head}; simulated wrist tendon pull needed")
    side = "under" if est["pull_needed_n"] < limit else "OVER"
    return RuleResult("servo", "pending", round(est["pull_needed_n"], 2), round(limit, 2),
                      f"{head}; static estimate {est['pull_needed_n']:.1f} N ({side} the limit: "
                      f"({est['mass_total_g']:.0f} g design + {HEAVIEST_TARGET_G:.0f} g target) x g + "
                      f"{WRIST_WIPE_FORCE_N:g} N at the {est['tcp_mm']:.0f} mm TCP, {est['moment_needed_nm']:.3f} N m, "
                      f"tendon arm {est['arm_mm']:.2f} mm); simulated wrist tendon pull needed")


def rule_strip_strain(design=None, reg: dict | None = None, servo_specs: dict | None = None,
                      cal=None, channels: dict | None = None) -> list[RuleResult]:
    """`strip_strain` (2026-10-21, docs/decisions/2026-10-21-strip-strain-warning.md): the strain
    of each `tpu_strip` tendon on a spool at the servo's stall pull, stall / (r + t / 2) over
    E w t (section from the route's channel, `effective.spool_context`; E from params.yaml
    `materials.tpu95a.modulus_mpa`), against `STRIP_STRAIN_LIMIT`. Above it: `pending` (a
    warning) while E has `source: default`, `fail` once E is fitted. A strip on the coupler
    (2026-11-04) takes its share stall / (r n) of the coupler's round drum."""
    if design is None or reg is None:
        # without the design, `channels.json` still tells whether the build has a strip tendon
        if channels is not None and not any(f.get("strip_tendons") for f in _get(channels, "fingers") or []):
            return [RuleResult("strip_strain", "pass", None, STRIP_STRAIN_LIMIT, "no tpu_strip tendon (channels.json)")]
        return [RuleResult("strip_strain", "pending", None, STRIP_STRAIN_LIMIT, "no design")]
    from biogripper.compiler.cad.actuator import SpoolCAD
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.effective import spool_context, with_context

    cal = cal if cal is not None else CalibParams.load()
    E = cal.modulus_mpa("tpu95a")
    src = cal.source_of("materials", "tpu95a", "modulus_mpa") or "default"
    fitted = src.startswith("fitted")
    specs = servo_specs if servo_specs is not None else load_servo_specs()
    rows, over, worst = [], [], None
    for i, f in enumerate(design.fingers):
        for k, t in enumerate(f.tendons):
            ctx = spool_context(with_context(t.route, reg, {}))
            if ctx["tendon"] != "tpu_strip":
                continue
            w, th = float(ctx["strip_w_mm"]), float(ctx["strip_t_mm"])
            if t.actuator.type == "coupler" and "coupler" in reg:
                # a strip on the coupler (2026-11-04, docs/decisions/2026-11-04-coupler-strip-
                # tendons.md): its share of the stall pull, stall / (r n), r the coupler's round
                # drum (the yoke-to-spool output is the 0.7 mm cord)
                cp = with_context(t.actuator, reg, {})
                model = str(cp.get("servo", "xl330_m288"))
                c = _coupler_drive(design, reg)
                pull = float(specs[model]["stall_nm"]) / (c["r_mm"] / 1000.0) / c["n"]
                where = f"coupler r {c['r_mm']:g} mm shared by {c['n']}"
            elif t.actuator.type != "spool":
                rows.append(f"f{i} tendon {k}: strip on {t.actuator.type}, no spool stall pull")
                continue
            else:
                sp = with_context(t.actuator, reg, ctx)
                model = str(sp.get("servo", "xl330_m288"))
                r_eff = float(SpoolCAD().dims(sp)["r_eff"])
                pull = float(specs[model]["stall_nm"]) / (r_eff / 1000.0)
                where = f"r + t / 2 = {r_eff:g} mm"
            strain = pull / (E * w * th)
            worst = strain if worst is None else max(worst, strain)
            txt = (f"f{i} tendon {k}: {model} stall pull {pull:.1f} N on {where}, strip "
                   f"{w:g} x {th:g} mm, E w t {E * w * th:.1f} N, strain {100 * strain:.1f} %")
            rows.append(txt)
            if strain > STRIP_STRAIN_LIMIT:
                over.append(txt)
    e_txt = f"E {E:g} MPa (source: {src})"
    if worst is None:
        return [RuleResult("strip_strain", "pass", None, STRIP_STRAIN_LIMIT,
                           "no tpu_strip tendon on a spool" + (f" ({'; '.join(rows)})" if rows else ""))]
    if over:
        st = "fail" if fitted else "pending"
        note = "" if fitted else "; a warning until the strip coupon fits E"
        return [RuleResult("strip_strain", st, round(worst, 4), STRIP_STRAIN_LIMIT,
                           f"strain at stall over {100 * STRIP_STRAIN_LIMIT:g} %, {e_txt}: {'; '.join(over)}{note}")]
    return [RuleResult("strip_strain", "pass", round(worst, 4), STRIP_STRAIN_LIMIT, f"{e_txt}: {'; '.join(rows)}")]


def rule_coupler_stretch(design=None, reg: dict | None = None, servo_specs: dict | None = None,
                         cal=None) -> list[RuleResult]:
    """`coupler_stretch` (2026-11-04, docs/decisions/2026-11-04-stale-archive-reruns.md section 3):
    for a coupler joining `tpu_strip` inputs, the stretch of each strip at the servo row's
    per-tendon limit (0.6 x stall / (r n), `_coupler_rule`) over its axial stiffness E w t / L
    (`build_mjcf.coupler_strip_springs`: L from the yoke input through the palm hole to the
    anchor), and the largest difference between two inputs against the yoke's tilt range
    `CouplerCAD.equalise_mm`. Beyond it the yoke stops floating and the equal share no longer
    holds. Over: `pending` while E has `source: default`, `fail` once fitted. No row without a
    strip coupler (cord couplers have no elastic member in the model)."""
    if design is None or reg is None or "coupler" not in reg:
        return []
    from biogripper.compiler.cad.actuator import CouplerCAD
    from biogripper.compiler.mjcf.build_mjcf import coupler_strip_springs
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.effective import coupler_context, coupler_tendons, with_context

    coupled = coupler_tendons(design)
    if not coupled:
        return []
    cal = cal if cal is not None else CalibParams.load()
    springs = coupler_strip_springs(design, reg, cal)
    if not springs:
        return []
    specs = servo_specs if servo_specs is not None else load_servo_specs()
    cp = with_context(coupled[0].actuator, reg, coupler_context(design, reg))
    model = str(cp.get("servo", "xl330_m288"))
    c = _coupler_drive(design, reg)
    load = SERVO_MARGIN * float(specs[model]["stall_nm"]) / (c["r_mm"] / 1000.0) / c["n"]
    eq = float(CouplerCAD().equalise_mm(cp))
    E = cal.modulus_mpa("tpu95a")
    src = cal.source_of("materials", "tpu95a", "modulus_mpa") or "default"
    stretch = {i: 1000.0 * load / s["k_n_per_m"] for i, s in springs.items()}
    rows = "; ".join(f"f{i} {s['w_mm']:g} x {s['t_mm']:g} mm, L {1000 * s['L_m']:.1f} mm, "
                     f"k {s['k_n_per_m']:.0f} N/m, stretch {stretch[i]:.2f} mm" for i, s in springs.items())
    diff = max(stretch.values()) - min(stretch.values())
    head = (f"{model} limit {load:.1f} N per input (0.6 x stall / (r {c['r_mm']:g} mm x {c['n']})), "
            f"E {E:g} MPa (source: {src}): {rows}; difference {diff:.2f} mm, equalise_mm {eq:.2f}")
    if len(springs) < 2 or diff <= eq:
        return [RuleResult("coupler_stretch", "pass", round(diff, 3), round(eq, 3), head)]
    if src.startswith("fitted"):
        return [RuleResult("coupler_stretch", "fail", round(diff, 3), round(eq, 3), head)]
    return [RuleResult("coupler_stretch", "pending", round(diff, 3), round(eq, 3),
                       head + "; a warning until the strip coupon fits E")]


def _is_finger_build(compile_res) -> bool:
    names = {str(_get(p, "part")) for p in _get(compile_res, "bom") or []}
    names |= {str(_get(p, "name")) for p in _get(compile_res, "parts") or []}
    return "mount" not in names


def build_figures(compile_res) -> dict:
    """Counts and masses of the compiled build: printed parts (missing templates count), inserts,
    printed mass (parts only), total mass (every BOM row with a mass: parts, servos, tendons,
    inserts)."""
    parts = _get(compile_res, "parts") or []
    printed = sum(float(_get(p, "mass_g", 0) or 0) for p in parts)
    if not parts:  # stand-ins with totals only: compile mass_g includes the inserts
        printed = float(_get(compile_res, "mass_g", 0) or 0) - INSERT_MASS_G * int(_get(compile_res, "inserts", 0) or 0)
    inserts = int(_get(compile_res, "inserts", 0) or 0)
    bom = _get(compile_res, "bom") or []
    total = printed + INSERT_MASS_G * inserts
    if bom:  # the insert row's mass_g already covers its qty
        total = sum(float(_get(r, "mass_g")) * (1 if _get(r, "part") == "heat_set_insert_m3" else int(_get(r, "qty", 1) or 1))
                    for r in bom if _get(r, "mass_g") is not None)
    servo = sum(float(_get(r, "mass_g") or 0) for r in bom if SERVO_PART.match(str(_get(r, "part"))))
    return {"parts": len(parts) + len(_get(compile_res, "missing") or []), "inserts": inserts,
            "printed_mass_g": round(printed, 1), "servo_mass_g": round(servo, 1),
            "total_mass_g": round(total, 1),
            "missing": list(_get(compile_res, "missing") or [])}


def rule_budgets(compile_res, slice_res, whole: dict | None, finger_build: bool) -> tuple[list[RuleResult], dict]:
    b = build_figures(compile_res)
    use = b
    src = "this build"
    if finger_build and whole is not None:
        use = {"parts": whole["part_count"], "inserts": whole["insert_count"],
               "printed_mass_g": whole["mass_estimate_g"], "total_mass_g": whole["mass_total_g"]}
        src = "whole design, validator estimate"
    elif finger_build:
        src = "this finger build only, whole gripper not checked"

    def lim(rule, value, limit, label, unit, strict=True):
        over = value >= limit if strict else value > limit
        return RuleResult(rule, "fail" if over else "pass", value, limit,
                          f"{label} {value:g}{unit} against {limit:g}{unit} ({src})")

    rules = [lim("parts", use["parts"], MAX_PARTS, "part count", "", strict=False),
             lim("inserts", use["inserts"], MAX_INSERTS, "insert count", "", strict=False),
             lim("printed_mass", use["printed_mass_g"], PRINTED_MASS_MAX_G, "printed mass", " g"),
             lim("total_mass", use["total_mass_g"], TOTAL_MASS_MAX_G, "total mass with servos", " g")]
    payload = use["total_mass_g"] + HEAVIEST_TARGET_G
    rules.append(RuleResult("payload", "fail" if payload > UR5E_PAYLOAD_G else "pass", round(payload, 1),
                            UR5E_PAYLOAD_G, f"total {use['total_mass_g']:g} g plus heaviest target "
                            f"{HEAVIEST_TARGET_G:g} g against the UR5e's {UR5E_PAYLOAD_G:g} g ({src})"))
    if b["missing"]:
        rules.append(RuleResult("parts", "pending", len(b["missing"]), 0,
                                f"templates missing, masses incomplete: {'; '.join(b['missing'])}"))
    h = None
    if slice_res is None or _get(slice_res, "status") != "ok":
        rules.append(RuleResult("print_time", "pending", None, PRINT_TIME_MAX_H, "no successful slice"))
    else:
        h = round(float(_get(slice_res, "time_s", 0) or 0) / 3600.0, 2)
        if finger_build:
            rules.append(RuleResult("print_time", "pending", h, PRINT_TIME_MAX_H,
                                    f"finger build {h:g} h; the whole design is not sliced"))
        else:
            rules.append(RuleResult("print_time", "fail" if h >= PRINT_TIME_MAX_H else "pass", h,
                                    PRINT_TIME_MAX_H, f"print time {h:g} h against {PRINT_TIME_MAX_H:g} h"))
    summary = {**{k: use[k] for k in ("parts", "inserts", "printed_mass_g", "total_mass_g")},
               "budget_source": src, "build": b}
    return rules, {"summary": summary, "print_time_h": h}


def rule_reach(sim_row: dict | None, tcp_offset_mm: float | None, poses: dict | None,
               platform_height_m: float | None, run_ik: bool = True) -> list[RuleResult]:
    fails = _get(sim_row, "reach_failures")
    if fails is not None:
        if fails:
            return [RuleResult("reach", "fail", len(fails), 0, f"unreachable in simulation: {', '.join(map(str, fails))}")]
        return [RuleResult("reach", "pass", 0, 0, "every approach pose reached in simulation")]
    if tcp_offset_mm is None:
        return [RuleResult("reach", "pending", None, 0, "no design JSON, so no TCP offset; IK not run")]
    if not run_ik:
        return [RuleResult("reach", "pending", None, 0, "IK not run")]
    from biogripper.grammar.validate import reach_errors
    from biogripper.sim.ik import DEFAULT_PLATFORM_HEIGHT_M

    h = DEFAULT_PLATFORM_HEIGHT_M if platform_height_m is None else platform_height_m
    placeholder = poses is None
    pset = placeholder_poses() if placeholder else poses
    n = sum(len(v) for v in pset.values())
    errs = reach_errors(tcp_offset_mm, pset, h)
    where = (f"PLACEHOLDER poses (5, shared by the 12 pairs {', '.join(TASK_PAIRS)} until Task 20 defines them)"
             if placeholder else f"{n} poses over {len(pset)} pairs")
    head = f"TCP offset {tcp_offset_mm:g} mm, platform {h:g} m, {where}"
    if errs:
        return [RuleResult("reach", "fail", len(errs), 0, f"{head}: " + "; ".join(errs))]
    return [RuleResult("reach", "pending" if placeholder else "pass", n, n,
                       f"{head}: all {n} solved" + ("; real poses needed for a pass" if placeholder else ""))]


_UNKNOWN_LINE = re.compile(r"^\s*(?:[-*+]|\d+[.)])?\s*(?:\*\*)?(?:.*:\s*)?unknown\.?(?:\*\*)?\s*$", re.IGNORECASE)


def rule_guide(guide_text: str | None) -> list[RuleResult]:
    if guide_text is None:
        return [RuleResult("guide", "pending", None, 0, "no assembly guide (run with --guide)")]
    bad = [ln.strip() for ln in guide_text.splitlines() if _UNKNOWN_LINE.match(ln)]
    if bad:
        return [RuleResult("guide", "fail", len(bad), 0, "steps marked unknown: " + " | ".join(bad[:8]))]
    return [RuleResult("guide", "pass", 0, 0, "no step marked unknown")]


# ---------------------------------------------------------------- the critic


def readiness(compile_res, slice_res=None, dfm: dict | None = None, sim_row: dict | None = None,
              library: set[str] | None = None, guide_text: str | None = None, reg: dict | None = None,
              servo_specs: dict | None = None, *, channels: dict | None = None, design=None,
              fits: dict | None = None, poses: dict | None = None, platform_height_m: float | None = None,
              run_ik: bool = True, prints_dir: str | pathlib.Path = PRINTS_DIR) -> ReadinessReport:
    """All rules of spec section 6.4 on one compiled design. `design` (a `Design`) gives the
    whole-design budgets for a finger build, the static servo estimate and the TCP offset."""
    servo_specs = servo_specs if servo_specs is not None else load_servo_specs()
    finger_build = _is_finger_build(compile_res)
    whole = tcp = None
    if design is not None and reg:
        from biogripper.grammar.validate import validate

        v = validate(design, reg, geometry=False)
        whole = {"part_count": v.part_count, "insert_count": v.insert_count,
                 "mass_estimate_g": v.mass_estimate_g, "mass_total_g": v.mass_total_g}
        tcp = v.tcp_offset_mm
    rules = rule_library(compile_res, library, reg)
    rules += rule_slice(slice_res)
    rules += rule_dfm(dfm)
    rules += rule_channels(channels, compile_res, reg)
    rules += rule_strip_ports(channels, design, reg)
    rules += rule_strip_strain(design, reg, servo_specs, channels=channels)
    rules += rule_coupler_stretch(design, reg, servo_specs)
    rules += rule_fits(compile_res, fits)
    budget_rules, extra = rule_budgets(compile_res, slice_res, whole, finger_build)
    rules += budget_rules
    rules += rule_servo(compile_res, sim_row, servo_specs, design, reg)
    rules += rule_reach(sim_row, tcp, poses, platform_height_m, run_ik)
    rules += rule_guide(guide_text)
    status = ("fail" if any(r.status == "fail" for r in rules)
              else "warn" if any(r.status == "pending" for r in rules) else "pass")
    did = _get(compile_res, "design_id")
    summary = {**extra["summary"], "tcp_offset_mm": tcp}
    if sim_row:
        summary["sim"] = {k: sim_row.get(k) for k in ("score", "b3") if k in sim_row}
    notes = []
    if sim_row is None:
        notes.append("no simulation result: servo loads are static estimates and reach uses IK")
    if slice_res is None:
        notes.append("no slice result")
    return ReadinessReport(ok=status == "pass", rules=rules, print_time_h=extra["print_time_h"],
                           finger_proof=find_finger_proof(did, prints_dir), status=status, design_id=did,
                           scope="finger build" if finger_build else "design", summary=summary, notes=notes)


# ---------------------------------------------------------------- assembly guide


def guide_template(compile_res, design=None, reg=None) -> dict:
    """The input of the `assembly-guide` job: the BOM and numbered steps. Every number and part
    name of the guide is in here; Qwen writes only how each step is done."""
    bom = [dict(r) if isinstance(r, dict) else vars(r) for r in _get(compile_res, "bom") or []]
    names = [str(r.get("part")) for r in bom]
    steps: list[str] = []

    def add(s: str) -> None:
        steps.append(f"{len(steps) + 1:02d} {s}")

    has = set(names)
    n_ins = int(_get(compile_res, "inserts", 0) or 0)
    if n_ins:
        where = []
        if "hub" in has:
            where.append(f"hub: {INSERTS['hub']} for the mount pattern and {INSERTS['per_root_in_hub']} per finger root")
        if "wrist" in has or any(n.startswith("wrist_") for n in names):
            where.append(f"wrist: {INSERTS['wrist']} for the mount pattern")
        if "hub" not in has:
            where.append(f"finger mount: {INSERTS['root_without_hub']} per finger root")
        add(f"Press {n_ins} M3 heat-set inserts (heat_set_insert_m3) into the bores; " + "; ".join(where))
    fingers = sorted({int(m.group(1)) for n in names if (m := re.match(r"f(\d+)_", n))})
    for i in fingers:
        segs = [n for n in names if re.fullmatch(rf"f{i}_seg\d\d(?:_[a-z_]+)?", n) and not n.endswith("_servo")]
        servos = [n for n in names if re.fullmatch(rf"f{i}_seg\d\d_servo", n)]
        for s in servos:
            row = bom[names.index(s)]
            add(f"Seat servo {s} ({row.get('material')}) in the housing of segment {s[:-6]} and route its "
                f"cable through cable_in toward f{i}_root")
        # joint links (docs/decisions/2026-10-16-chain-joint-links.md): a pin in every hole,
        # two link loops per joint; the BOM carries pin lengths and loop sizes
        pins = [r for r in bom if re.fullmatch(rf"f{i}_pin_2x[\d.]+", str(r.get("part")))]
        loops = [r for r in bom if r.get("brick") == "link_loop" and str(r.get("part")).startswith(f"f{i}_")]
        anchored = f"f{i}_return" in has and bool(pins)
        # one-piece chains (2026-11-03, docs/decisions/2026-11-03-vertebra-chain-integrity.md)
        chains = [r for r in bom if re.fullmatch(rf"f{i}_chain\d\d", str(r.get("part")))]
        for r in chains:
            members = list(r.get("one_piece") or [])
            add(f"Check the one-piece chain {r.get('part')} ({', '.join(members)} printed as one part): "
                "every joint opens and closes on its two side bridges, no strand of filament across a "
                f"gap; place it with its proximal face against f{i}_root")
        if pins and chains and not loops:
            add("Cut 2 mm steel pins for the return strip anchors: " + "; ".join(
                f"{r.get('qty')} x {r.get('length_mm')} mm ({r.get('part')}) for "
                + ", ".join(dict.fromkeys(r.get("parts") or [])) for r in pins))
        elif pins:
            add("Press a 2 mm steel pin into every pin hole of the segments"
                + (f" (the f{i}_root and f{i}_tip pins go in with the return strip)" if anchored
                   else f", f{i}_root and f{i}_tip")
                + ", centred so both ends stand proud: " + "; ".join(
                    f"{r.get('qty')} x {r.get('length_mm')} mm ({r.get('part')}) for "
                    + ", ".join(dict.fromkeys(r.get("parts") or [])) for r in pins))
        if loops and segs:
            sheet = loops[0].get("printed_on", f"f{i}_loops")
            add(f"Cut the {sum(int(r.get('qty') or 0) for r in loops)} link loops off {sheet} and link "
                f"f{i}_root, {', '.join(segs)} and f{i}_tip in this order: per joint one loop over the two "
                "neighbouring pin ends on each side (joints.json gives the loop and its plane); "
                + "; ".join(f"{r.get('part')} ({r.get('qty')}) on joints {r.get('joints')}" for r in loops))
        elif segs:
            add(f"Join f{i}_root, {', '.join(segs)} in this order with 2 mm pins")
            if f"f{i}_tip" in has:
                add(f"Pin f{i}_tip to {segs[-1]}")
        elif f"f{i}_tip" in has:
            add(f"Pin f{i}_tip to f{i}_root")
        if f"f{i}_return" in has:
            if anchored and chains and not loops:
                add(f"Fit the return strip f{i}_return along the back of finger {i}, contact face on the "
                    f"dorsal faces, its yoke ends straddling f{i}_root and the tip of the chain; push the "
                    f"f{i}_root pin through cheek, root and cheek, then the tip pin the same way")
            elif anchored:
                add(f"Fit the return strip f{i}_return along the back of finger {i}, contact face on the "
                    f"dorsal faces, its yoke ends straddling f{i}_root and f{i}_tip with the loops of "
                    f"those joints inside the cheeks; push the f{i}_root pin through cheek, loop, root, "
                    f"loop and cheek, then the f{i}_tip pin the same way")
            else:
                add(f"Fit the return strip f{i}_return along the back of finger {i}")
        for n in names:
            if (m := re.fullmatch(rf"f{i}_tendon(\d+)", n)):
                row = bom[names.index(n)]
                add(f"Thread tendon {n} ({row.get('material')}) through the channel from f{i}_tip to f{i}_root "
                    "and anchor it at the tip")
                k = m.group(1)
                if f"f{i}_spool{k}" in has:
                    srow = bom[names.index(f"f{i}_servo{k}")] if f"f{i}_servo{k}" in has else {}
                    add(f"Fix spool f{i}_spool{k} on the horn of servo f{i}_servo{k} ({srow.get('material', 'servo')}) "
                        f"and wind tendon {n} on it")
    if "hub" in has:
        add(f"Bolt the {len(fingers)} finger roots to the hub with M3 screws into the inserts")
    if "wrist" in has or "wrist_servo" in has:
        add("Bolt the wrist to the hub and seat wrist_servo if present, cable through cable_in")
    if "mount" in has:
        add("Bolt the mount to the " + ("wrist" if ("wrist" in has or "wrist_servo" in has) else "hub")
            + " and fit it on the UR5e flange")
    return {"design_id": _get(compile_res, "design_id"), "bom": bom,
            "sections": steps, "instructions": "one key per entry of `sections`, value: how to do that step"}


_NUM = re.compile(r"\d+(?:\.\d+)?")


def guide_markdown(tmpl: dict, sections: dict[str, str]) -> tuple[str, list[str]]:
    """The guide: BOM table and steps from the template; each step's text from Qwen, replaced by
    `unknown` when missing or when it carries a number that is not in the input."""
    allowed = set(_NUM.findall(json.dumps(tmpl)))
    notes = []
    lines = [f"# Assembly guide {tmpl['design_id']}", "",
             ("Generated by `biogripper readiness --guide`: steps and numbers from the BOM, step text by the "
              "Qwen `assembly-guide` job. Check before use."), "",
             "## Bill of materials", "", "| Part | Brick | Qty | Material | Mass (g) |", "|---|---|---|---|---|"]
    for r in tmpl["bom"]:
        lines.append(f"| {r.get('part')} | {r.get('brick')} | {r.get('qty')} | {r.get('material')} | "
                     f"{'' if r.get('mass_g') is None else r.get('mass_g')} |")
    lines += ["", "## Steps", ""]
    for key in tmpl["sections"]:
        text = str(sections.get(key, "unknown")).strip() or "unknown"
        stray = sorted(set(_NUM.findall(text)) - allowed)
        if stray:
            notes.append(f"step {key[:2]}: Qwen wrote numbers not in the input ({', '.join(stray)}); replaced by unknown")
            text = "unknown"
        lines += [f"### {key}", "", text, ""]
    return "\n".join(lines), notes


def write_guide(compile_res, folder: pathlib.Path, qwen, design=None, reg=None) -> tuple[pathlib.Path | None, str | None, str]:
    """Run the `assembly-guide` job and write `assembly-guide.md` into `folder`. Returns
    (path, text, note); (None, None, reason) on a Qwen error."""
    from biogripper.agents.jobs import run_job_text

    tmpl = guide_template(compile_res, design, reg)
    ans = run_job_text("assembly-guide", json.dumps(tmpl, indent=1), qwen,
                       note=f"design_id={tmpl['design_id']}")
    if not isinstance(ans, dict):
        return None, None, f"assembly-guide job failed: QwenError {ans.kind}; escalate to Opus"
    text, notes = guide_markdown(tmpl, ans.get("sections") or {})
    path = pathlib.Path(folder) / GUIDE_NAME
    path.write_text(text + "\n")
    return path, text, "; ".join(notes) or f"guide written by {qwen.model}"


# ---------------------------------------------------------------- report and CLI


def format_report(rep: ReadinessReport) -> str:
    s = rep.summary
    out = [f"readiness: {rep.status}", f"design_id: {rep.design_id}  scope: {rep.scope}"]
    out.append(f"parts {s.get('parts')}, inserts {s.get('inserts')}, printed mass {s.get('printed_mass_g')} g, "
               f"total mass {s.get('total_mass_g')} g  [{s.get('budget_source')}]")
    b = s.get("build") or {}
    if s.get("budget_source") != "this build" and b:
        out.append(f"this build: {b['parts']} parts, {b['inserts']} inserts, {b['printed_mass_g']} g printed, "
                   f"{b['servo_mass_g']} g servos, {b['total_mass_g']} g total")
    if rep.print_time_h is not None:
        out.append(f"print time (slice): {rep.print_time_h} h")
    if s.get("tcp_offset_mm") is not None:
        out.append(f"TCP offset (validator estimate): {s['tcp_offset_mm']} mm")
    if s.get("sim"):
        out.append(f"sim: {json.dumps(s['sim'])}")
    out.append(f"finger proof: {rep.finger_proof or 'none logged'}")
    for r in rep.rules:
        out.append(f"  {r.status:7s} {r.rule:13s} {r.detail}")
    out += [f"note: {n}" for n in rep.notes]
    if rep.failing():
        out.append(f"failing rules: {', '.join(rep.failing())}")
    return "\n".join(out)


def _find_design(compile_json: pathlib.Path, design_id: str | None):
    """design.json next to compile.json, else a JSON with the same design_id next to it, in its
    parent folder or in tests/fixtures."""
    from biogripper.grammar.schema import Design

    folder = compile_json.parent
    cands = [folder / "design.json", *sorted(folder.glob("*.json")), *sorted(folder.parent.glob("*.json")),
             *sorted(pathlib.Path("tests/fixtures").glob("*.json"))]
    for c in cands:
        if c.name in {"compile.json", "channels.json", "slice.json", "dfm.json", "readiness.json", "sim.json"}:
            continue
        try:
            d = Design.model_validate_json(c.read_text())
        except Exception:  # noqa: BLE001, S112  not a design JSON
            continue
        if design_id is None or d.design_id == design_id:
            return d, c
    return None, None


def _ns(data: dict) -> SimpleNamespace:
    parts = [SimpleNamespace(**p) for p in data.get("parts", [])]
    return SimpleNamespace(**{**data, "parts": parts})


app = typer.Typer()


@app.command("readiness")
def readiness_cmd(
    compile_json: Annotated[pathlib.Path, typer.Argument(exists=True, dir_okay=False, help="compile.json")],
    slice_json: Annotated[pathlib.Path | None, typer.Option("--slice", help="slice.json")] = None,
    dfm_json: Annotated[pathlib.Path | None, typer.Option("--dfm", help="dfm.json")] = None,
    sim_json: Annotated[pathlib.Path | None, typer.Option("--sim", help="simulation result JSON (Task 20)")] = None,
    guide: Annotated[bool, typer.Option("--guide", help="write assembly-guide.md through the Qwen job")] = False,
    design_json: Annotated[pathlib.Path | None, typer.Option("--design", help="design JSON (default: found by design_id)")] = None,
    library_yaml: Annotated[pathlib.Path, typer.Option("--library", help="frozen library")] = LIBRARY_YAML,
    platform_height: Annotated[float | None, typer.Option(help="platform top height, m")] = None,
    no_ik: Annotated[bool, typer.Option("--no-ik", help="skip the IK reach check")] = False,
    out: Annotated[pathlib.Path | None, typer.Option("--out", help="default: readiness.json next to compile.json")] = None,
):
    """Print-readiness check of a compiled design (spec section 6.4): readiness pass, warn or fail."""
    import os

    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    data = json.loads(compile_json.read_text())
    folder = compile_json.parent
    res = _ns(data)
    notes = []

    def read_opt(p: pathlib.Path | None, default_name: str, label: str):
        p = p or folder / default_name
        if p.exists():
            return json.loads(p.read_text())
        notes.append(f"{label}: {p} not found, skipped")
        return None

    sl = read_opt(slice_json, "slice.json", "slice")
    dfm = read_opt(dfm_json, "dfm.json", "dfm")
    sim = read_opt(sim_json, "sim.json", "sim")
    ch = read_opt(None, "channels.json", "channels")
    reg = load_registry()
    if design_json is not None:
        design, dpath = Design.model_validate_json(design_json.read_text()), design_json
        if design.design_id != data.get("design_id"):
            notes.append(f"design {dpath} has design_id {design.design_id}, compile.json {data.get('design_id')}")
    else:
        design, dpath = _find_design(compile_json, data.get("design_id"))
    notes.append(f"design: {dpath}" if dpath else "design JSON not found: no static servo estimate, no reach check")
    guide_text = None
    gpath = folder / GUIDE_NAME
    if guide:
        if not os.environ.get("QWEN_BASE_URL"):
            notes.append("guide: QWEN_BASE_URL unset, assembly-guide job skipped")
        else:
            from biogripper.agents.qwen import QwenClient

            p, guide_text, note = write_guide(res, folder, QwenClient(), design, reg)
            notes.append(f"guide: {p or 'not written'}; {note}")
    if guide_text is None and gpath.exists():
        guide_text = gpath.read_text()
        notes.append(f"guide: checked existing {gpath}")
    rep = readiness(res, SimpleNamespace(**{"reason": "", **sl}) if sl else None, dfm, sim,
                    load_library(library_yaml), guide_text, reg, load_servo_specs(),
                    channels=ch, design=design, fits=load_fits(), platform_height_m=platform_height,
                    run_ik=not no_ik)
    rep.notes = notes + rep.notes
    dest = out or folder / "readiness.json"
    dest.write_text(json.dumps(rep.to_dict(), indent=2) + "\n")
    typer.echo(format_report(rep))
    typer.echo(f"readiness {rep.status}: {dest}", err=True)
    if rep.status == "fail":
        raise typer.Exit(1)
