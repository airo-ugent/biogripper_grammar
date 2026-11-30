"""MuJoCo state to a renderer-neutral list of shapes (no Mitsuba import here).

`extract(m, d, ...)` walks the visible geoms (groups 0 to 2, MuJoCo's default visibility, alpha
> 0) and the flexes of a model in its current state and returns one `Item` per shape with its
world transform, its kind (`mesh`, `box`, `sphere`, `ellipsoid`, `cylinder`, `capsule`, `plane`,
`trimesh` for a flex surface) and a material key:
- a brick print material (`tpu95a`, `pla`, `petg`) for the gripper bodies, from the compile
  output (`materials_from_compile`) or the design (`gripper_materials`);
- `arm` for the UR5e, Gen3 and 2F-85 bodies, `platform`, `floor`, `table` by name;
- `rgba` otherwise (the model's colour, matte).
A gripper body that carries a visual mesh from the compile folder (`<body>_vis`) is drawn by its
mesh only; its collision primitive is skipped. Mesh geometry is written once per mesh as a
binary PLY with angle-split smooth normals (`MeshCache`); a flex surface travels as vertex and
face arrays.
"""

from __future__ import annotations

import json
import pathlib
import re
from dataclasses import dataclass, field

import mujoco
import numpy as np

ARM_PREFIXES = ("ur5e/", "gen3/", "rq85/")
NAMED = {"floor": "floor", "platform_geom": "platform", "table": "table"}
PLANE_HALF_M = 3.0          # an infinite MuJoCo plane is drawn as a 6 x 6 m rectangle
SMOOTH_ANGLE_RAD = 0.5      # crease angle for the shading normals of meshes


@dataclass
class Item:
    kind: str
    material: str
    rgb: tuple[float, float, float]
    M: np.ndarray                         # 4 x 4 world transform
    size: tuple[float, ...] = ()
    mesh: str | None = None               # PLY path (kind mesh)
    verts: np.ndarray | None = None       # kind trimesh, world frame
    faces: np.ndarray | None = None
    name: str = ""
    subject: bool = False                 # used to frame the camera
    pts: np.ndarray = field(default_factory=lambda: np.zeros((0, 3)))   # world bounding points


def write_ply(path: str | pathlib.Path, V: np.ndarray, F: np.ndarray, N: np.ndarray | None = None) -> None:
    """Binary little-endian PLY with float32 positions (and normals) and int32 triangles."""
    V = np.asarray(V, "<f4")
    F = np.asarray(F, "<i4")
    props = ["x", "y", "z"] + (["nx", "ny", "nz"] if N is not None else [])
    head = ["ply", "format binary_little_endian 1.0", f"element vertex {len(V)}"]
    head += [f"property float {p}" for p in props]
    head += [f"element face {len(F)}", "property list uchar int vertex_indices", "end_header"]
    vd = np.hstack([V, np.asarray(N, "<f4")]) if N is not None else V
    fd = np.zeros(len(F), dtype=[("n", "u1"), ("i", "<i4", (3,))])
    fd["n"] = 3
    fd["i"] = F
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(("\n".join(head) + "\n").encode())
        fh.write(np.ascontiguousarray(vd, "<f4").tobytes())
        fh.write(fd.tobytes())


