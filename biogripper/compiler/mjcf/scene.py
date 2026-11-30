"""Robot scenes (D6, spec section 5): static platform, arm on top, gripper at the flange.

`build_scene` composes one include-free MJCF with MuJoCo's `MjSpec` attach API:
- a static box `platform` (0.4 x 0.4 m, no joints) whose top is at `platform_height_m`;
- the arm on its top: the UR5e (`assets/arms/menagerie/universal_robots_ur5e/ur5e.xml`,
  prefix `ur5e/`) or the Kinova Gen3 (`kinova_gen3/gen3.xml`, prefix `gen3/`), read from the
  vendored files and never edited (mesh paths are made absolute in memory);
- the gripper of `build_mjcf` attached at the UR5e `attachment_site` through the `iso50`
  mount body `mount` (the Gen3 gets an ISO 50 adapter body `iso50_adapter` at its tool flange,
  the `pinch_site` frame of the bracelet); for `rq85_finger` designs the Robotiq 2F-85
  (`robotiq_2f85/2f85.xml`, prefix `rq85/`) sits at the flange, its pad geoms are removed and
  finger i is attached to the right (i = 0) or left (i = 1) pad; its actuator
  `rq85/fingers_actuator` replaces `jaw_act`;
- `scene_xml` (Task 19 fixtures and media) appended to the worldbody;
- a keyframe `home`: the arm's Menagerie home pose and controls, gripper joints at zero.
Gripper names keep the `build_mjcf` names unprefixed (`f0_seg3`, `f0_act`, `mount`).
`arm="none"` hangs the gripper from a fixed mount 0.5 m above the platform top.
"""

from __future__ import annotations

import pathlib

import mujoco
import numpy as np

from biogripper.grammar.bricks import BrickSpec
from biogripper.grammar.schema import Design

from .build_mjcf import TIMESTEP, build_mjcf
from .calibration import CalibParams

REPO = pathlib.Path(__file__).resolve().parents[3]
MENAGERIE = REPO / "assets/arms/menagerie"
ARMS = {
    "ur5e": (MENAGERIE / "universal_robots_ur5e/ur5e.xml", "base", "attachment_site", "ur5e/"),
    "gen3": (MENAGERIE / "kinova_gen3/gen3.xml", "base_link", "pinch_site", "gen3/"),
}
RQ85_XML = MENAGERIE / "robotiq_2f85/2f85.xml"
PLATFORM_SIZE_M = 0.4
DEFAULT_PLATFORM_HEIGHT_M = 0.75
ISO50_ADAPTER = (0.0315, 0.010, 0.060)   # Gen3 to ISO 50 adapter: radius, thickness (m), mass (kg)
# finger root frame (+x ventral, +z distal) in the 2F-85 pad frame (pad faces -y, +z distal)
PAD_QUAT = (np.sqrt(0.5), 0.0, 0.0, -np.sqrt(0.5))
PAD_GEOMS = ("pad_box1", "pad_box2")


def _load(path: pathlib.Path) -> mujoco.MjSpec:
    spec = mujoco.MjSpec.from_file(str(path))
    base = path.parent / (spec.meshdir or "")
    for mesh in spec.meshes:
        if mesh.file and not pathlib.Path(mesh.file).is_absolute():
            mesh.file = str((base / mesh.file).resolve())
    spec.meshdir = ""
    for key in list(spec.keys):
        spec.delete(key)
    return spec


def _home(path: pathlib.Path) -> tuple[np.ndarray, np.ndarray]:
    m = mujoco.MjModel.from_xml_path(str(path))
    k = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_KEY, "home")
    if k < 0:
        return m.qpos0.copy(), np.zeros(m.nu)
    return m.key_qpos[k].copy(), m.key_ctrl[k].copy()


def _strip_pads(rq: mujoco.MjSpec) -> None:
    for side in ("right", "left"):
        pad = rq.body(f"{side}_pad")
        for g in list(pad.geoms):
            if g.name.split("_")[-1] in ("pad1", "pad2") or g.type == mujoco.mjtGeom.mjGEOM_MESH:
                rq.delete(g)
        sil = rq.body(f"{side}_silicone_pad")
        for g in list(sil.geoms):
            rq.delete(g)


