# Arm and host-gripper models for the simulation scenes

Vendored from MuJoCo Menagerie (github.com/google-deepmind/mujoco_menagerie), commit
`d7b481bac63d3d600ab404ee74f7474c5efe8a67` (2026-10-13), fetched 2026-10-14. Files are
unchanged; each folder keeps its upstream `LICENSE` (BSD-style: ROS-Industrial for the UR5e and
the Robotiq 2F-85, Kinova inc. for the Gen3) and `CHANGELOG.md`. Decision record:
`docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`.

| Folder | Model | Use in the project |
|---|---|---|
| `menagerie/universal_robots_ur5e/` | UR5e, 6 DoF, `attachment_site` on the tool flange (ISO 9409-1-50-4-M6) | default arm of every scene; the `iso50` mount attaches at `attachment_site` |
| `menagerie/kinova_gen3/` | Kinova Gen3, 7 DoF | alternative arm named in the project brief, same scene builder, used only if the lab mounts a Gen3 on the platform |
| `menagerie/robotiq_2f85/` | Robotiq 2F-85 | host gripper for the `rq85_finger` designs and the stock-finger baseline |

The platform (a beam-shaped base that moves vertically on the real setup) is not a Menagerie
model; the scene builder adds it as a static box whose top height is a scene parameter
(spec section 5). Do not edit these files; scene-specific changes go into the scene builder.