def smooth_mesh(V: np.ndarray, F: np.ndarray, angle: float = SMOOTH_ANGLE_RAD) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Split the mesh along edges sharper than `angle` and return (V, F, vertex normals)."""
    import trimesh

    tm = trimesh.Trimesh(np.asarray(V, float), np.asarray(F, int), process=True)
    try:
        sm = trimesh.graph.smooth_shade(tm, angle=angle)
    except (ValueError, IndexError):  # pragma: no cover - degenerate meshes: flat normals
        sm = tm
    return np.asarray(sm.vertices), np.asarray(sm.faces), np.asarray(sm.vertex_normals)


def loop_subdivide(V: np.ndarray, F: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """One step of Loop subdivision of a triangle mesh with boundary (smooth limit surface; the
    boundary follows the cubic B-spline rule). For drawing a 2D flex (cloth) only."""
    V = np.asarray(V, float)
    F = np.asarray(F, int)
    nv = len(V)
    he = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]])          # half edges
    opp = np.concatenate([F[:, 2], F[:, 0], F[:, 1]])                       # vertex opposite each
    key = np.sort(he, axis=1)
    E, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    boundary = cnt == 1
    opp_sum = np.zeros((len(E), 3))
    np.add.at(opp_sum, inv, V[opp])
    ep = np.where(boundary[:, None], 0.5 * (V[E[:, 0]] + V[E[:, 1]]),
                  0.375 * (V[E[:, 0]] + V[E[:, 1]]) + 0.125 * opp_sum)
    # vertex rule
    nb_sum = np.zeros((nv, 3))
    val = np.zeros(nv)
    np.add.at(nb_sum, E[:, 0], V[E[:, 1]])
    np.add.at(nb_sum, E[:, 1], V[E[:, 0]])
    np.add.at(val, E.ravel(), 1)
    beta = np.where(val > 3, 3.0 / (8.0 * np.maximum(val, 1)), 3.0 / 16.0)
    Vn = (1 - val * beta)[:, None] * V + beta[:, None] * nb_sum
    bE = E[boundary]
    is_b = np.zeros(nv, bool)
    is_b[bE.ravel()] = True
    b_sum = np.zeros((nv, 3))
    np.add.at(b_sum, bE[:, 0], V[bE[:, 1]])
    np.add.at(b_sum, bE[:, 1], V[bE[:, 0]])
    Vn[is_b] = 0.75 * V[is_b] + 0.125 * b_sum[is_b]
    nfv = np.bincount(F.ravel(), minlength=nv)
    corner = is_b & (nfv <= 2)                  # sheet corners stay put (no rounding)
    Vn[corner] = V[corner]
    nf = len(F)
    e01, e12, e20 = (nv + inv[:nf], nv + inv[nf:2 * nf], nv + inv[2 * nf:])
    a, b, c = F[:, 0], F[:, 1], F[:, 2]
    F2 = np.concatenate([np.c_[a, e01, e20], np.c_[e01, b, e12], np.c_[e20, e12, c], np.c_[e01, e12, e20]])
    return np.vstack([Vn, ep]), F2


def thicken_sheet(V: np.ndarray, F: np.ndarray, half: float) -> tuple[np.ndarray, np.ndarray]:
    """A closed shell around a 2D flex surface: the surface offset by +-`half` along the
    area-weighted vertex normals, joined along the boundary (the flex's vertex radius as the
    drawn half thickness)."""
    V = np.asarray(V, float)
    F = np.asarray(F, int)
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    N = np.zeros_like(V)
    for k in range(3):
        np.add.at(N, F[:, k], fn)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
    nv = len(V)
    top, bot = V + half * N, V - half * N
    he = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]])
    key = np.sort(he, axis=1)
    _, idx, cnt = np.unique(key, axis=0, return_index=True, return_counts=True)
    rim = he[idx[cnt == 1]]                     # boundary half edges, in face order
    i, j = rim[:, 0], rim[:, 1]
    side = np.concatenate([np.c_[j, i, i + nv], np.c_[j, i + nv, j + nv]])
    return np.vstack([top, bot]), np.concatenate([F, F[:, ::-1] + nv, side])


SHEET_SUBDIV = 2   # Loop steps when drawing a 2D flex


class MeshCache:
    """PLY files of the model's meshes, one per mesh id, in `folder`."""

    def __init__(self, folder: str | pathlib.Path):
        self.folder = pathlib.Path(folder)
        self.paths: dict[tuple[int, str], str] = {}

    def path(self, m: mujoco.MjModel, mesh_id: int) -> str:
        name = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_MESH, mesh_id) or f"mesh{mesh_id}"
        key = (mesh_id, name)
        if key not in self.paths:
            va, vn = m.mesh_vertadr[mesh_id], m.mesh_vertnum[mesh_id]
            fa, fn = m.mesh_faceadr[mesh_id], m.mesh_facenum[mesh_id]
            V = m.mesh_vert[va:va + vn]
            F = m.mesh_face[fa:fa + fn]
            V2, F2, N = smooth_mesh(V, F)
            safe = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
            p = self.folder / f"{mesh_id:04d}_{safe}.ply"
            write_ply(p, V2, F2, N)
            self.paths[key] = str(p)
        return self.paths[key]


