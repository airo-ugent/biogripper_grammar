# Cycle-1 design brief (agent arm)

Design gripper fingers, complete grippers or grippers with a compliant wrist for the twelve
cleaning task-target pairs of `assets/tasks/tasks.yaml` (wipe four surfaces with a held cloth
under 5 N, carry four instruments through a brush station, pick four cleaning media),
including spots that are hard to reach (the inside corner, the concave bowl), mounted on the
UR5e on its platform (`iso50`) or on the Robotiq 2F-85 fingers (`rq85_finger`), under the
budgets of the validators and the readiness rules; fill the archive of morphologies (finger
set, two- or three-finger gripper, with or without wrist; slender to stubby; stiff to
compliant) with high composite scores; tendon via spool, Dynamixel joints and wrists, passive
on the host jaw, or a combination.

- Score: the pre-registered composite (`experiments/prereg/score-weights.yaml`): success,
  wipe quality, one minus the damage proxy, one minus the print cost, one minus the effort.
- Archive: b1 morphology class x wrist (6), b2 reach slenderness (5 bins, edges 5.57, 6.66, 7.92, 9.97 since 2026-11-04, b2 on the built section, `docs/decisions/2026-11-04-b2-built-section.md`),
  b3 lateral stiffness under a 5 N probe (5 log bins, edges 0.1, 0.3, 1, 3 N/mm); 150 cells
  (`experiments/archive/descriptors.yaml`).
- Library: the bricks of `grammar/bricks/` with status `available` or `printed_ok` until the
  G1 freeze; from `library-v1` only the frozen `printed_ok` set (`grammar/library-v1.yaml`,
  tag not set yet on 2026-10-20).
- Budget: ten rounds of K = 10 simulated designs (spec 8.1).
