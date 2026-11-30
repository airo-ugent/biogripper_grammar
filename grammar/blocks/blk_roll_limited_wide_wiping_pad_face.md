---
id: blk_roll_limited_wide_wiping_pad_face
name: Roll-limited wide wiping pad face
organism: None reported (a KUKA LWR end-effector wiping a rigid table; the source
  is a contact-control paper, not a zoology source)
structure: A flat tool face lying on the surface, modelled as a rectangular contact
  patch whose only geometric inputs are the two distances from the centre of the face
  to its edges along the in-plane axes. The face is pressed against the plane by a
  vertical position constraint plus constraints on the two roll directions.
function: It lets an arm shear a surface along a closed circular stroke while a human
  moves, stops and pokes the tool, without the tool peeling up on one edge. The reported
  signature is that the commanded contact force rises when the tool accelerates along
  its shorter side.
mechanism: Coulomb friction caps the tangential force at the coefficient times the
  normal force, and a wide face must additionally cap the torsional and shear moments
  so that the centre of pressure stays inside the patch. Those moment limits are products
  of the normal force with the edge distances, so roll margin scales with the face
  width measured perpendicular to the stroke and the arm has to push harder in the
  direction where the face is narrow. A corner or gap tip that narrows the face therefore
  loses shear capacity unless it is loaded harder, braced by a trailing skirt, or
  driven so the stroke runs along its long side.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: face half-extent across the stroke (h_x, h_y)
  min: null
  max: null
  unit: mm
  note: the distance from the centre of the hand to the edge of the hand in x and
    y for a rectangular contact patch; these multiply the normal force in the two
    roll constraints (arXiv:1707.00484, eq. 17). The numeric values sit in inline
    math that the text extraction stripped, so a template must sweep them.
- name: pad face width
  min: 40
  max: 120
  unit: mm
  note: proposed by me for a cobot wiping face; the source reports no tool dimensions
- name: pad thickness
  min: 3
  max: 15
  unit: mm
  note: proposed; stiff enough in its own plane to carry shear, thin enough to slide
    under a rim
- name: face aspect ratio, long side over short side
  min: 1
  max: 3
  unit: ratio
  note: proposed; the paper's observation is that the short-side direction is the
    roll-prone one, so a wide thin strip is the orientation that wipes with least
    normal load
- name: stroke direction relative to the face long axis
  min: 0
  max: 90
  unit: deg
  note: 0 deg is shearing along the long side (largest roll margin); 90 deg is the
    case the source reports as needing extra push
- name: static friction coefficient
  min: null
  max: null
  unit: ratio
  note: stated only to depend on the material of the object; no value reported
- name: torsional friction coefficient (mu_t)
  min: null
  max: null
  unit: ratio
  note: enters the roll constraint as a product with the normal force; value stripped
    with the equations
- name: normal-force allowance over the pure-shear requirement
  min: 1.3
  max: 3
  unit: ratio
  note: my proposed design allowance for the extra normal force the source measured
    when the tool accelerated along its short side
references:
- doi: null
  arxiv: '1707.00484'
  title: A Projected Inverse Dynamics Approach for Dual-arm Cartesian Impedance Control
  year: 2017
  resolved: true
- doi: null
  arxiv: '2010.15916'
  title: A Method for Constraint Inference Using Pose and Wrench Measurements
  year: 2020
  resolved: true
- doi: null
  arxiv: '2210.10865'
  title: Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory
    Optimization
  year: 2022
  resolved: true