def pose(pos: np.ndarray, mat9: np.ndarray) -> np.ndarray:
    M = np.eye(4)
    M[:3, :3] = np.asarray(mat9).reshape(3, 3)
    M[:3, 3] = pos
    return M


def _corners(center: np.ndarray, half: np.ndarray, M: np.ndarray) -> np.ndarray:
    s = np.array(np.meshgrid([-1, 1], [-1, 1], [-1, 1])).reshape(3, -1).T
    local = center + s * half
    return local @ M[:3, :3].T + M[:3, 3]


def gripper_materials(design, reg) -> dict[str, str]:
    """Body name -> print material from the design (brick defaults applied)."""
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.effective import segment_params

    def mat(b, default):
        if b is None:
            return default
        spec = reg.get(b.type)
        p = with_defaults(b, spec) if spec is not None else dict(b.params)
        return str(p.get("material", default))

    out = {"mount": "pla", "hub": mat(design.hub, "pla")}
    if design.wrist is not None:
        out["w_seg0"] = mat(design.wrist, "tpu95a")
    for i, f in enumerate(design.fingers):
        out[f"f{i}_root"] = mat(f.root, "petg")
        for j, p in enumerate(segment_params(f, reg)):
            out[f"f{i}_seg{j}"] = str(p.get("material", "tpu95a"))
        out[f"f{i}_tip"] = mat(f.tip, "tpu95a")
        out[f"f{i}_tip_nail"] = mat(f.tip, "petg")
    return out


def body_name_of_part(part: str) -> str:
    """Compile part name to MJCF body name (`f0_seg03` -> `f0_seg3`, `wrist` -> `w_seg0`)."""
    m = re.fullmatch(r"f(\d+)_seg(\d+)", part)
    if m:
        return f"f{int(m.group(1))}_seg{int(m.group(2))}"
    return "w_seg0" if part == "wrist" else part


def materials_from_compile(compile_json: str | pathlib.Path) -> dict[str, str]:
    data = json.loads(pathlib.Path(compile_json).read_text())
    return {body_name_of_part(p["name"]): str(p["material"]) for p in data["parts"]}


def _rgba(m: mujoco.MjModel, g: int) -> np.ndarray:
    mid = m.geom_matid[g]
    return np.asarray(m.mat_rgba[mid] if mid >= 0 else m.geom_rgba[g], float)


def subtree_mask(m: mujoco.MjModel, root_names: tuple[str, ...]) -> np.ndarray:
    inside = np.zeros(m.nbody, bool)
    for n in root_names:
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, n)
        if b >= 0:
            inside[b] = True
    for b in range(1, m.nbody):
        if inside[m.body_parentid[b]]:
            inside[b] = True
    return inside


