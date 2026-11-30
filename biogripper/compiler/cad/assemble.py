"""Compile a design into printable parts, a bill of materials and channel ports.

`compile_design` walks the design tree, builds every part with its brick template, exports
STL and STEP into the output root (`out_root_for`), and writes `compile.json` (the
`CompileResult`), `channels.json` (tendon and cable channel ports per finger, chain frame
of `base.py`, read by the readiness check of Task 22) and `joints.json` (joint links).

Bricks whose template does not exist yet, or whose template raises `NotImplementedError`
(`dg2f_tip`, pending its drawing), are listed in `CompileResult.missing` and skipped; the BOM,
insert count and assembly steps still count them, so budgets stay honest. The CLI exits
non-zero when anything is missing.

Rules the compiler applies (decision `docs/decisions/2026-10-14-task-12-templates.md`):

- Taper: segment j's pitch is its own `pitch_mm`; its section keys (`width_mm`, `height_mm`,
  `side_mm`, `base_mm`, `bead_mm`) are the YAML default times `taper.ratio ** j` unless the
  segment sets them explicitly, which wins. `log_spiral` scales its own section by `index`.
- Locks: a `Lock(after=j)` of type `intervertebral` is a feature of the segments it joins, not
  a part. Segment j gets the boss (`lock_out`), segment j + 1 the recess (`lock_in`); every
  other segment gets neither, whatever its `joint` default says. `joint` keeps setting the
  contact band. A `ratchet` lock is two parts (`f<i>_ratchet_strip`, `f<i>_ratchet_pawl`).
- Context passed to templates: every segment, root and tip gets the route's `channel_mm`; the
  root gets the first segment's height (`seg_height_mm`: its built proximal face,
  `effective.first_segment_height_mm`, since 2026-10-27), the tip the last segment's width and
  height; `log_spiral` its
  `index`; the palm the finger count, the number of spool tendons, the root footprint and the
  wrist tendon points; the wrist the hub diameter.
- Multi-part bricks (`parts(p)`: `jamming_string`, `ratchet`, `wrist`, `dxl_joint`,
  `dxl_wrist`, `tip_nail_scoop`, `wrist_cross_flexure`, `wrist_waterbomb`) emit one STL per
  part, named `<slot>_<part>` (`<slot>` for an empty suffix). A template with
  `part_materials(p)` or `part_orientations(p)` sets the material (and so the mass) or the
  print orientation of each part (`tip_nail_scoop`: the pad tpu95a, the nail its `material`;
  the passive wrists' rigid disks and soft panels or blades; `wrist`, `dxl_wrist`, `dxl_joint`
  and `palm` orient each part, decision `docs/decisions/2026-10-14-per-part-orientations.md`);
  otherwise every part takes the brick's `material` and its YAML `printability.orientation`. A template with `hardware(p)`
  adds its screws or pins to the BOM.
- A segment's length in the chain is `chain_length(p)` when the template has one, else
  `pitch_mm`.
- Joint links (decision `docs/decisions/2026-10-16-chain-joint-links.md`, `links.py`): the
  pin holes of root, segments and tip (`pin_holes(p)`) go into the finger frame; every joint
  between two parts with pin holes gets two `link_loop`s sized from the pin spacing, all of a
  finger's loops on one printed sheet `f<i>_loops` (BOM: one row per loop size); every pin gets
  a length from the loops and strip cheeks it carries (BOM: one `f<i>_pin_2x<L>` row per
  length); the return strip gets `length_mm` = its hole span between the root's pin and the
  tip's pin along the dorsal contact line + 6 mm, and the yoke `rise_mm` and `yoke_in_mm`.
  Pins and loops count one assembly step each. `joints.json` lists joints, pins (position,
  planes, length) and the strip anchors per finger, for the assembly guide and the render.
"""

from __future__ import annotations

import json
import pathlib
from typing import TYPE_CHECKING

from biogripper.grammar.bricks import with_defaults
from biogripper.grammar.effective import (
    INSERTS,
    LOCK_FAMILY_SEGMENTS,
    NO_TAPER,
    SECTION_KEYS,
    coupler_context,
    coupler_tendons,
    fill_fraction,
    finger_context,
    hub_context,
    insert_count,
    one_piece_runs,
    segment_context,
    segment_params,
    spool_context,
    strip_section_mm,
    tip_section_mm,
    with_context,
)
from biogripper.grammar.validate import _geometry_is_warning, brick_geometry

