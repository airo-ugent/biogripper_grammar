"""Body-wall contact of the corner scraper lip at the corner run's 10 deg tilt
(docs/decisions/2026-11-16-scraper-lip-tilt-wall-contact.md).

Reads the bench (biogripper/sim/bench.py corner_model, _corner) and the template
(TipCornerScraperCAD); changes neither. Writes under
experiments/calibration/tip-corner-scraper-tilt-contact/:

  probe   the 14 archive elites (calibration elites e1 to e3 among them) and the csl_tpu_default
          coupon, at tilts -10, -5, 0, 5, 10 deg, in five variants:
            lip        form tooth, neck hinge as the bench builds it (the archive's model)
            locked0    the same lip, neck locked at 0 deg (rigid, unbent)
            lockstop   the same lip, neck locked at its stop theta_stop_deg
            wedge      no form (the 2026-10-26 wedge), same other parameters
            bare       the lip with cloth_layers 0 (no cloth strips)
          -> probe.csv: the bench's own _corner numbers plus, from a second identical run, the
             gap of the body mesh and of the shoulder band separately, the normal force on the lip
             and its cloth strips (edge force) and on body and band, and corner_gap of the CAD at
             the measured neck angle.
  sweep   N uniform random lips in the YAML box (seed 6101), the full bench() each, and the
          wedge at the same parameters -> sweep.csv
  fig     docs/decisions/fig/2026-11-16-scraper-lip-tilt-wall-contact.png

uv run --env-file ~/.config/biogripper/env python scripts/tip_corner_scraper_tilt_contact.py probe|sweep|fig
"""

from __future__ import annotations

import copy
import math
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np

OUT = pathlib.Path("experiments/calibration/tip-corner-scraper-tilt-contact")
FIG = pathlib.Path("docs/decisions/fig/2026-11-16-scraper-lip-tilt-wall-contact.png")
FAM = "tip_corner_scraper"
TILTS = (-10.0, -5.0, 0.0, 5.0, 10.0)
VARIANTS = ("lip", "locked0", "lockstop", "wedge", "bare")
DEFAULT = {"form": "tooth", "length_mm": 18.0, "lip_width_mm": 16.0, "lip_mm": 1.2, "wedge_deg": 40,
           "lip_radius_mm": 0.6, "material": "tpu95a", "neck_mm": 1.2}


def _ctx():
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.sim import bench as B

    return B, load_registry(), CalibParams.load(), B.load_bench_config()


def designs() -> list[tuple[str, dict]]:
    import yaml

    d = yaml.safe_load(pathlib.Path(f"experiments/bricks/{FAM}/elites.yaml").read_text())
    cal_cells = [tuple(e["cell"]) for e in d["calibration_elites"]]
    out = []
    for e in d["elites"]:
        c = tuple(e["cell"])
        tag = f"e{cal_cells.index(c) + 1}" if c in cal_cells else ""
        out.append((f"[{c[0]},{c[1]}]{(' ' + tag) if tag else ''}", dict(e["params"])))
    out.append(("csl_tpu_default", dict(DEFAULT)))
    return out


