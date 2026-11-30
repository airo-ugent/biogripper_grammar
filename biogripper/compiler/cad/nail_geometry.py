"""Derived dimensions of the `tip_nail_scoop` brick, shared by the CAD template and the MJCF
builder. Pure Python (no build123d import), so `build_mjcf` sizes its geoms from the same
numbers the template cuts. Decision: `docs/decisions/2026-10-14-tip-nail-scoop-template.md`.

Part frame of `base.py`: +X distal, +Z the flexion (contact) side, Y across the width, the
brick's bounding box centred on the origin. All lengths in mm, angles in degrees unless named
`*_rad`.

Layout along X (proximal face at -L/2, nail edge at +L/2):

    -L/2 .. -L/2 + 4.0   pin zone: the mech_in pin hole (as every tip) and the blind tendon
                         channel (3.2 mm deep); no slot here
    x_s0 .. x_p          nail tang in the pad slot (press fit)
    x_p .. L/2           the nail blade, `protrusion_mm` past the pad, ending in the wedge

Section (Z): the TPU pad is `pad_mm` thick above the nail (contact side), the nail body is
`edge_mm + 1.2` thick, the rest of the height is the dorsal TPU under the nail. The wedge: the
nail's contact-side face is flat; its dorsal face slants up to the edge at `wedge_deg`; the
edge land is `edge_mm` thick. The pad's distal contact edge is ramped at 45 degrees down to the
nail's top face, so the nail blends into the pad with no step.

One-way hinge (`yield_deg` > 0): a slit across the pad at x_c leaves two TPU side webs beside
the nail slot (Z extent the nail thickness, Y width the side walls); they are the flexure, on
the nail's mid-plane. The nail's tail (3 mm proximal of the hinge) sits in a pocket in the pad
base: on the pocket floor with zero clearance (the rigid direction: an edge load toward the
contact side or along -X presses the tail on the floor), under a roof whose clearance lets the
tail rise until the blade has turned `yield_deg` toward the dorsal side (the hard stop, a face
of the nail body). The dorsal half of the slit is relieved so the TPU faces never close first.
The relief runs proximally at most to the pin zone; on a tall last segment (more TPU under the
nail, a longer relief) the hinge, the nail's tail and the tail pocket move distally by the
shortfall when the sleeve keeps MIN_TANG of nail tang (the hinge shift,
`docs/decisions/2026-10-20-nail-scoop-hinge-shift.md`; `hinge["shift"]`, a warning message).
"""

from __future__ import annotations

import math

PIN_R = 1.0
PIN_EDGE = PIN_R + 1.2          # tips.PIN_EDGE: pin hole centre to the proximal and dorsal faces
PIN_ZONE = PIN_EDGE + PIN_R + 0.8   # 4.0 mm: pin hole plus a 0.8 mm wall before the slot
CHANNEL_DEPTH = PIN_ZONE - 0.8  # blind tendon channel, stops 0.8 mm before the slot
MIN_SKIN = 0.8                  # TPU 95A minimum wall (printability.min_wall_mm)
SIDE_WALL = 1.2                 # TPU wall either side of the nail slot (the hinge webs)
NAIL_BACK = 1.2                 # nail body = edge_mm + 1.2 mm (three 0.4 mm lines)
MIN_TANG = 3.0                  # nail tang held in the pad (press fit) or in the sleeve
TAIL = 3.0                      # hinge to the nail's tail end (the stop lever)
MIN_SLIT = 1.6                  # hinge length (slit width) at small yield angles
MAX_STRAIN = 0.25               # bending strain of the TPU webs at the stop
RELIEF_MARGIN = 0.05            # extra slope of the dorsal slit relief
STOP_END_MARGIN = 0.2           # tail end clearance beyond its travel at the stop


def _g(p: dict, key: str, default: float) -> float:
    v = p.get(key, default)
    return float(default if v is None else v)


def _rise(th: float, T: float) -> float:
    """Rise of the tail's top corner (TAIL proximal of the hinge, T/2 above it) at angle th."""
    return TAIL * math.sin(th) - (T / 2) * (1 - math.cos(th))


