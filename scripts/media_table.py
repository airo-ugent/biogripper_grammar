"""The media and instrument models as built (sim-engineer, 2026-10-20): size, mass, contact model and
grid of every instrument and medium under the placeholder and the twin, read off the compiled
MuJoCo scene (`tasks.scene_xml`), against the spec (section 6.1) and the fixtures file.

    uv run python scripts/media_table.py      # writes experiments/sim/2026-10-20-media-models/media-table.json
"""

from __future__ import annotations

import json
import pathlib

import mujoco
import numpy as np

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.sim import tasks as T

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments/sim/2026-10-20-media-models"
PAIRS = ["I1", "I2", "I3", "I4", "M1", "M2", "M3", "M4"]


def built(task, cal) -> dict:
    xml = f"<mujoco><worldbody>{T.scene_xml(task, task.poses[0], cal)}</worldbody></mujoco>"
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    out: dict = {"pair": task.id, "geometry": T.media_geometry(task)}
    if m.nflex:
        f = 0
        va, vn = m.flex_vertadr[f], m.flex_vertnum[f]
        V = d.flexvert_xpos[va:va + vn]
        r = float(m.flex_radius[f])
        ext = V.max(0) - V.min(0) + 2 * r
        na, nn = m.flex_nodeadr[f], m.flex_nodenum[f]
        bodies = np.unique(np.r_[m.flex_vertbodyid[va:va + vn], m.flex_nodebodyid[na:na + nn]])
        out.update({"model": f"flex dim {int(m.flex_dim[f])}", "vertices": int(vn), "nodes": int(nn),
                    "extent_mm": [round(float(x) * 1e3, 2) for x in ext], "vertex_radius_mm": round(r * 1e3, 3),
                    "mass_kg": round(float(m.body_mass[bodies[bodies > 0]].sum()), 4),
                    "priority": int(m.flex_priority[f]), "solref": [float(x) for x in m.flex_solref[f]],
                    "solimp": [float(x) for x in m.flex_solimp[f]], "friction": float(m.flex_friction[f][0])})
    else:
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "target")
        geoms = [g for g in range(m.ngeom) if m.geom_bodyid[g] == b]
        corners = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], float)
        pts = np.vstack([d.geom_xpos[g] + (m.geom_aabb[g][:3] + corners * m.geom_aabb[g][3:])
                         @ d.geom_xmat[g].reshape(3, 3).T for g in geoms])
        lo, hi = pts.min(0), pts.max(0)
        g0 = geoms[0]
        out.update({"model": "rigid " + ",".join(mujoco.mjtGeom(int(m.geom_type[g])).name[7:].lower() for g in geoms),
                    "extent_mm": [round(float(x) * 1e3, 2) for x in hi - lo],
                    "mass_kg": round(float(m.body_subtreemass[b]), 4), "priority": int(m.geom_priority[g0]),
                    "solref": [float(x) for x in m.geom_solref[g0]], "solimp": [float(x) for x in m.geom_solimp[g0]],
                    "friction": float(m.geom_friction[g0][0])})
    return out


def main() -> None:
    cal = CalibParams.load()
    rows = []
    for pid in PAIRS:
        for g in ("placeholder", "twin"):
            t = T.with_media_geometry(T.get_task(pid), g)
            rows.append(built(t, cal))
            print(rows[-1])
    src = {k: cal.source_of("media", k) for k in T.MEDIA_DEFAULTS}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "media-table.json").write_text(json.dumps({"rows": rows, "params_sources": src}, indent=1) + "\n")


if __name__ == "__main__":
    main()
