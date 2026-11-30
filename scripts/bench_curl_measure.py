"""Measure the bench curl of first finger v3 from the bench video (2026-11-10 record).

Repeatable measurement for `experiments/calibration/first-finger-v3-bench-curl-2026-11-10/`
(sim-engineer, 2026-11-11). The video stays out of the repo (Slack inbox, AIRO OneDrive); the
script reads it with OpenCV and writes per-step values next to the record:

  uv run python scripts/bench_curl_measure.py <video.mp4> [--frames-dir <scratch>]

Method (no manual points; every value comes from thresholds stated here):
1. Reference: the white root block under the chain (HSV V > 165, S < 125, rows 600 to 950,
   the largest compact blob 60 to 200 px wide). Its top-left corner is the per-frame
   translation reference; the slope of its top edge (per-column first white row, line fit) is
   the camera roll; its width `bw` (105 px in view 1, 97 px in view 2 after about 60 s of video)
   is the scale between the two camera views.
2. Finger: dark pixels (V < 70, closed 5x5) in a box from 60 bw/105 px left of the block to
   120 bw/105 px right of it and 460 bw/105 px above it; the connected component that holds most
   dark pixels in the 40 rows just above the block (the strip yoke and seg00).
3. Points: the tip top (mean x of the component's top 12 rows, at the top row; this is the top
   of the strip's tip yoke, which can turn on its pin) and the tip pin (the light 2 mm pin hole:
   the largest hole of 6 to 200 px in the component's top 60 rows; the pin sits in the tip, so
   it moves with the tip). Base point: the block's top edge at its centre (the root's top face).
4. Chord angles: base -> pin (`chord_pin_deg`, the primary curl measure) and base -> top
   (`chord_top_deg`) against the block's vertical (camera roll removed), positive to the
   flexion side (right in the video). Chord lengths in mm with the scale from the run-1 rest
   chord to the top = the MJCF's root-top to tip-top length (107.9 mm), in-plane assumption.
5. Proximal axis (`prox_axis_deg`, view 1 only; the dark cabinet behind the base in view 2):
   the outermost flexion-side point of the component per 20-row band over the lowest 130 rows
   (seg00 to seg02), a line through them; its tilt against the block's vertical.
6. Per-joint angles and the tip tangent are not measured: the segments' joint lines are not
   resolved at about 3.7 px/mm with the focus on the background, and the strip's yoke covers the
   tip's outline.
7. Time alignment: the log's step intervals (P0, move and hold rows of each step, return rows)
   are slid over the video's chord-angle trace; per run the offset with the least within-interval
   variance (grid 4 to 9 s, one frame) is used.
8. Per step: the frames of the last 0.6 s of each hold (18 frames). Value = mean; the change
   against the run's step 0 (`d_*`) carries `unc_d_*` = the quadrature sum of both standard
   errors, both changes when the offset moves by 0.2 s, the change when the base point moves by
   10 px (2.7 mm) sideways, and a floor (FLOOR_DEG, FLOOR_MM).
"""

from __future__ import annotations

import argparse
import csv
import math
import pathlib

import cv2
import numpy as np

from biogripper.sim import curl_fit as CF

ROOT = pathlib.Path(__file__).resolve().parents[1]
RECORD = ROOT / "experiments/calibration/first-finger-v3-bench-curl-2026-11-10"
LOG = RECORD / "ax12_protocol_1745.csv"
OUT_CSV = RECORD / "bench-curl-angles.csv"
SHEET = RECORD / "bench-curl-contact-sheet.png"
FPS = 30.0
HOLD_TAIL_S = 0.6
BASE_SHIFT_PX = 10
OFFSET_SHIFT_S = 0.2
VIEW2_FROM_S = 59.5            # video time of the camera view change (block jump)
FLOOR_DEG = 0.5                # segmentation floor: run 3 steps 1 to 5 (horn inside the dead band) span -0.2 to +0.5 deg
FLOOR_MM = {1: 0.5, 2: 1.5}    # lengths: view 2 drifts by up to 1.9 mm with the finger still (run 3 steps 3 to 5)
CHAIN_MM = 107.9               # MJCF root top (z 84.0 mm) to tip top (191.9 mm), straight pose


