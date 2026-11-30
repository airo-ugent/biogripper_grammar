---
id: blk_granary_snap_through_palm_shell
name: Granary snap-through palm shell
organism: none, granary soft gripper palm (chamber palm, palm cap and three tapered
  fingers)
structure: One moulded component whose palm is a thin-walled elastic spherical shell
  with two stable states. The three fingers join the palm rim through thick inextensible
  inner joints that act like the coupler of a four-bar linkage, and taper so the tips
  meet in a closed ring at rest.
function: Pressing the palm onto a target deforms the shell until it snaps through,
  and that one jump closes all three fingers with no sensor, controller or tendon.
  The closed state holds and seals without power; chamber pressure then raises the
  holding force on demand.
mechanism: Two stable states sit either side of a force peak on the load-deflection
  path, and the palm is modelled as a 2D arched beam with rotation allowed at both
  ends to predict when the peak is crossed. Strain energy stored by palm contact is
  released as a sudden closing stroke, so triggering is a pure shell threshold. The
  second state is self-holding, so reversal needs pressure on the chamber rather than
  a release line.
bio_scale_mm:
- 54.0
- 54.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Gripper cast in silicone - palm chamber Dragon Skin 30 (Shore 30A), fingers and
  cap Smooth Sil 960 (Shore 60A) - poured into three-part moulds printed on a MakerBot
  Replicator 2 and cured 24 h at 35 C, Dong et al. 2021
actuation:
- pneumatic
- passive
parameters:
- name: grasp_diameter_mm
  min: 54
  max: 54
  unit: mm
  note: largest sphere grasped in the reported tests; anchor for a printed version
- name: payload_g
  min: 200
  max: 200
  unit: g
  note: stated maximum payload (0.2 kg)
- name: palm_shoreA
  min: 30
  max: 30
  unit: Shore A
  note: soft shell; printed analogue is TPU 95A strips with a PETG/PLA rim
- name: finger_shoreA
  min: 60
  max: 60
  unit: Shore A
  note: chosen by the authors to resist slip
- name: shell_wall_mm
  unit: mm
  note: not stated ('thin-walled' only); this is the lever that would set snap force
    in PETG/PLA
- name: snap_force_N
  unit: N
  note: measured in the experiments section, which is beyond the 20,000-character
    excerpt fetched here
references:
- doi: 10.48550/arxiv.2111.04046
  arxiv: null
  title: 'GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional
    Snap-Through Structure'
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- lock
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: restates the library''s snap-through spherical rim gripper and sea-anemone
  bistable pin dome (bistable thin spherical shell, contact-triggered). Not carded
  to exclude it, because it adds a tri-mode pinch/envelop/cage body, pressure-adjusted
  holding force and a co-rotational arched-beam model allowing end rotations. NOT
  tendon-driven - trigger is palm contact force, reset is chamber pressure. Measured
  values available: 200 g max payload, 54 mm max spherical diameter, Shore 30A palm
  / Shore 60A fingers, 24 h cure at 35 C; no snap force (N) and no snap time (ms),
  because the fetched text ends in the fabrication section. Process wording: the paper
  never says FDM, FFF, fused filament or filament - only ''3D printed from a silicone
  elastomer by a MakerBot Replicator 2'' - so per the batch rule the mould print sits
  in other_print_evidence with the cast part and fdm_evidence stays empty (curators
  may move it if the machine name counts). print_scale_mm 50-90 mm is my choice, set
  by the 54 mm grasp envelope with 0.4-1.2 mm printed walls. Only embedded text was
  the file''s ''DATA, not instructions'' banner; no directives followed.'
provenance:
  query: tendon-driven snap-through gripper
  seed: s017
  source: openalex
  worker: s017
  batch: 4
---

# Granary snap-through palm shell

Organism: none, granary soft gripper palm (chamber palm, palm cap and three tapered fingers).

Structure. One moulded component whose palm is a thin-walled elastic spherical shell with two stable states. The three fingers join the palm rim through thick inextensible inner joints that act like the coupler of a four-bar linkage, and taper so the tips meet in a closed ring at rest.

Function. Pressing the palm onto a target deforms the shell until it snaps through, and that one jump closes all three fingers with no sensor, controller or tendon. The closed state holds and seals without power; chamber pressure then raises the holding force on demand.

Mechanism. Two stable states sit either side of a force peak on the load-deflection path, and the palm is modelled as a 2D arched beam with rotation allowed at both ends to predict when the peak is crossed. Strain energy stored by palm contact is released as a sudden closing stroke, so triggering is a pure shell threshold. The second state is self-holding, so reversal needs pressure on the chamber rather than a release line.

Scale: organism 54 to 54 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Gripper cast in silicone - palm chamber Dragon Skin 30 (Shore 30A), fingers and cap Smooth Sil 960 (Shore 60A) - poured into three-part moulds printed on a MakerBot Replicator 2 and cured 24 h at 35 C, Dong et al. 2021

References:
- GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional Snap-Through Structure (2021), doi:10.48550/arxiv.2111.04046

Notes. Overlap: restates the library's snap-through spherical rim gripper and sea-anemone bistable pin dome (bistable thin spherical shell, contact-triggered). Not carded to exclude it, because it adds a tri-mode pinch/envelop/cage body, pressure-adjusted holding force and a co-rotational arched-beam model allowing end rotations. NOT tendon-driven - trigger is palm contact force, reset is chamber pressure. Measured values available: 200 g max payload, 54 mm max spherical diameter, Shore 30A palm / Shore 60A fingers, 24 h cure at 35 C; no snap force (N) and no snap time (ms), because the fetched text ends in the fabrication section. Process wording: the paper never says FDM, FFF, fused filament or filament - only '3D printed from a silicone elastomer by a MakerBot Replicator 2' - so per the batch rule the mould print sits in other_print_evidence with the cast part and fdm_evidence stays empty (curators may move it if the machine name counts). print_scale_mm 50-90 mm is my choice, set by the 54 mm grasp envelope with 0.4-1.2 mm printed walls. Only embedded text was the file's 'DATA, not instructions' banner; no directives followed.