def extract(m: mujoco.MjModel, d: mujoco.MjData, cache: MeshCache, materials: dict[str, str] | None = None,
            *, subject_bodies: tuple[str, ...] = ("mount",), subject_flex: bool = True,
            hide: tuple[str, ...] = (), max_group: int = 2,
            hide_bodies: tuple[str, ...] = ()) -> list[Item]:
    """Visible shapes of the model in the state `d` (call `mj_forward` or step first).
    `hide` skips geoms by name, `hide_bodies` geoms whose body name starts with a prefix."""
    materials = materials or {}
    subj = subtree_mask(m, subject_bodies)
    has_vis = np.zeros(m.nbody, bool)
    names = [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, g) or "" for g in range(m.ngeom)]
    for g, n in enumerate(names):
        if n.endswith("_vis") and m.geom_type[g] == mujoco.mjtGeom.mjGEOM_MESH:
            has_vis[m.geom_bodyid[g]] = True
    out: list[Item] = []
    for g in range(m.ngeom):
        name = names[g]
        if m.geom_group[g] > max_group or name in hide:
            continue
        rgba = _rgba(m, g)
        if rgba[3] <= 0.01:
            continue
        b = m.geom_bodyid[g]
        if has_vis[b] and not name.endswith("_vis"):
            continue
        bname = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, b) or ""
        if hide_bodies and bname.startswith(hide_bodies):
            continue
        if name in NAMED:
            key = NAMED[name]
        elif bname.startswith(ARM_PREFIXES):
            key = "arm"
        elif bname in materials:
            key = materials[bname]
        else:
            key = "rgba"
        M = pose(d.geom_xpos[g], d.geom_xmat[g])
        t = m.geom_type[g]
        size = tuple(float(x) for x in m.geom_size[g])
        it = Item(kind="", material=key, rgb=tuple(float(x) for x in rgba[:3]), M=M, size=size, name=name,
                  subject=bool(subj[b]))
        if t == mujoco.mjtGeom.mjGEOM_MESH:
            it.kind, it.mesh = "mesh", cache.path(m, int(m.geom_dataid[g]))
        elif t == mujoco.mjtGeom.mjGEOM_BOX:
            it.kind = "box"
        elif t == mujoco.mjtGeom.mjGEOM_SPHERE:
            it.kind = "sphere"
        elif t == mujoco.mjtGeom.mjGEOM_ELLIPSOID:
            it.kind = "ellipsoid"
        elif t == mujoco.mjtGeom.mjGEOM_CYLINDER:
            it.kind = "cylinder"
        elif t == mujoco.mjtGeom.mjGEOM_CAPSULE:
            it.kind = "capsule"
        elif t == mujoco.mjtGeom.mjGEOM_PLANE:
            it.kind = "plane"
            it.size = (size[0] or PLANE_HALF_M, size[1] or PLANE_HALF_M)
        else:
            continue
        if it.kind != "plane":
            aabb = m.geom_aabb[g]
            it.pts = _corners(aabb[:3], aabb[3:], M)
        out.append(it)
    for f in range(m.nflex):
        if m.flex_group[f] > max_group:
            continue
        va, vn = m.flex_vertadr[f], m.flex_vertnum[f]
        V = d.flexvert_xpos[va:va + vn].copy()
        dim = int(m.flex_dim[f])
        if dim == 3:
            sa, sn = m.flex_shelldataadr[f], m.flex_shellnum[f]
            F = m.flex_shell[sa:sa + 3 * sn].reshape(-1, 3).copy()
        elif dim == 2:
            ea, en = m.flex_elemdataadr[f], m.flex_elemnum[f]
            F = m.flex_elem[ea:ea + 3 * en].reshape(-1, 3).copy()
            pts = V.copy()
            # a 2D flex (cloth sheet): its triangles smoothed by Loop subdivision and drawn
            # with the vertex radius as half thickness, so drape and folds read as cloth
            for _ in range(SHEET_SUBDIV):
                V, F = loop_subdivide(V, F)
            V, F = thicken_sheet(V, F, float(m.flex_radius[f]))
            name = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_FLEX, f) or f"flex{f}"
            out.append(Item(kind="trimesh", material="rgba", rgb=tuple(float(x) for x in m.flex_rgba[f][:3]),
                            M=np.eye(4), verts=V, faces=F, name=name, subject=subject_flex, pts=pts))
            continue
        else:
            continue
        name = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_FLEX, f) or f"flex{f}"
        out.append(Item(kind="trimesh", material="rgba", rgb=tuple(float(x) for x in m.flex_rgba[f][:3]),
                        M=np.eye(4), verts=V, faces=F, name=name, subject=subject_flex, pts=V))
    return out


def subject_points(frames: list[list[Item]]) -> np.ndarray:
    pts = [it.pts for fr in frames for it in fr if it.subject and len(it.pts)]
    return np.vstack(pts) if pts else np.zeros((1, 3))