def nail_scoop_geometry(p: dict) -> dict:
    """All derived dimensions plus `messages` (what `check()` reports) and `unbuildable`, the
    clauses no part can be built with (height under nail + two skins, no room for the tang):
    since 2026-10-21 they are failing messages, not exceptions
    (docs/decisions/2026-10-21-nail-scoop-unbuildable.md); the template's `build` raises on them.

    `p` are the brick's effective parameters plus the compiler's context `width_mm`,
    `height_mm` (the last segment's section, 16 x 10 mm standalone), `channel_mm`, `wall_mm`,
    and the fit-class clearance `fit_mm` (default 0, Task 18)."""
    L = _g(p, "length_mm", 18.0)
    W = _g(p, "width_mm", 16.0)
    H = _g(p, "height_mm", 10.0)
    nw = _g(p, "nail_width_mm", 16.0)
    prot = _g(p, "protrusion_mm", 2.0)
    e = _g(p, "edge_mm", 0.8)
    a = _g(p, "wedge_deg", 25.0)
    pad = _g(p, "pad_mm", 3.0)
    Y = _g(p, "yield_deg", 0.0)
    ch = _g(p, "channel_mm", 1.5)
    wall = _g(p, "wall_mm", 1.2)
    fit = _g(p, "fit_mm", 0.0)
    msgs: list[str] = []
    unbuildable: list[str] = []     # clauses no part can be built with (`build` raises)
    name = "tip_nail_scoop"

    if not 0 < a < 90:
        raise ValueError(f"{name}: wedge clause: wedge_deg {a:g} outside (0, 90)")
    T = e + NAIL_BACK
    Wp = max(W, nw + 2 * SIDE_WALL)
    side = (Wp - nw) / 2
    # nail width: no failing clause. A nail wider than the section less two side walls grows
    # the pad (by design, the bounding box is the pad width); `pad_grown_mm` says by how much
    # (2.4 mm at the standalone defaults, 16 mm nail on a 16 mm section)

    # pad over the nail; the dorsal TPU under the nail keeps MIN_SKIN
    pad_eff = pad
    if H - pad - T < MIN_SKIN:
        pad_eff = H - T - MIN_SKIN
        msgs.append(f"{name}: height clause: height {H:.1f} mm leaves {H - pad - T:.1f} mm of "
                    f"TPU under the {T:.1f} mm nail (needs {MIN_SKIN}); pad over the nail "
                    f"reduced to {pad_eff:.1f} mm")
        if pad_eff < MIN_SKIN:
            # unbuildable (2026-10-21): a failing message, not an exception, so `check()`,
            # `pin_holes()` and the couplings run and the validator rejects the design; the
            # pad is clamped to the skin so the derived numbers stay finite; `build` refuses
            msgs.append(f"{name}: height clause: height {H:g} mm cannot hold a {T:.1f} mm "
                        f"nail between two {MIN_SKIN} mm TPU skins (needs {T + 2 * MIN_SKIN:.1f} "
                        f"mm; lower edge_mm or a taller last segment)")
            unbuildable.append("height")
            pad_eff = MIN_SKIN
    z_t = H / 2 - pad_eff
    z_b = z_t - T

    x0 = -L / 2
    x_p = L / 2 - prot
    x_s0 = x0 + PIN_ZONE
    if x_p - x_s0 < MIN_TANG:
        msgs.append(f"{name}: pad length clause: pad length {L - prot:.1f} mm (length_mm "
                    f"{L:g} - protrusion_mm {prot:g}) holds only {x_p - x_s0:.1f} mm of nail "
                    f"tang (needs {MIN_TANG} after the {PIN_ZONE} mm pin zone); lengthen "
                    f"length_mm or shorten protrusion_mm")
        if x_p - x_s0 < 0.5:
            msgs.append(f"{name}: pad length clause: no room for the nail tang "
                        f"(length_mm {L:g} - protrusion_mm {prot:g})")
            unbuildable.append("pad length")
    r = (T - e) / math.tan(math.radians(a))          # wedge run, edge to full nail thickness

    hinge = None
    if Y > 0 and not unbuildable:
        th = math.radians(Y)
        s = max(MIN_SLIT, (T / 2) * th / MAX_STRAIN)
        g_max = pad_eff - MIN_SKIN                    # room above the tail under the contact skin
        th_eff = th
        if _rise(th, T) > g_max:
            lo, hi = 0.0, th
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if _rise(mid, T) <= g_max else (lo, mid)
            th_eff = lo
        g = max(0.0, _rise(th_eff, T))
        c_end = max(0.0, (T / 2) * math.sin(th_eff) - TAIL * (1 - math.cos(th_eff))) \
            + STOP_END_MARGIN
        hx_s0 = x0 + PIN_ZONE + c_end
        x_c = hx_s0 + TAIL
        sleeve = x_p - (x_c + s / 2)
        z_h = (z_t + z_b) / 2
        d_max = z_h + H / 2
        k_rel = max(0.0, math.sin(th_eff) - s * (1 + math.cos(th_eff)) / (2 * d_max)) \
            + RELIEF_MARGIN
        relief = k_rel * (z_b + H / 2)
        need = PIN_ZONE + c_end + TAIL + s / 2 + MIN_TANG
        room = x_c - s / 2 - (x0 + PIN_ZONE)          # tail pocket length under the relief
        # hinge shift (2026-10-20, docs/decisions/2026-10-20-nail-scoop-hinge-shift.md): when
        # the relief is longer than the room before the pin zone and the sleeve can spare the
        # shortfall, the hinge, the nail's tail and the tail pocket move distally by it; the
        # solid TPU behind the pin zone grows by the same amount. The stop clause depends on
        # pad_mm only, so the shift cannot break it.
        shift = 0.0
        short = relief - room
        if relief > room and sleeve >= MIN_TANG and sleeve - short >= MIN_TANG:
            shift = short
            hx_s0 += shift
            x_c += shift
            sleeve -= shift
            room = relief                              # by construction
            msgs.append(f"{name}: relief clause: yield_deg {Y:g} needs a dorsal slit relief of "
                        f"{relief:.1f} mm over the {z_b + H / 2:.1f} mm of TPU under the nail; "
                        f"hinge moved distally by {shift:.1f} mm (hinge "
                        f"{x_c - x0:.1f} mm from the proximal face, {sleeve:.1f} mm of nail "
                        f"tang left in the sleeve)")
        if sleeve < MIN_TANG:
            msgs.append(f"{name}: pad length clause: yield_deg {Y:g} needs a pad of at least "
                        f"{need:.1f} mm (pin zone {PIN_ZONE}, tail {c_end + TAIL:.1f}, half slit "
                        f"{s / 2:.1f}, tang {MIN_TANG}); length_mm {L:g} - protrusion_mm {prot:g} "
                        f"is {L - prot:.1f}; built rigid")
        if relief > room:
            why = (f"; the hinge cannot move distally by the {short:.1f} mm missing: the sleeve "
                   f"would keep {sleeve - short:.2f} mm of nail tang (needs {MIN_TANG})"
                   if sleeve >= MIN_TANG else "")
            msgs.append(f"{name}: relief clause: yield_deg {Y:g} (stop "
                        f"{math.degrees(th_eff):.1f} deg) needs a dorsal slit relief of "
                        f"{relief:.1f} mm over the {z_b + H / 2:.1f} mm of TPU under the nail "
                        f"(height {H:g} - pad_mm {pad_eff:g} - nail {T:.1f}); the tail pocket "
                        f"leaves {room:.1f} mm before the pin zone{why}; built rigid (raise "
                        f"pad_mm, lower yield_deg, lengthen the pad or a lower last segment)")
        if sleeve >= MIN_TANG and relief <= room:
            if th_eff < th - 1e-6:
                msgs.append(f"{name}: stop clause: pad_mm {pad_eff:.1f} leaves room for a stop "
                            f"at {math.degrees(th_eff):.1f} deg, not yield_deg {Y:g}; raise "
                            f"pad_mm")
            x_s0 = hx_s0
            hinge = {"x_c": x_c, "z_h": z_h, "slit": s, "roof": g,
                     "pocket_x0": x0 + PIN_ZONE + shift, "relief": relief,
                     "stop_deg": math.degrees(th_eff), "web_w": 2 * side, "web_t": T,
                     "shift": shift}

    # nose ramp: 45 degrees from the contact plane to the nail top at the pad face, kept off
    # the hinge slit
    ramp = min(pad_eff, 0.5 * (x_p - x_s0))
    if hinge is not None:
        ramp = min(ramp, max(0.0, x_p - (hinge["x_c"] + hinge["slit"] / 2) - 0.5))

    return {
        "L": L, "W": W, "H": H, "Wp": Wp, "side": side, "nail_w": nw, "prot": prot, "edge": e,
        "wedge_deg": a, "pad": pad_eff, "T": T, "z_t": z_t, "z_b": z_b, "x0": x0, "x_p": x_p,
        "x_s0": x_s0, "x_r": L / 2 - r, "run": r, "ramp": ramp, "fit": fit,
        "channel": ch, "channel_z": H / 2 - wall - ch / 2, "channel_depth": CHANNEL_DEPTH,
        "hinge": hinge, "pad_grown_mm": Wp - W, "messages": msgs, "unbuildable": unbuildable,
    }


def nail_profile(g: dict) -> list[tuple[float, float]]:
    """The nail's side profile (X, Z), counter-clockwise; extruded over the nail width."""
    xr = max(g["x_r"], g["x_s0"])
    zr = g["z_b"] if xr == g["x_r"] else g["z_t"] - g["edge"] - (g["L"] / 2 - xr) * math.tan(
        math.radians(g["wedge_deg"]))
    return [(g["x_s0"], g["z_b"]), (xr, max(g["z_b"], zr)), (g["L"] / 2, g["z_t"] - g["edge"]),
            (g["L"] / 2, g["z_t"]), (g["x_s0"], g["z_t"])]


def hinge_stiffness_nmm(g: dict, modulus_mpa: float) -> float:
    """Return stiffness of the one-way hinge, N mm/rad: the two TPU side webs as one beam,
    E (2 side) T^3 / (12 slit) (the flexure brick's law)."""
    h = g["hinge"]
    if h is None:
        return 0.0
    return modulus_mpa * h["web_w"] * h["web_t"] ** 3 / (12 * h["slit"])


__all__ = ["hinge_stiffness_nmm", "nail_profile", "nail_scoop_geometry"]