def run_one(args) -> dict:
    """One corner run: the bench's _corner on the model, then the same steps again recording the
    body and band gaps separately and the edge and body forces."""
    name, params, variant, tilt = args
    import mujoco

    B, reg, cal, cfg = _ctx()
    from biogripper.compiler.cad.tips import TipCornerScraperCAD

    p = dict(params)
    if variant == "wedge":
        p.pop("form", None)
    if variant == "bare":
        cfg = copy.deepcopy(cfg)
        cfg["groups"]["tips"]["corner"]["cloth_layers"] = 0
    gc = cfg["groups"]["tips"]
    m, info = B.corner_model(FAM, p, reg, cal, cfg, tilt)
    jn = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_tip_neck")
    stop = None
    if jn >= 0:
        stop = float(m.jnt_range[jn][1])
        if variant == "locked0":
            m.jnt_range[jn] = (-1e-5, 1e-5)
        elif variant == "lockstop":
            m.jnt_range[jn] = (stop - 1e-5, stop)
    off = B._corner(m, info, gc)
    if isinstance(off, str):
        return {"design": name, "variant": variant, "tilt": tilt, "error": off}
    # second pass, the controls of _corner, extra records
    cc = gc["corner"]
    d = mujoco.MjData(m)
    gid = lambda n: mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, n)
    a_drag = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "drag")
    a_press = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "press")
    press = float(cc.get("press_n", gc["press_n"]))
    drag = float(cc.get("drag_mm", gc["drag_mm"])) / 1000
    n_press, n_drag = int(gc["press_steps"]), int(gc["drag_steps"])
    start = int(n_press + float(gc["average_from"]) * n_drag)
    walls = [gid("wall_a"), gid("wall_b")]
    lip, body, band = gid("f0_tip_lip_geom"), gid("f0_tip_geom"), gid("f0_tip_neck_geom")
    strips = {gid(f"cs{i}_g") for i in range(len(info["strips"]))}
    g_body, g_band, g_side, f_edge, f_body, f_band, neck = [], [], [], [], [], [], []
    for k in range(n_press + n_drag):
        d.ctrl[a_press] = -press * min(1.0, (k + 1) / (0.5 * n_press))
        d.ctrl[a_drag] = 0.0 if k < n_press else drag * min(1.0, (k - n_press + 1) / n_drag)
        mujoco.mj_step(m, d)
        if k < start:
            continue
        gb, gn = [], []
        for w in walls:
            dl = mujoco.mj_geomDistance(m, d, lip, w, 0.05, None)
            gb.append(mujoco.mj_geomDistance(m, d, body, w, 0.05, None) - dl)
            gn.append(mujoco.mj_geomDistance(m, d, band, w, 0.05, None) - dl if band >= 0 else math.inf)
        g_body.append(min(gb))
        g_band.append(min(gn))
        g_side.append(int(np.argmin([min(gb[0], gn[0]), min(gb[1], gn[1])])))
        fe = fb = fn = 0.0
        for i in range(d.ncon):
            con = d.contact[i]
            if walls[0] not in (con.geom1, con.geom2) and walls[1] not in (con.geom1, con.geom2):
                continue
            other = con.geom2 if con.geom1 in walls else con.geom1
            f = abs(B._contact_normal(m, d, i))
            if other == lip or other in strips:
                fe += f
            elif other == body:
                fb += f
            elif other == band:
                fn += f
        f_edge.append(fe)
        f_body.append(fb)
        f_band.append(fn)
        if jn >= 0:
            neck.append(math.degrees(float(d.qpos[m.jnt_qposadr[jn]])))
    cad = TipCornerScraperCAD()
    pp = B.bench_parts(FAM, p, reg, cfg)[0]
    bend = float(np.mean(neck)) if neck else 0.0
    ng = cad.neck_geometry(pp)
    return {"design": name, "variant": variant, "tilt": tilt, "error": "",
            "material": p["material"], "wedge_deg": p["wedge_deg"], "length_mm": p["length_mm"],
            "lip_mm": p["lip_mm"], "neck_mm": p.get("neck_mm"),
            "theta_stop_deg": ng["theta_stop_deg"] if ng else None,
            "neck_deg": bend if neck else None,
            "corner": off["corner"], "cover_raw": off["cover_raw"], "touch_fraction": off["touch_fraction"],
            "body_gap_min_mm": off["body_gap_mm"],
            "gap_body_mean_mm": 1000 * float(np.mean(g_body)), "gap_band_mean_mm": 1000 * float(np.mean(g_band)),
            "gap_body_min_mm": 1000 * float(np.min(g_body)), "gap_band_min_mm": 1000 * float(np.min(g_band)),
            "closer": "band" if np.mean(g_band) < np.mean(g_body) else "body",
            "wall": "a" if np.mean(g_side) < 0.5 else "b",
            "cad_gap_mm": cad.corner_gap(pp, tilt, bend if (neck and variant != "wedge") else 0.0),
            "edge_force_n": float(np.mean(f_edge)), "body_force_n": float(np.mean(f_body)),
            "band_force_n": float(np.mean(f_band)), "wall_normal_n": off["wall_normal_n"],
            "lip_wall_mm": off["lip_wall_mm"], "reach_mm": off["reach_mm"]}


def probe(procs: int = 16) -> None:
    import pandas as pd

    jobs = [(n, p, v, t) for n, p in designs() for v in VARIANTS for t in TILTS]
    with ProcessPoolExecutor(procs) as ex:
        rows = list(ex.map(run_one, jobs, chunksize=2))
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT / "probe.csv", index=False, float_format="%.4f")
    print(f"{len(rows)} runs -> {OUT / 'probe.csv'}")


def _sample(rng, params: dict) -> dict:
    """Uniform in the YAML box; `form` fixed at tooth, `wedge_deg` an integer as the genome."""
    p = {"form": "tooth"}
    for k, v in params.items():
        if k == "form":
            continue
        if v.enum:
            p[k] = str(rng.choice(v.enum))
        elif k == "wedge_deg":
            p[k] = int(rng.integers(int(v.min), int(v.max) + 1))
        else:
            p[k] = round(float(rng.uniform(v.min, v.max)), 3)
    return p


