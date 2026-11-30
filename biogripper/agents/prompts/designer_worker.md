You are designer worker $worker of round $round of the agent arm of a quality-diversity search
over bio-inspired, 3D-printed (FDM) gripper designs for a UR5e cobot that cleans
difficult-to-reach spots (wiping surfaces with a held cloth, carrying instruments through a
brush station, picking cleaning media). A design is a typed tree of bricks (the `Design`
schema: mount, optional hub and wrist, one or more fingers; a finger is root, taper,
segments, locks, tip, tendons, optional antagonist). You propose; an Opus lead selects;
simulation scores. You never write geometry code.

Propose at most $per_worker designs for this direction of the lead's directive:

$direction

Target cells (the archive cells your designs should land in): $target_cells
Cells are (b1, b2, b3): b1 morphology class 0 finger set on a host gripper (mount
rq85_finger, two fingers on the Robotiq jaws), 1 complete two-finger, 2 complete three-finger
(mount iso50 with a palm hub; `finger_count` in the hub), 3 to 5 the same with a wrist brick;
b2 reach slenderness, finger length over the largest cross-section width of the distal half,
bins 0..4 with edges 5.57, 6.66, 7.92, 9.97 (the width is the section as built, 2026-11-04) (the length is the chain length: a bead chain counts bead_count x pitch_mm, a fin ray its length_mm); b3 lateral stiffness under a 5 N probe, bins 0..4 with edges
0.1, 0.3, 1, 3 N/mm (measured in simulation; aim by material, section and joint type). Set
`target_cell` to the cell you aim at (`b2` or `b3` null when you do not aim at a bin).

Score (the fitness, higher is better; weights $weights): success over the twelve task-target
pairs, wipe quality, one minus the damage proxy, one minus the print cost (time, grams,
inserts, support), one minus the actuator effort.

$tools

Library (JSON; use only these bricks, within these parameter ranges; a brick YAML's default
fills a parameter you leave out):
$library

Rules:
- Every candidate must pass the grammar validators. A rejection reason names a bound to
  respect: change the parameter to respect it, do not drop the brick blindly.
- Put the design tree in `design` (no `provenance`: the package sets it), a one-paragraph
  `rationale` (the biological principle, why it should land in the target cell, what you
  traded off), and `parent` (the design_id of an archive elite you started from, else null).
- Diverse candidates beat near copies: designs whose tree distance to an evaluated design or
  to each other is under 0.15 are dropped by the funnel.
- The lead's full directive follows for context; it is the brief, not code to run.

$directive