def build_scene(d: Design, reg: dict[str, BrickSpec], cal: CalibParams, arm: str = "ur5e",
                platform_height_m: float = DEFAULT_PLATFORM_HEIGHT_M, scene_xml: str = "",
                meshes: dict[str, str] | None = None, part_masses: dict[str, float] | None = None) -> str:
    """`part_masses`: body masses from the compiled parts (`build_mjcf.body_masses`), else the box estimate."""
    if arm not in (*ARMS, "none"):
        raise ValueError(f"arm must be one of {sorted(ARMS)} or 'none', not {arm!r}")
    h = float(platform_height_m)
    on_rq85 = d.mount.type == "rq85_finger" and arm != "none"
    grip_xml = build_mjcf(d, reg, cal, meshes=meshes, passive_jaw=False if on_rq85 else None,
                          part_masses=part_masses)
    grip = mujoco.MjSpec.from_string(grip_xml)

    s = mujoco.MjSpec()
    s.modelname = f"{d.design_id}_{arm}"
    s.compiler.degree = False
    s.option.timestep = TIMESTEP
    s.option.integrator = mujoco.mjtIntegrator.mjINT_IMPLICITFAST
    if on_rq85:  # the Menagerie 2F-85 options
        s.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
        s.option.impratio = 10
    s.worldbody.add_light(name="top", pos=[0, 0, 3], dir=[0, 0, -1])
    s.worldbody.add_geom(name="floor", type=mujoco.mjtGeom.mjGEOM_PLANE, size=[3, 3, 0.1],
                         rgba=[0.8, 0.8, 0.8, 1])
    plat = s.worldbody.add_body(name="platform", pos=[0, 0, h / 2])
    plat.add_geom(name="platform_geom", type=mujoco.mjtGeom.mjGEOM_BOX,
                  size=[PLATFORM_SIZE_M / 2, PLATFORM_SIZE_M / 2, h / 2], rgba=[0.45, 0.45, 0.5, 1])

    home_q: list[float] = []
    home_u: list[float] = []
    if arm == "none":
        mount = grip.body("mount")
        mount.pos = [0, 0, h + 0.5]
        mount.quat = [0, 1, 0, 0]
        s.worldbody.add_frame().attach_body(mount, "", "")
    else:
        path, base, site_name, prefix = ARMS[arm]
        arm_spec = _load(path)
        home_q, home_u = (list(x) for x in _home(path))
        s.worldbody.add_frame(pos=[0, 0, h]).attach_body(arm_spec.body(base), prefix, "")
        site = s.site(prefix + site_name)
        if arm == "gen3":
            parent = site.parent
            r, t, mass = ISO50_ADAPTER
            adapter = parent.add_body(name="iso50_adapter", pos=list(site.pos), quat=list(site.quat))
            adapter.add_geom(name="iso50_adapter_geom", type=mujoco.mjtGeom.mjGEOM_CYLINDER,
                             size=[r, t / 2, 0], pos=[0, 0, t / 2], mass=mass, rgba=[0.3, 0.3, 0.35, 1])
            site = adapter.add_site(name="iso50_site", pos=[0, 0, t])
        if on_rq85:
            rq = _load(RQ85_XML)
            _strip_pads(rq)
            site.attach_body(rq.body("base_mount"), "rq85/", "")
            # fingers are attached one subtree at a time, so the intra-finger excludes are
            # moved to the scene after all of them are in place
            # Each attach also copies the child spec's tendons, actuators and numerics, so
            # every finger comes from its own parse of the gripper keeping only its elements
            # (attaching twice from one spec duplicated finger 0's and failed to compile).
            pairs = [(e.bodyname1, e.bodyname2) for e in grip.excludes]
            for i, side in enumerate(("right", "left")[: len(d.fingers)]):
                one = mujoco.MjSpec.from_string(grip_xml)
                for e in list(one.excludes) + list(one.equalities):
                    one.delete(e)
                for e in list(one.actuators) + list(one.tendons) + list(one.numerics):
                    if not e.name.startswith(f"f{i}_"):
                        one.delete(e)
                # per-finger meshes (the tip_nail_scoop nail `f<k>_tip_nail_m`, the visual
                # meshes `m_f<k>_...`): attach copies every asset, so keep this finger's only;
                # the mount and hub visual meshes (`m_mount`, `m_hub`) belong to bodies the
                # 2F-85 host does not attach and would arrive once per finger
                for e in list(one.meshes):
                    if e.name.startswith(("f", "m_")) and not e.name.startswith((f"f{i}_", f"m_f{i}_")):
                        one.delete(e)
                root = one.body(f"f{i}_root")
                root.pos = [0, 0, 0]
                root.quat = list(PAD_QUAT)
                # build_mjcf writes the root with `euler`; MjSpec's alternative orientation
                # would win over `quat` at compile and turn the finger about its axis
                root.alt.type = mujoco.mjtOrientation.mjORIENTATION_QUAT
                s.body(f"rq85/{side}_pad").add_frame().attach_body(root, "", "")
            present = {b.name for b in s.bodies}
            for b1, b2 in pairs:
                if b1 in present and b2 in present:
                    s.add_exclude(bodyname1=b1, bodyname2=b2)
        else:
            mount = grip.body("mount")
            mount.pos = [0, 0, 0]
            mount.quat = [1, 0, 0, 0]
            site.attach_body(mount, "", "")

    m = s.compile()
    qpos = m.qpos0.copy()
    ctrl = np.zeros(m.nu)
    qpos[: len(home_q)] = home_q
    ctrl[: len(home_u)] = home_u
    s.add_key(name="home", qpos=list(qpos), ctrl=list(ctrl))
    # the gripper's unnamed main default, attached without a prefix, serialises as an empty
    # <default/> that the XML parser rejects; it carries no attributes
    xml = s.to_xml().replace("\n    <default/>", "")
    if scene_xml:
        i = xml.rfind("</worldbody>")
        xml = xml[:i] + scene_xml + "\n  " + xml[i:]
    return xml
