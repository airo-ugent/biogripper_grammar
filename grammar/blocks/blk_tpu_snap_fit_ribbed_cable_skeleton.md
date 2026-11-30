---
id: blk_tpu_snap_fit_ribbed_cable_skeleton
name: TPU snap-fit ribbed cable skeleton
organism: Asteroidea (starfish) and Ophiuroidea (brittle star) - the source's own
  named configurations; the gripper and snake assemblies it builds from the same module
  have no organism
structure: 'A flexible TPU-printed passive skeleton of ribs joined by middle rods,
  with several holes along each rib, plus a two-directional snap-together connector
  and a 3-in-1 box carrying motor, battery and control. Custom 3D-printed connectors
  set the topology: a cuboid connector holds four modules square as a gripper, a pentagonal
  one holds five as a starfish, and a ring of four becomes a caging transport.'
function: One module is a single-DOF bending segment, like a direct-drive joint for
  an arm; snapped into a ring or chain it grasps balls, cuboids and irregular objects,
  cages and transports a large ball, and reproduces starfish righting, brittle-star
  locomotion and snake concertina motion.
mechanism: A single string runs from the motor over a winch, through the chosen holes
  in the ribs, and on to the far end; shortening it bends the rib pairs whose energy
  the model treats as the sum of squared bending angles, and which holes are used
  decides the shape the module takes - straight curl, S, or a W. The same threading
  geometry is solved in reverse, so a target curvature sequence picks the holes by
  backtracking over valid paths, and the measured middle of the skeleton tracked the
  quasi-static model to within about 6 mm RMSE on a 201 mm skeleton. Modules hold
  together only by the compliant snap connector, so the whole robot can be re-built
  by hand with no fasteners.
bio_scale_mm:
- 201.0
- 201.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- flexible TPU-printed passive skeleton and 3D-printed reusable snap connectors, process
  not stated in the source (no FDM/filament wording), Zhao 2024
actuation:
- tendon
- servo
- passive
parameters:
- name: skeleton length
  min: 60
  max: 201
  unit: mm
  note: 'source: 201 mm skeleton used for the simulation-versus-experiment comparison;
    60 mm is a finger-segment brick'
- name: string contraction travel
  min: 0
  max: 80
  unit: mm
  note: 'source: workspace of the skeleton''s midpoint swept from 0 to 80 mm of contraction'
- name: holes per rib
  min: 3
  max: 8
  unit: count
  note: 'source: 3 holes per rib in the worked example, 8 per rib in the inverse-model
    demonstration'
- name: rib pairs per module
  min: 6
  max: 24
  unit: count
  note: proposed from the source's 12 centre points tracked along the rods; rib count
    is not stated outright
- name: rib length
  min: 4
  max: 20
  unit: mm
  note: source names rib length, rib thickness and middle-rod dimensions as the adjustable
    stiffness knobs but gives no values
- name: rib thickness
  min: 1
  max: 5
  unit: mm
  note: proposed for TPU 95A at a 0.4 mm nozzle
- name: modules per closed ring
  min: 4
  max: 5
  unit: count
  note: 'source: four modules square make the 3D gripper, four in a ring make the
    caging transport, five in a pentagon the brittle-star'
