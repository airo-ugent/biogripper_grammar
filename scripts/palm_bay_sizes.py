"""Drum diameter, height and solid mass for N XL330 bays under the palm (docs/decisions/
2026-10-20-palm-fit.md section 3; usage: uv run python scripts/palm_bay_sizes.py). Each bay one XL330 standing
horn up (D vertical) with its spool on the horn, arranged radially, 1.6 mm walls."""
import math

from biogripper.compiler.cad.hub import polygon_gap
from biogripper.compiler.cad.kit import servo

S = servo("xl330_m288")
W, H, D = S["body_mm"]
C = 0.3
WALL = 1.6
PLA = 1.24e-3  # g / mm3


def comps(r_spool, r0, horn_out, ang):
    """Servo rectangle and spool disc (32-gon) of one bay, radial from r0, turned by ang."""
    w, h = W + 2 * C, H + 2 * C
    hx = (h - (S["horn_from_top_mm"] + C)) if horn_out else (S["horn_from_top_mm"] + C)
    rs = r_spool + 2.0 + 0.5            # spool flange + 0.5 mm clearance
    rect = [(r0, -w / 2), (r0 + h, -w / 2), (r0 + h, w / 2), (r0, w / 2)]
    disc = [(r0 + hx + rs * math.cos(t), rs * math.sin(t))
            for t in [2 * math.pi * i / 32 for i in range(32)]]
    c, s = math.cos(ang), math.sin(ang)
    rot = lambda P: [(c * x - s * y, s * x + c * y) for x, y in P]
    return [rot(rect), rot(disc)]


def drum(n, r_spool):
    best = None
    for horn_out in (True, False):
        if n == 1:
            parts = comps(r_spool, 0.0, horn_out, 0.0)
            xs = [x for P in parts for x, _ in P]
            ys = [y for P in parts for _, y in P]
            cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
            R = max(math.hypot(x - cx, y - cy) for P in parts for x, y in P)
        else:
            r0 = -20.0
            while True:
                bays = [comps(r_spool, r0, horn_out, 2 * math.pi * k / n) for k in range(n)]
                g = min(polygon_gap(A, B) for i in range(n) for j in range(i + 1, n)
                        for A in bays[i] for B in bays[j])
                if g >= WALL:
                    break
                r0 += 0.1
            R = max(math.hypot(x, y) for b in bays for P in b for x, y in P)
        if best is None or R < best[0]:
            best = (R, horn_out)
    Dd = 2 * (best[0] + WALL)
    h = D + 2 * C + S["horn_proud_mm"] + 11.5 + 1.0 + WALL   # servo, horn, spool, gap, floor
    pockets = n * ((W + 2 * C) * (H + 2 * C) + math.pi * (r_spool + 2.5) ** 2 * 0.5)
    vol = (math.pi * Dd ** 2 / 4) * h - pockets * (h - WALL)
    return Dd, h, vol * PLA, best[1]


for r in (7.0, 10.0, 12.75, 15.0):
    for n in (1, 2, 3):
        Dd, h, m, out = drum(n, r)
        print(f"r {r:5.2f} n {n}: drum D {Dd:5.1f} mm, height {h:4.1f} mm, solid PLA ~{m:4.0f} g (at 15 % infill ~{m * (0.35 + 0.65 * 0.15):3.0f} g), "
              f"servos {n * S['mass_g']} g, horn {'out' if out else 'in'}")