def sweep_one(args) -> dict:
    i, p = args
    B, reg, cal, cfg = _ctx()
    row = {"i": i, **{k: v for k, v in p.items() if k != "form"}}
    for tag, q in (("lip", p), ("wedge", {k: v for k, v in p.items() if k not in ("form", "neck_mm")})):
        r = B.bench(FAM, q, cal, reg=reg, cfg=cfg)
        row[f"{tag}_valid"] = int(r.valid)
        row[f"{tag}_reason"] = "" if r.valid else str(r.metrics.get("reason", ""))[:160]
        row[f"{tag}_fitness"] = r.fitness if r.valid else None
        mt = r.metrics if r.valid else {}
        for t in (0, 5, 10):
            row[f"{tag}_gap_{t}"] = mt.get(f"corner_body_gap_mm_{t}deg")
            row[f"{tag}_touch_{t}"] = mt.get(f"corner_touch_fraction_{t}deg")
            row[f"{tag}_corner_{t}"] = mt.get(f"corner_corner_{t}deg")
            row[f"{tag}_neck_{t}"] = mt.get(f"corner_neck_deg_{t}deg")
        row[f"{tag}_corner"] = mt.get("corner_row_fraction")
        row[f"{tag}_cells"] = mt.get("cells_term")
        row[f"{tag}_cost"] = mt.get("cost_norm")
    return row


def sweep(n: int = 600, procs: int = 16) -> None:
    import pandas as pd

    from biogripper.grammar.bricks import load_registry

    spec = load_registry()[FAM]
    rng = np.random.default_rng(6101)
    jobs = []
    while len(jobs) < n:
        jobs.append((len(jobs), _sample(rng, spec.params)))
    with ProcessPoolExecutor(procs) as ex:
        rows = list(ex.map(sweep_one, jobs, chunksize=2))
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT / "sweep.csv", index=False, float_format="%.4f")
    print(f"{len(rows)} designs -> {OUT / 'sweep.csv'}")


def fig() -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd

    pr = pd.read_csv(OUT / "probe.csv")
    sw = pd.read_csv(OUT / "sweep.csv")
    fig_, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    sel = {"[0,0] e1": "e1 PETG 60 deg", "[6,0] e2": "e2 PETG 48 deg", "[3,1] e3": "e3 TPU 51 deg",
           "csl_tpu_default": "csl_tpu_default TPU 40 deg"}
    for j, (name, lab) in enumerate(sel.items()):
        for v, ls, mk in (("lip", "-", "o"), ("locked0", "--", "s")):
            q = pr[(pr.design == name) & (pr.variant == v)].sort_values("tilt")
            ax[0].plot(q.tilt, q.body_gap_min_mm, color=f"C{j}", ls=ls, marker=mk, ms=4,
                       label=f"{lab}, {'hinge' if v == 'lip' else 'locked at 0'}")
    ax[0].axhline(1.0, color="r", lw=0.8)
    ax[0].axvspan(-11, -0.5, color="0.93", zorder=0)
    ax[0].text(-10.5, 2.02, "not on the bench ladder", fontsize=8, color="0.4")
    ax[0].set_xlabel("tilt about the corner line (deg; + is the stop side, the ladder's side)")
    ax[0].set_ylabel("least body gap over the scored drag (mm)")
    ax[0].set_title("corner run; the wedge at the same parameters lies within 0.01 mm of 'locked at 0'", fontsize=9)
    ax[0].set_ylim(0.3, 2.1)
    ax[0].legend(fontsize=6.5, loc="lower center", ncol=2)
    ok = sw[sw.lip_valid == 1]
    for mat, mk in (("tpu95a", "o"), ("petg", "^")):
        q = ok[ok.material == mat]
        sc = ax[1].scatter(q.wedge_deg, q.lip_gap_10, c=q.lip_fitness, marker=mk, s=14, cmap="viridis",
                           vmin=0.2, vmax=0.75, label=mat)
    ax[1].axhline(1.0, color="r", lw=0.8)
    ax[1].set_xlabel("wedge_deg")
    ax[1].set_ylabel("lip: least body gap at +10 deg (mm)")
    ax[1].set_title(f"sweep, {len(ok)} valid lips (seed 6101); colour: fitness", fontsize=9)
    ax[1].legend(fontsize=8)
    fig_.colorbar(sc, ax=ax[1])
    fig_.tight_layout()
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig_.savefig(FIG, dpi=130)
    print(FIG)