from .base import (
    DENSITY,
    INSERT_MASS_G,
    CompileResult,
    MissingTemplate,
    PartRecord,
    export_part,
    is_restricted,
    load_cad,
    out_root_for,
    slicer_settings,
)
from .links import (
    PIN_STEEL_G_PER_MM,
    antagonist_params,
    chain_links,
    link_part,
    segment_length,
)

if TYPE_CHECKING:  # pragma: no cover
    from biogripper.grammar.schema import Brick, Design

SERVO_MASS_G = {"xl330_m288": 18.0, "xc330_m288": 23.0, "xm430_w350": 82.0, "ax12a": 54.6}  # fallback
# heat-set inserts: one rule with the validator, `biogripper.grammar.effective.insert_count`
# taper rule and sections: one rule with the MJCF builder and the validator
# per-segment template context: one rule with the validator's brick_geometry
__all__ = ["INSERTS", "LOCK_FAMILY_SEGMENTS", "NO_TAPER", "SECTION_KEYS", "compile_design",
           "palm_root_alignment", "segment_context", "segment_params"]

def _material(p: dict) -> str:
    return str(p.get("material") or "pla")


def _mass(volume_mm3: float, p: dict, material: str | None = None,
          explicit: dict | None = None, area_mm2: float | None = None) -> float:
    """Mass in g of a part: volume x density x the fill it prints at (`effective.fill_fraction`:
    the shell from the solid's surface `area_mm2` and the profile's walls, the core at the
    design's explicit `infill_pct`, else the material profile's; without an area the old
    0.35 shell rule)."""
    mat = material or _material(p)
    return volume_mm3 * fill_fraction(mat, explicit, volume_mm3=volume_mm3,
                                      area_mm2=area_mm2) * DENSITY.get(mat, DENSITY["pla"])


def _servo_mass(reg: dict, servo: str) -> float:
    for spec in reg.values():
        table = getattr(spec, "mass_servo_g", None)
        if isinstance(table, dict) and servo in table:
            return float(table[servo])
    return SERVO_MASS_G.get(servo, 0.0)


NYLON_TENDON_D_MM = 0.7   # nylon_0_7 (`actuator.TENDON_D_MM`)


def palm_root_alignment(d: Design, reg: dict, hub_params: dict | None = None) -> list[dict]:
    """Per finger of a `palm` design, where its root's tendon channel leaves the root's proximal
    face against the palm's tendon hole under it (2026-11-04,
    docs/decisions/2026-11-04-palm-root-hole-alignment.md). The channel comes from the root
    template itself (`channel_ports` `tendon_in`, `dims` H), placed as the two inserts place
    the root: centred in its pocket (`PalmCAD.dims` rc, the finger angle plus `angle_deg`), the
    flexion face toward the palm axis. The hole is `PalmCAD.tendon_holes` with the hub's
    parameters (`hub_params`, default the compiler's `hub_context`).

    `tol_mm` is the largest centre offset at which the tendon, centred in its channel, still
    passes the hole without touching its wall: (hole - tendon) / 2, the tendon the 0.7 mm cord
    or the strip's diagonal (`strip_section_mm`); 1.15 mm for a cord in the 3.0 mm hole, the
    0.15 mm `STRIP_PLAY_MM` (plus the 0.01 mm round-up) for a strip. Returns
    [{finger, miss_mm, tol_mm, hole_mm, hole_xy, channel_xy}]; [] without a palm."""
    import math

    from biogripper.grammar.effective import finger_context

    from .hub import PalmCAD

    if d.hub is None or d.hub.type != "palm":
        return []
    hp = hub_params if hub_params is not None else with_context(d.hub, reg, hub_context(d, reg))
    palm = PalmCAD()
    g = palm.dims(hp)
    holes = palm.tendon_holes(hp)
    out = []
    for i, (f, a) in enumerate(zip(d.fingers, palm.angles(hp), strict=False)):
        if f.root.type not in reg:
            continue
        ctx = finger_context(f, reg)
        rcad = load_cad(reg[f.root.type])
        if not hasattr(rcad, "channel_ports"):
            continue
        rp = with_context(f.root, reg, {"seg_height_mm": ctx["seg_h"], "channel_mm": ctx["ch"]})
        port = next((q for q in rcad.channel_ports(rp) if q["name"] == "tendon_in"), None)
        if port is None:
            continue
        H = float(rcad.dims(rp)["H"])
        r_in = H / 2 + float(port["point"][2])     # flexion face (z = 0) is H / 2 inward of centre
        y = float(port["point"][1])
        th, yw = math.radians(a), math.radians(a + g["yaw"])
        u, v = (math.cos(yw), math.sin(yw)), (-math.sin(yw), math.cos(yw))
        cx, cy = g["rc"] * math.cos(th), g["rc"] * math.sin(th)
        chx, chy = cx - r_in * u[0] + y * v[0], cy - r_in * u[1] + y * v[1]
        (hx, hy), hd = holes[i]
        if str(ctx["route"].get("tendon") or "nylon_0_7") == "tpu_strip":
            td = math.hypot(*strip_section_mm(ctx["ch"]))
        else:
            td = NYLON_TENDON_D_MM
        out.append({"finger": i, "miss_mm": math.hypot(chx - hx, chy - hy),
                    "tol_mm": max(0.0, (hd - td) / 2), "hole_mm": hd,
                    "hole_xy": (hx, hy), "channel_xy": (chx, chy)})
    return out