def block(frame_hsv: np.ndarray):
    wm = ((frame_hsv[..., 2] > 165) & (frame_hsv[..., 1] < 125)).astype(np.uint8)
    wm[:600] = 0
    wm[950:] = 0
    wm = cv2.morphologyEx(wm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    nl, _, st, _ = cv2.connectedComponentsWithStats(wm)
    cands = [st[i] for i in range(1, nl)
             if 60 < st[i][2] < 200 and 40 < st[i][3] < 160 and st[i][4] > 0.6 * st[i][2] * st[i][3]]
    bx, by, bw, bh, _ = max(cands, key=lambda s: s[4])
    cols = np.arange(bx + 10, bx + bw - 10)
    tops = []
    for c in cols:
        r = np.nonzero(wm[by - 5:by + bh, c])[0]
        tops.append(by - 5 + r[0] if len(r) else np.nan)
    tops = np.array(tops, float)
    ok = ~np.isnan(tops)
    slope = float(np.polyfit(cols[ok], tops[ok], 1)[0])
    return int(bx), int(by), int(bw), int(bh), slope


def measure_frame(frame_bgr: np.ndarray) -> dict:
    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    bx, by, bw, bh, slope = block(hsv)
    s = bw / 105.0
    x0, x1, y0, y1 = int(bx - 60 * s), int(bx + bw + 120 * s), int(by - 460 * s), int(by - 2)
    m = (hsv[y0:y1, x0:x1, 2] < 70).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    _, lab, _, _ = cv2.connectedComponentsWithStats(m)
    bot = lab[-40:, int(30 * s):int(30 * s + bw * 0.8)]
    ids, cnt = np.unique(bot[bot > 0], return_counts=True)
    comp = lab == ids[np.argmax(cnt)]
    ys, xs = np.nonzero(comp)
    yt = int(ys.min())
    tipx = float(xs[ys <= yt + 12].mean()) + x0
    tipy = float(yt + y0)
    # tip pin: the light hole in the dark tip/yoke (holes of the component near its top)
    top = comp[: int(yt + 60 * s)].astype(np.uint8)
    filled = top.copy()
    ff = np.zeros((filled.shape[0] + 2, filled.shape[1] + 2), np.uint8)
    cv2.floodFill(filled, ff, (0, 0), 1)
    holes = ((filled == 0) & (top == 0)).astype(np.uint8)
    pinx = piny = float("nan")
    nh, _, hst, hcen = cv2.connectedComponentsWithStats(holes)
    cands = [(hst[i][4], hcen[i]) for i in range(1, nh) if 6 <= hst[i][4] <= 200 and hcen[i][1] > yt]
    if cands:
        _, c = max(cands, key=lambda a: a[0])
        pinx, piny = float(c[0]) + x0, float(c[1]) + y0
    # proximal axis: right (flexion-side) edge of seg00 to seg02, the outermost point per 20 rows
    pts = []
    for r0 in range(comp.shape[0] - int(130 * s), comp.shape[0] - 4, int(20 * s)):
        best = None
        for r in range(r0, min(r0 + int(20 * s), comp.shape[0])):
            c = np.nonzero(comp[r])[0]
            if len(c) and (best is None or c[-1] > best[1]):
                best = (r, c[-1])
        if best:
            pts.append(best)
    prox = float("nan")
    if len(pts) >= 4:
        pr = np.array(pts, float)
        prox = -math.degrees(math.atan(np.polyfit(pr[:, 0], pr[:, 1], 1)[0]))
    roll = math.degrees(math.atan(slope))
    return {"bx": bx, "by": by, "bw": bw, "bh": bh, "roll_deg": roll, "tipx": tipx, "tipy": tipy,
            "pinx": pinx, "piny": piny, "prox_axis_deg": prox - roll}


def per_frame(video: pathlib.Path) -> list[dict]:
    cap = cv2.VideoCapture(str(video))
    rows, n = [], 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        r = measure_frame(f)
        r["frame"], r["t"] = n, n / FPS
        rows.append(r)
        n += 1
    return rows


def chord(rows: list[dict], base_shift_px: float = 0.0, point: str = "tip") -> tuple[np.ndarray, np.ndarray]:
    ang, ln = [], []
    for r in rows:
        bxc = r["bx"] + 0.5 * r["bw"] + base_shift_px * r["bw"] / 105.0
        a, L = CF.chord_angle_deg((bxc, r["by"]), (r[f"{point}x"], r[f"{point}y"]), r["roll_deg"])
        ang.append(a)
        ln.append(L / r["bw"])
    return np.array(ang), np.array(ln)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--log", default=str(LOG))
    ap.add_argument("--out", default=str(OUT_CSV))
    ap.add_argument("--frames-dir", default=None, help="scratch folder for the per-frame CSV and hold crops")
    ap.add_argument("--sheet", default=str(SHEET))
    args = ap.parse_args()
    video = pathlib.Path(args.video)
    rows = per_frame(video)
    t = np.array([r["t"] for r in rows])
    ang, ln = chord(rows)
    log = CF.read_log(pathlib.Path(args.log))
    offsets = {run: CF.fit_time_offset(t, ang, CF.step_intervals(log, run)) for run in sorted(log)}
    print("video - log offset per run (s):", {k: round(v, 3) for k, v in offsets.items()})
    if args.frames_dir:
        fd = pathlib.Path(args.frames_dir)
        fd.mkdir(parents=True, exist_ok=True)
        with (fd / "per_frame.csv").open("w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]) + ["chord_deg", "chord_bw"])
            w.writeheader()
            for r, a, L in zip(rows, ang, ln):
                w.writerow({**r, "chord_deg": a, "chord_bw": L})
    ang_b, _ = chord(rows, BASE_SHIFT_PX)
    pin, pln = chord(rows, point="pin")
    pin_b, _ = chord(rows, BASE_SHIFT_PX, point="pin")
    prox = np.array([r["prox_axis_deg"] if r["t"] < VIEW2_FROM_S else float("nan") for r in rows])
    # mm per block width from the run-1 rest chord (in-plane assumption)
    iv1 = CF.step_intervals(log, 1)
    rest = CF.hold_window(t, iv1[0][2] + offsets[1], HOLD_TAIL_S)
    mm_per_bw = CHAIN_MM / float(np.mean(ln[rest]))
    print(f"scale: {mm_per_bw:.2f} mm per block width (run-1 rest chord = {CHAIN_MM} mm)")
    series = {"chord_pin_deg": (pin, pin_b), "chord_top_deg": (ang, ang_b),
              "chord_pin_len_mm": (pln * mm_per_bw, None), "chord_top_len_mm": (ln * mm_per_bw, None),
              "prox_axis_deg": (prox, None)}
    out = []
    for run in sorted(log):
        stats = {}
        for step, _t0, t1, goal in CF.step_intervals(log, run):
            if step < 0:
                continue
            w = CF.hold_window(t, t1 + offsets[run], HOLD_TAIL_S)
            w2 = CF.hold_window(t, t1 + offsets[run] - OFFSET_SHIFT_S, HOLD_TAIL_S)
            stats[step] = (goal, w, {k: CF.window_stats(x, w, w2, xs) for k, (x, xs) in series.items()})
        for step, (goal, w, vals) in stats.items():
            vt = t[w]
            rec = {"run": run, "step": step, "goal_units": goal,
                   "horn_deg": round((goal - 99) * 300 / 1023, 2),
                   "video_t0_s": round(float(vt.min()), 3), "video_t1_s": round(float(vt.max()), 3),
                   "n_frames": int(w.sum()), "view": 1 if vt.min() < VIEW2_FROM_S else 2}
            for k, v in vals.items():
                v0 = stats[0][2][k]
                rec[k] = round(v["mean"], 2)
                rec[f"unc_{k}"] = round(math.hypot(v["rand"], v["sys"]), 2)
                rec[f"d_{k}"] = round(v["mean"] - v0["mean"], 2)
                d_sys = abs((v["shifted"] - v0["shifted"]) - (v["mean"] - v0["mean"])) if v["shifted"] is not None else 0.0
                floor = FLOOR_MM[rec["view"]] if k.endswith("_mm") else FLOOR_DEG
                rec[f"unc_d_{k}"] = (round(math.sqrt(v["rand"] ** 2 + v0["rand"] ** 2 + d_sys ** 2 + floor ** 2), 2)
                                     if step else 0.0)
                if math.isnan(v["mean"]):
                    rec[f"unc_{k}"] = rec[f"unc_d_{k}"] = float("nan")
            out.append(rec)
    p = pathlib.Path(args.out)
    with p.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"wrote {p} ({len(out)} rows)")
    for r in out:
        print(r["run"], r["step"], "pin", r["d_chord_pin_deg"], "+-", r["unc_d_chord_pin_deg"], "top", r["d_chord_top_deg"],
              "+-", r["unc_d_chord_top_deg"], "prox", r["d_prox_axis_deg"], "+-", r["unc_d_prox_axis_deg"],
              "len pin", r["d_chord_pin_len_mm"], "+-", r["unc_d_chord_pin_len_mm"], "top", r["d_chord_top_len_mm"])
    contact_sheet(video, rows, offsets, log, pathlib.Path(args.sheet))


def contact_sheet(video: pathlib.Path, rows, offsets, log, out: pathlib.Path) -> None:
    """Steps 0, 2, 4, 6, 8, 10 of each run (one frame at the end of each hold, block-registered
    crop, chord drawn in red), three rows; small PNG for the record."""
    cap = cv2.VideoCapture(str(video))
    t = np.array([r["t"] for r in rows])
    tiles = []
    for run in sorted(log):
        iv = {s: (t0, t1) for s, t0, t1, _ in CF.step_intervals(log, run)}
        row_t = []
        for step in (0, 2, 4, 6, 8, 10):
            i = int(np.nonzero(CF.hold_window(t, iv[step][1] + offsets[run], HOLD_TAIL_S))[0][-1])
            cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            _, f = cap.read()
            r = rows[i]
            s = r["bw"] / 105.0
            base = (int(r["bx"] + 0.5 * r["bw"]), int(r["by"]))
            if not math.isnan(r["pinx"]):
                cv2.line(f, base, (int(r["pinx"]), int(r["piny"])), (0, 0, 255), 2)
            x0, y0 = int(r["bx"] - 70 * s), int(r["by"] - 470 * s)
            c = f[y0:int(r["by"] + 25 * s), x0:int(r["bx"] + r["bw"] + 110 * s)]
            c = cv2.resize(c, (150, 300), interpolation=cv2.INTER_AREA)
            cv2.putText(c, f"r{run} s{step}", (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
            row_t.append(c)
        tiles.append(np.hstack(row_t))
    from PIL import Image

    img = Image.fromarray(cv2.cvtColor(np.vstack(tiles), cv2.COLOR_BGR2RGB)).quantize(colors=128)
    img.save(out, optimize=True)                     # 128-colour PNG, about 0.3 MB
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