tags:
- wipe
- conform
- clean
- scrape
confidence: 0.8
status: verified
restricted: false
notes: 'No organism, so bio_scale_mm is 0 by the convention already used for the library''s
  organism-free cards (e.g. blk_angled_bristle_array_anisotropic, blk_shear_loaded_elastomer_pad_rcc_mount).
  SCALE CHOICE: print_scale_mm 40-120 mm is my proposal for a wiping face that a gripper
  palm can carry; the sources give no dimensions anywhere in the extracted text. EVIDENCE:
  the load-bearing facts are all qualitative because inline math and figure values
  were stripped - arXiv:1707.00484 states the roll constraints are imposed on the
  torsional and shear moment so the centre of pressure stays inside a rectangular
  contact patch, and reports that the hand is more prone to rolling and the robot
  pushes harder when it accelerates along its shorter side; arXiv:2010.15916 backs
  the reading that wiping is a geometric constraint whose reaction wrench is normal
  to the plane; arXiv:2210.10865 executes wipes under admittance control with a normal
  force satisfying hardware requirements. OVERLAP: complementary to pad_plain (pad
  family, no source states a footprint rule) and to blk_human_palm_shear_sensing_wipe_pad
  (that one is about sensing shear, this one about resisting edge-lift); the corner/gap
  angle is negative-space and new - narrowing a face to reach a corner costs roll
  capacity, which no existing brick records. DOUBT: a printed pad''s friction coefficient
  against a real table is not characterised here, so the footprint rule is a relative
  ranking, not an absolute force prediction.'
provenance:
  query: wiping table
  seed: c006
  source: arxiv
  worker: c006
  batch: 2
---

# Roll-limited wide wiping pad face

Organism: None reported (a KUKA LWR end-effector wiping a rigid table; the source is a contact-control paper, not a zoology source).

Structure. A flat tool face lying on the surface, modelled as a rectangular contact patch whose only geometric inputs are the two distances from the centre of the face to its edges along the in-plane axes. The face is pressed against the plane by a vertical position constraint plus constraints on the two roll directions.

Function. It lets an arm shear a surface along a closed circular stroke while a human moves, stops and pokes the tool, without the tool peeling up on one edge. The reported signature is that the commanded contact force rises when the tool accelerates along its shorter side.

Mechanism. Coulomb friction caps the tangential force at the coefficient times the normal force, and a wide face must additionally cap the torsional and shear moments so that the centre of pressure stays inside the patch. Those moment limits are products of the normal force with the edge distances, so roll margin scales with the face width measured perpendicular to the stroke and the arm has to push harder in the direction where the face is narrow. A corner or gap tip that narrows the face therefore loses shear capacity unless it is loaded harder, braced by a trailing skirt, or driven so the stroke runs along its long side.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

References:
- A Projected Inverse Dynamics Approach for Dual-arm Cartesian Impedance Control (2017), arXiv:1707.00484
- A Method for Constraint Inference Using Pose and Wrench Measurements (2020), arXiv:2010.15916
- Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory Optimization (2022), arXiv:2210.10865

Notes. No organism, so bio_scale_mm is 0 by the convention already used for the library's organism-free cards (e.g. blk_angled_bristle_array_anisotropic, blk_shear_loaded_elastomer_pad_rcc_mount). SCALE CHOICE: print_scale_mm 40-120 mm is my proposal for a wiping face that a gripper palm can carry; the sources give no dimensions anywhere in the extracted text. EVIDENCE: the load-bearing facts are all qualitative because inline math and figure values were stripped - arXiv:1707.00484 states the roll constraints are imposed on the torsional and shear moment so the centre of pressure stays inside a rectangular contact patch, and reports that the hand is more prone to rolling and the robot pushes harder when it accelerates along its shorter side; arXiv:2010.15916 backs the reading that wiping is a geometric constraint whose reaction wrench is normal to the plane; arXiv:2210.10865 executes wipes under admittance control with a normal force satisfying hardware requirements. OVERLAP: complementary to pad_plain (pad family, no source states a footprint rule) and to blk_human_palm_shear_sensing_wipe_pad (that one is about sensing shear, this one about resisting edge-lift); the corner/gap angle is negative-space and new - narrowing a face to reach a corner costs roll capacity, which no existing brick records. DOUBT: a printed pad's friction coefficient against a real table is not characterised here, so the footprint rule is a relative ranking, not an absolute force prediction.