def compile_design(d: Design, reg: dict, root: pathlib.Path | None = None,
                   finger: int | None = None) -> CompileResult:
    """Build and export every part of `d` (or only finger `finger` with its root and spools)."""
    folder = out_root_for(d, reg, root)
    res = CompileResult(design_id=d.design_id, restricted=is_restricted(d, reg))
    channels: dict = {"design_id": d.design_id,
                      "frame": "per finger: x along the chain from the proximal joint plane of "
                               "segment 0, z = 0 on the flexion face, y = 0 mid-plane, mm",
                      "fingers": []}
    count = {"steps": 0}
    joints_doc: dict = {"design_id": d.design_id,
                        "frame": channels["frame"] + "; y across the width",
                        "rule": "docs/decisions/2026-10-16-chain-joint-links.md",
                        "fingers": []}

    def emit(brick: Brick, name: str, extra: dict | None = None, base: dict | None = None):
        spec = reg[brick.type]
        p = dict(base) if base is not None else with_defaults(brick, spec)
        for k, v in (extra or {}).items():
            if k not in brick.params:
                p[k] = v
        count["steps"] += 1
        try:
            cad = load_cad(spec)
            pieces = cad.parts(p) if hasattr(cad, "parts") else [("", cad.build(p))]
        except (MissingTemplate, NotImplementedError) as e:
            res.missing.append(f"{name}: {e}")
            res.bom.append({"part": name, "brick": brick.type, "qty": 1,
                            "material": _material(p), "mass_g": None})
            return None, p
        count["steps"] += len(pieces) - 1
        # the template's own feasibility check, as the validator's brick_geometry runs it
        for e in brick_geometry(brick, spec, p):
            msg = f"{name}: brick_geometry: {e}"
            (res.geometry_warnings if _geometry_is_warning(e) else res.geometry).append(msg)
        # soft and hard parts of one brick (tip_nail_scoop pad and nail, the passive wrists)
        mats = cad.part_materials(p) if hasattr(cad, "part_materials") else {}
        orients = cad.part_orientations(p) if hasattr(cad, "part_orientations") else {}
        for suffix, part in pieces:
            pname = f"{name}_{suffix}" if suffix else name
            mat = mats.get(suffix, _material(p))
            stl, step = export_part(part, pname, folder)
            rec = PartRecord(name=pname, stl=stl, step=step, material=mat,
                             volume_mm3=round(part.volume, 2),
                             mass_g=round(_mass(part.volume, p, mat, brick.params, part.area), 3),
                             restricted=spec.restricted,
                             orientation=orients.get(
                                 suffix, str(spec.printability.get("orientation", "flat"))),
                             brick=brick.type,
                             slicer=slicer_settings(brick.params))
            res.parts.append(rec)
            res.bom.append({"part": pname, "brick": brick.type, "qty": 1,
                            "material": rec.material, "mass_g": round(rec.mass_g, 1)})
        for item in (cad.hardware(p) if hasattr(cad, "hardware") else []):
            res.bom.append({"brick": brick.type, "mass_g": None, **item})
        return cad, p

    def _check_only(brick: Brick, name: str, base: dict | None, extra: dict | None = None):
        """A brick built into a one-piece part: the parameters and the template check `emit`
        would use, no part of its own (2026-11-03)."""
        spec = reg[brick.type]
        p = dict(base) if base is not None else with_defaults(brick, spec)
        for k, v in (extra or {}).items():
            if k not in brick.params:
                p[k] = v
        try:
            cad = load_cad(spec)
        except (MissingTemplate, NotImplementedError) as e:
            res.missing.append(f"{name}: {e}")
            return None, p
        for e in brick_geometry(brick, spec, p):
            msg = f"{name}: brick_geometry: {e}"
            (res.geometry_warnings if _geometry_is_warning(e) else res.geometry).append(msg)
        for item in (cad.hardware(p) if hasattr(cad, "hardware") else []):
            res.bom.append({"brick": brick.type, "mass_g": None, **item})
        return cad, p

    # per-finger context the hub needs before the fingers are emitted (one rule with the
    # validator, `effective.finger_context` and `effective.hub_context`)
    finger_ctx = [finger_context(f, reg) for f in d.fingers]

    whole = finger is None
    hub_extra: dict = {}
    if whole:
        emit(d.mount, "mount")
        hub_d = None
        if d.hub is not None:
            hub_d = float(with_defaults(d.hub, reg[d.hub.type]).get("diameter_mm", 74.0))
        if d.wrist is not None:
            wcad, wp = emit(d.wrist, "wrist", {"hub_diameter_mm": hub_d or 74.0})
            if wcad is not None and hasattr(wcad, "tendon_points"):
                # wrist (y, z) -> palm (x, y) = (z, y)
                hub_extra["wrist_tendon_pts"] = [[z, y] for y, z in wcad.tendon_points(wp)]
            if wcad is not None and hasattr(wcad, "drum_params") and "spool" in reg:
                # the tendon pair's drive (2026-10-21, docs/decisions/2026-10-21-wrist-servo.md):
                # the drum on the servo's horn as a `spool` part, the servo in the BOM (its bay
                # is placed at Task 26, `WristCAD.bay`)
                from biogripper.grammar.schema import Brick as _Brick

                emit(_Brick(type="spool", params=wcad.drum_params(wp)), "wrist_drum")
                servo = wcad.servo_model(wp)
                res.bom.append({"part": "wrist_drive_servo", "brick": d.wrist.type, "qty": 1,
                                "material": servo, "mass_g": _servo_mass(reg, servo)})
        if d.hub is not None:
            emit(d.hub, "hub", hub_extra,
                 base=with_context(d.hub, reg, hub_context(d, reg)))
            # every root's channel over its palm hole (2026-11-04,
            # docs/decisions/2026-11-04-palm-root-hole-alignment.md)
            for r in palm_root_alignment(d, reg):
                if r["miss_mm"] > r["tol_mm"] + 1e-6:
                    res.geometry.append(
                        f"hub: f{r['finger']} root channel {r['miss_mm']:.2f} mm off its palm "
                        f"tendon hole ({r['hole_mm']} mm; tolerance {r['tol_mm']:.2f} mm)")

    for i, f in enumerate(d.fingers):
        if not whole and i != finger:
            continue
        ctx = finger_ctx[i]
        ch = ctx["ch"]
        rcad, rpar = emit(f.root, f"f{i}_root", {"seg_height_mm": ctx["seg_h"], "channel_mm": ch})
        chain = [_link_part(rcad, rpar, f"f{i}_root", None)]
        # one-piece runs (2026-11-03): their segments (and tip) are built into one part below
        runs = one_piece_runs(f, reg)
        run_of = {j: r for r in runs for j in r["segments"]}
        run_segs: dict[str, list[dict]] = {r["name"]: [] for r in runs}
        fports, x0 = [], 0.0
        for j, (s, p) in enumerate(zip(f.segments, segment_context(f, reg), strict=True)):
            name = f"f{i}_seg{j:02d}"
            if j in run_of:
                cad, p = _check_only(s, name, p)
                run_segs[run_of[j]["name"]].append({"p": p, "x0": x0, "brick": s})
            else:
                cad, p = emit(s, name, base=p)
            length = segment_length(cad, p)
            chain.append(_link_part(cad, p, name, (x0, x0 + length)))
            if j in run_of:
                chain[-1]["piece"] = f"f{i}_{run_of[j]['name']}"
            ports = []
            if cad is not None and hasattr(cad, "channel_ports"):
                for port in cad.channel_ports(p):
                    pt = port["point"]
                    ports.append({**port, "point": [round(pt[0] + x0, 4), pt[1], pt[2]]})
            fports.append({"part": name, "brick": s.type, "x0_mm": round(x0, 4), "ports": ports,
                           **({"printed_in": f"f{i}_{run_of[j]['name']}"} if j in run_of else {})})
            x0 += length
        for lk in f.locks:
            if lk.type != "intervertebral" and lk.type in reg and reg[lk.type].cad:
                emit(lk, f"f{i}_{lk.type}")
        # the last segment's distal section (`effective.tip_section_mm`, 2026-10-26)
        w_last, h_last = tip_section_mm(f, reg)
        tip_extra = {"width_mm": w_last, "height_mm": h_last, "channel_mm": ch}
        tip_run = next((r for r in runs if r["tip"]), None)
        if tip_run is not None:
            tcad, tpar = _check_only(f.tip, f"f{i}_tip", None, tip_extra)
        else:
            tcad, tpar = emit(f.tip, f"f{i}_tip", tip_extra)
        chain.append(_link_part(tcad, tpar, f"f{i}_tip", (x0, None)))
        if tip_run is not None:
            chain[-1]["piece"] = f"f{i}_{tip_run['name']}"
        pieces_doc = []
        for r in runs:
            tip_in = None
            if r["tip"] and tcad is not None:
                tL = float(tcad.pin_holes(tpar)["L"]) if hasattr(tcad, "pin_holes") else float(tpar.get("length_mm", 18.0))
                tip_in = {"part": tcad.build(tpar), "x0": x0, "L": tL, "W": w_last, "H": h_last,
                          "brick": f.tip, "p": tpar, "cad": tcad}
            pieces_doc.append(_emit_piece(i, r, run_segs[r["name"]], tip_in, reg, folder, res, count))
        strip = f.antagonist is not None and f.antagonist.type == "return_strip"
        links = chain_links(chain, strip=strip)
        if f.antagonist is not None:   # one rule with the validator (`links.antagonist_context`)
            emit(f.antagonist, f"f{i}_return", antagonist_params(links, x0))
        _emit_links(i, links, folder, reg, res, count)
        joints_doc["fingers"].append({"finger": i, **links,
                                      **({"one_piece": pieces_doc} if pieces_doc else {})})
        strips = []
        for k, t in enumerate(f.tendons):
            rp = with_defaults(t.route, reg[t.route.type])
            row = {"part": f"f{i}_tendon{k}", "brick": t.route.type, "qty": 1,
                   "material": rp.get("tendon", "nylon_0_7"), "mass_g": 0.5}
            if row["material"] == "tpu_strip":   # the strip that passes the channel (2026-10-21)
                sw, st = strip_section_mm(float(rp.get("channel_mm", 1.5)))
                row["section_mm"] = [sw, st]
                strips.append({"tendon": k, "channel_mm": float(rp.get("channel_mm", 1.5)),
                               "section_mm": [sw, st]})
            res.bom.append(row)
            if t.actuator.type == "spool":   # the pulley follows the route's tendon (2026-10-21)
                cad, ap = emit(t.actuator, f"f{i}_spool{k}", spool_context(rp))
                servo = str(ap.get("servo", "xl330_m288"))
                res.bom.append({"part": f"f{i}_servo{k}", "brick": "spool", "qty": 1,
                                "material": servo, "mass_g": _servo_mass(reg, servo)})
        for j, s in enumerate(f.segments):
            if s.type.startswith("dxl_"):
                servo = str(with_defaults(s, reg[s.type]).get("servo", "xl330_m288"))
                res.bom.append({"part": f"f{i}_seg{j:02d}_servo", "brick": s.type, "qty": 1,
                                "material": servo, "mass_g": _servo_mass(reg, servo)})
        channels["fingers"].append({"finger": i, "segments": fports,
                                    # strip tendons only, so cord-route outputs are unchanged
                                    **({"strip_tendons": strips} if strips else {})})

    # one coupler for every coupled tendon: yoke, spool and one servo in the palm's bay
    # (docs/decisions/2026-10-20-palm-fit.md, section 3); the first tendon's parameters
    coupled = coupler_tendons(d)
    if whole and coupled and "coupler" in reg:
        ccad, cp = emit(coupled[0].actuator, "hub_coupler", coupler_context(d, reg))
        # a strip's yoke end (2026-11-04, docs/decisions/2026-11-04-coupler-strip-tendons.md):
        # the tab and dowel go on the tendon's BOM row and its channels.json entry
        ends = ccad.strip_ends(cp) if ccad is not None and hasattr(ccad, "strip_ends") else []
        if any(e is not None for e in ends):
            ids = [(i, k) for i, f in enumerate(d.fingers) for k, t in enumerate(f.tendons)
                   if t.actuator.type == "coupler"]
            rows = {str(b.get("part")): b for b in res.bom}
            by_f = {c["finger"]: c for c in channels["fingers"]}
            for q, ((i, k), e) in enumerate(zip(ids, ends, strict=True)):
                if e is None:
                    continue
                end = {"input": q, "tab_mm": [e["w_tab"], e["t"], e["L_tab"]],
                       "taper_mm": e["taper"], "hole_mm": e["hole"],
                       "hole_from_end_mm": e["hole_from_end"], "dowel_mm": e["dowel_mm"],
                       "slot_mm": e["slot_mm"]}
                if f"f{i}_tendon{k}" in rows:
                    rows[f"f{i}_tendon{k}"]["yoke_end"] = end
                for s in by_f.get(i, {}).get("strip_tendons", []):
                    if s["tendon"] == k:
                        s["yoke_end"] = end
        servo = str(cp.get("servo", "xl330_m288"))
        res.bom.append({"part": "hub_coupler_servo", "brick": "coupler", "qty": 1,
                        "material": servo, "mass_g": _servo_mass(reg, servo)})

    if whole and d.wrist is not None and d.wrist.type.startswith("dxl_"):
        servo = str(with_defaults(d.wrist, reg[d.wrist.type]).get("servo", "xl330_m288"))
        res.bom.append({"part": "wrist_servo", "brick": d.wrist.type, "qty": 1,
                        "material": servo, "mass_g": _servo_mass(reg, servo)})

    n = insert_count(d, reg, finger)
    res.bom.append({"part": "heat_set_insert_m3", "brick": "interface", "qty": n,
                    "material": "brass", "mass_g": round(INSERT_MASS_G * n, 1)})
    res.inserts = n
    res.assembly_steps = count["steps"] + n
    res.mass_g = round(sum(p.mass_g for p in res.parts) + INSERT_MASS_G * n, 1)

    folder.mkdir(parents=True, exist_ok=True)
    (folder / "compile.json").write_text(json.dumps(res.to_dict(), indent=2))
    (folder / "channels.json").write_text(json.dumps(channels, indent=2))
    (folder / "joints.json").write_text(json.dumps(joints_doc, indent=2))
    return res