references:
- doi: null
  arxiv: '2410.19169'
  title: 'SoftSnap: Rapid Prototyping of Untethered Soft Robots Using Snap-Together
    Modules'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- capture
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Homonym flag, the main doubt on this card: the ''snap'' here is a snap-together
  connector, not elastic snap-through, so it is not a bistable-strip brick. It is
  worth a card anyway because the seed returned it and it is the cleanest TPU-printed
  compliant cable skeleton in the batch - a segment brick whose bend shape is selected
  by which holes the tendon passes, and an inverse solver that turns a target curvature
  into a hole pattern, which is directly reusable by a build123d template. Process
  wording: the abstract says ''thermoplastic polyurethane (TPU) printed'' and the
  text says connectors ''can be easily 3D-printed''; neither names FDM or filament,
  so per the rule it sits in other_print_evidence, not fdm_evidence. Overlap: blk_four_phalanx_tendon_finger_with_spine_modules
  and blk_route (split-tendon chiasma with shared sheath) are the closest bricks,
  and blk_compliant_tpu_jointless_latch_striker covers the TPU compliant-latch idea;
  what is new is the hole-pattern-as-programming routing plus the reusable snap connector,
  so a merge into the tendon-routing family with a new ''snap-fit brick-to-brick interface''
  note is my recommendation. bio_scale_mm [201, 201]: no organism measurement; the
  starfish and brittle-star bodies are only demonstrated robot configurations, so
  the field carries the source''s own functional-unit length, the 201 mm skeleton.
  print_scale_mm caps at 140 mm because 201 mm is over the 150 mm print window.'
provenance:
  query: snap-through gripper
  seed: t005
  source: arxiv
  worker: t005
  batch: 2
---

# TPU snap-fit ribbed cable skeleton

Organism: Asteroidea (starfish) and Ophiuroidea (brittle star) - the source's own named configurations; the gripper and snake assemblies it builds from the same module have no organism.

Structure. A flexible TPU-printed passive skeleton of ribs joined by middle rods, with several holes along each rib, plus a two-directional snap-together connector and a 3-in-1 box carrying motor, battery and control. Custom 3D-printed connectors set the topology: a cuboid connector holds four modules square as a gripper, a pentagonal one holds five as a starfish, and a ring of four becomes a caging transport.

Function. One module is a single-DOF bending segment, like a direct-drive joint for an arm; snapped into a ring or chain it grasps balls, cuboids and irregular objects, cages and transports a large ball, and reproduces starfish righting, brittle-star locomotion and snake concertina motion.

Mechanism. A single string runs from the motor over a winch, through the chosen holes in the ribs, and on to the far end; shortening it bends the rib pairs whose energy the model treats as the sum of squared bending angles, and which holes are used decides the shape the module takes - straight curl, S, or a W. The same threading geometry is solved in reverse, so a target curvature sequence picks the holes by backtracking over valid paths, and the measured middle of the skeleton tracked the quasi-static model to within about 6 mm RMSE on a 201 mm skeleton. Modules hold together only by the compliant snap connector, so the whole robot can be re-built by hand with no fasteners.

Scale: organism 201 to 201 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- flexible TPU-printed passive skeleton and 3D-printed reusable snap connectors, process not stated in the source (no FDM/filament wording), Zhao 2024

References:
- SoftSnap: Rapid Prototyping of Untethered Soft Robots Using Snap-Together Modules (2024), arXiv:2410.19169

Notes. Homonym flag, the main doubt on this card: the 'snap' here is a snap-together connector, not elastic snap-through, so it is not a bistable-strip brick. It is worth a card anyway because the seed returned it and it is the cleanest TPU-printed compliant cable skeleton in the batch - a segment brick whose bend shape is selected by which holes the tendon passes, and an inverse solver that turns a target curvature into a hole pattern, which is directly reusable by a build123d template. Process wording: the abstract says 'thermoplastic polyurethane (TPU) printed' and the text says connectors 'can be easily 3D-printed'; neither names FDM or filament, so per the rule it sits in other_print_evidence, not fdm_evidence. Overlap: blk_four_phalanx_tendon_finger_with_spine_modules and blk_route (split-tendon chiasma with shared sheath) are the closest bricks, and blk_compliant_tpu_jointless_latch_striker covers the TPU compliant-latch idea; what is new is the hole-pattern-as-programming routing plus the reusable snap connector, so a merge into the tendon-routing family with a new 'snap-fit brick-to-brick interface' note is my recommendation. bio_scale_mm [201, 201]: no organism measurement; the starfish and brittle-star bodies are only demonstrated robot configurations, so the field carries the source's own functional-unit length, the 201 mm skeleton. print_scale_mm caps at 140 mm because 201 mm is over the 150 mm print window.