def wedge_archive_as_lips(path: str, procs: int = 16) -> None:
    """The elites of the wedge archive (bench v7; `git show 5676b5c:experiments/bricks/
    tip_corner_scraper/elites.yaml` > path) re-scored as wedges and as lips with neck_mm 0.8, 1.2,
    1.6 and 2.0 -> wedge_elites_as_lips.csv."""
    import pandas as pd
    import yaml

    d = yaml.safe_load(pathlib.Path(path).read_text())
    jobs = []
    for e in d["elites"]:
        for nk in (0.8, 1.2, 1.6, 2.0):
            jobs.append((f"[{e['cell'][0]},{e['cell'][1]}]", {**e["params"], "form": "tooth", "neck_mm": nk}))
    with ProcessPoolExecutor(procs) as ex:
        rows = list(ex.map(sweep_one, [(i, q) for i, (_, q) in enumerate(jobs)], chunksize=1))
    for (cell, _), r in zip(jobs, rows):
        r["wedge_cell"] = cell
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT / "wedge_elites_as_lips.csv", index=False, float_format="%.4f")
    print(f"{len(rows)} -> {OUT / 'wedge_elites_as_lips.csv'}")


def geometry_options() -> None:
    """What-if on the template's own gap model (corner_gap matches the corner run within 0.03 mm),
    with tips.py constants patched in this process only (the template file is not edited): for each
    TPU lip of the probe, the body gap at +10 deg on its stop (the press keeps TPU lips there) with
    (1) CORNER_CLEAR_MM raised, (2) the shoulder drawn for CORNER_TILT_DEG + theta_stop, (3) the crown
    pre-bent dorsally by theta_stop (pressed pose = the unbent outline: the wedge's gap). The neck is
    re-placed for each geometry. -> geometry_options.csv"""
    import pandas as pd

    from biogripper.compiler.cad import tips

    B, reg, _cal, cfg = _ctx()
    cad = tips.TipCornerScraperCAD()
    base = {"clear": tips.CORNER_CLEAR_MM, "tilt": tips.CORNER_TILT_DEG}
    rows = []
    for name, p0 in designs():
        if p0.get("material") != "tpu95a":
            continue
        p = B.bench_parts(FAM, p0, reg, cfg)[0]

        def at(clear, tilt_design, p=p):
            tips.CORNER_CLEAR_MM, tips.CORNER_TILT_DEG = clear, tilt_design
            try:
                ng = cad.neck_geometry(p)
                if not ng or not ng["fits"]:
                    return None, None, None, None
                g = cad.geometry(p)
                return (cad.corner_gap(p, 10.0, ng["theta_stop_deg"]), ng["theta_stop_deg"], g["s_b"],
                        len(cad.check(p)) == 0)
            finally:
                tips.CORNER_CLEAR_MM, tips.CORNER_TILT_DEG = base["clear"], base["tilt"]

        g0, th0, sb0, _ = at(base["clear"], base["tilt"])
        row = {"design": name, "wedge_deg": p["wedge_deg"], "theta_stop_deg": th0, "gap10_stop": g0, "s_b": sb0,
               "wedge_gap10": cad.corner_gap({k: v for k, v in p.items() if k != "form"}, 10.0)}
        for c in np.arange(2.0, 3.51, 0.05):
            gg, th, sb, ok = at(float(c), base["tilt"])
            if gg is not None and gg >= 1.0:
                row.update({"clear_needed_mm": round(float(c), 2), "clear_stop_deg": th, "clear_s_b": sb,
                            "clear_check_ok": ok})
                break
        for t in np.arange(10.0, 25.01, 0.5):
            gg, th, sb, ok = at(base["clear"], float(t))
            if gg is not None and gg >= 1.0:
                row.update({"tilt_needed_deg": float(t), "tilt_stop_deg": th, "tilt_gap": gg, "tilt_check_ok": ok})
                break
        rows.append(row)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT / "geometry_options.csv", index=False, float_format="%.3f")
    print(pd.DataFrame(rows).round(2).to_string())


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "probe"
    if cmd == "geometry":
        geometry_options()
        raise SystemExit(0)
    if cmd == "probe":
        probe()
    elif cmd == "sweep":
        sweep(int(sys.argv[2]) if len(sys.argv) > 2 else 600)
    elif cmd == "fig":
        fig()
    elif cmd == "wedge-archive":
        wedge_archive_as_lips(sys.argv[2])
    else:
        raise SystemExit(__doc__)