_link_part = link_part   # moved to `links.link_part` (2026-10-20); old name for scripts


def _emit_piece(i: int, run: dict, segs: list[dict], tip: dict | None, reg: dict,
                folder: pathlib.Path, res: CompileResult, count: dict) -> dict:
    """One one-piece chain part `f<i>_chain<a>` (2026-11-03, `vertebra.one_piece`): built in the
    finger frame, exported centred on its bounding box (the part-frame convention); its centre
    in the finger frame, the segments and the bridges go to `joints.json`."""
    from build123d import Pos

    from biogripper.compiler.mjcf.calibration import CalibParams

    from .vertebra import bridge_stiffness_nmm_per_rad, one_piece, one_piece_joints

    spec = reg["vertebra"]
    name = f"f{i}_{run['name']}"
    p0 = segs[0]["p"]
    bridge = float(p0.get("bridge_mm", spec.params["bridge_mm"].default))
    part = one_piece(segs, tip, bridge)
    bb = part.bounding_box()
    c = ((bb.min.X + bb.max.X) / 2, (bb.min.Y + bb.max.Y) / 2, (bb.min.Z + bb.max.Z) / 2)
    part = part.moved(Pos(-c[0], -c[1], -c[2]))
    mat = "tpu95a"
    explicit = dict(segs[0]["brick"].params)
    stl, step = export_part(part, name, folder)
    rec = PartRecord(name=name, stl=stl, step=step, material=mat,
                     volume_mm3=round(part.volume, 2),
                     mass_g=round(_mass(part.volume, p0, mat, explicit, part.area), 3),
                     restricted=spec.restricted,
                     orientation=str(spec.printability.get("orientation", "pin_axis_vertical")),
                     brick="vertebra", slicer=slicer_settings(explicit))
    res.parts.append(rec)
    members = [f"f{i}_seg{j:02d}" for j in run["segments"]] + ([f"f{i}_tip"] if tip else [])
    res.bom.append({"part": name, "brick": "vertebra", "qty": 1, "material": mat,
                    "mass_g": round(rec.mass_g, 1), "one_piece": members})
    count["steps"] += 1
    try:
        E = float(CalibParams.load().data["materials"]["tpu95a"]["modulus_mpa"]["value"])
    except (KeyError, TypeError, FileNotFoundError):
        E = 26.0
    joints = one_piece_joints(segs, tip, bridge)
    for k, j in enumerate(joints):
        j["proximal"], j["distal"] = members[k], members[k + 1]
        j["stiffness_nmm_per_rad"] = round(bridge_stiffness_nmm_per_rad(j, E), 3)
    return {"part": name, "members": members, "segments": run["segments"], "tip": bool(tip),
            "centre_mm": [round(v, 4) for v in c], "bridge_mm": bridge, "modulus_mpa": E,
            "modulus_source": "hardware/calibration/params.yaml materials.tpu95a.modulus_mpa",
            "bridges": joints}


def _emit_links(i: int, links: dict, folder: pathlib.Path, reg: dict, res: CompileResult,
                count: dict) -> None:
    """Loop sheet part and BOM rows for the link loops (one row per loop size) and the 2 mm
    pins (one row per length) of finger `i`."""
    joints = [j for j in links["joints"] if j.get("linked")]
    if joints and "link_loop" in reg:
        spec = reg["link_loop"]
        lp = {k: v.default for k, v in spec.params.items() if v.default is not None}
        cad = load_cad(spec)
        centres = [j["loop_centre_mm"] for j in joints for _ in range(j["loops"])]
        sheet = cad.sheet(centres, lp)
        name = f"f{i}_loops"
        mat = str(lp.get("material", "tpu95a"))
        stl, step = export_part(sheet, name, folder)
        rec = PartRecord(name=name, stl=stl, step=step, material=mat,
                         volume_mm3=round(sheet.volume, 2),
                         mass_g=round(_mass(sheet.volume, {}, mat, {"infill_pct": 100}, sheet.area), 3),
                         restricted=spec.restricted,
                         orientation=str(spec.printability.get("orientation", "pin_axis_vertical")),
                         brick="link_loop")
        res.parts.append(rec)
        per = {}
        for c in centres:
            per[c] = per.get(c, 0) + 1
        for c, n in sorted(per.items(), reverse=True):
            one = cad.build({**lp, "centre_mm": c}).volume
            res.bom.append({"part": f"f{i}_link_loop_c{c:.1f}", "brick": "link_loop", "qty": n,
                            "material": mat, "mass_g": round(n * _mass(one, {}, mat, {"infill_pct": 100}), 2),
                            "centre_mm": c, "printed_on": name,
                            "joints": [j["joint"] for j in joints if j["loop_centre_mm"] == c]})
        count["steps"] += len(centres)
    by_len: dict[float, list[str]] = {}
    for P in links["pins"]:
        if P["loops_per_side"] or P["strip_cheek"]:
            by_len.setdefault(P["length_mm"], []).append(P["part"])
    for L, who in sorted(by_len.items(), reverse=True):
        res.bom.append({"part": f"f{i}_pin_2x{L:g}", "brick": "interface", "qty": len(who),
                        "material": "steel", "length_mm": L,
                        "mass_g": round(len(who) * L * PIN_STEEL_G_PER_MM, 2), "parts": who})
        count["steps"] += len(who)
