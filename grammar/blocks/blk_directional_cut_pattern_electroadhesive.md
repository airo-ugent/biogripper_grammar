---
id: blk_directional_cut_pattern_electroadhesive
name: Directional cut-pattern electroadhesive pad
organism: none (engineered electroadhesion combined with a cut-and-pattern adhesion
  metamaterial)
structure: A thin soft gripping pad whose body carries a periodic cut-and-pattern
  layout, so the pad has a strong-hold direction and a weak-hold direction; the source
  mounts such pads on a two-finger gripper.
function: Holds fragile, deformable and flexible sheets as well as heavy loads against
  the fingers without suction, then releases them quickly when peeled the other way,
  across objects with several different surfaces in one grasp.
mechanism: Electrodes image charges into the counter-surface, so the holding force
  is electrostatic rather than atmospheric. The metamaterial cut pattern amplifies
  adhesion and grasping payload in one loading direction while deliberately reducing
  it in the other, which cancels the residual peel force that normally makes electroadhesive
  grippers slow to release. The design therefore trades maximum strength against peeling
  speed instead of maximising both, and the authors tune that ratio.
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- host_jaw
parameters:
- name: payload_to_body_weight_ratio
  min: 1.0
  max: 1617.0
  unit: ratio
  note: 'the abstract''s upper claim: lifting up to 1617x the gripper''s own body
    weight'
- name: finger_count
  min: 1
  max: 2
  unit: count
  note: single- and multi-fingered peel tests; the demonstration is a two-finger gripper
- name: distinct_surfaces_per_grasp
  min: 1
  max: 5
  unit: count
  note: grasping tests on up to 5 multi-surfaced objects
- name: cut_period_mm
  min: null
  max: null
  unit: mm
  note: pattern periodicity is not given in the abstract; no full text was fetched
    for this hit
- name: cut_depth_fraction
  min: null
  max: null
  unit: fraction of pad thickness
  note: not reported in the abstract
- name: strong_axis_orientation_deg
  min: null
  max: null
  unit: deg
  note: directionality of the pattern relative to the peel; not reported in the abstract
- name: pad_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
references:
- doi: 10.1109/robosoft60065.2024.10522020
  arxiv: '2403.06327'
  title: Hybrid Soft Electrostatic Metamaterial Gripper for Multi-surface, Multi-object
    Adaptation
  year: 2024
  resolved: true
tags:
- adhere
- grasp
- lock
confidence: 0.3
status: verified
restricted: false
notes: 'FLAG FOR THE CURATOR: the holding force is electroadhesion, which needs patterned
  electrodes and high voltage, so it is not mechanical actuation under promotion criterion
  2 and an FDM brick in TPU/PETG/PLA cannot reproduce the adhesion itself - only the
  directional cut-pattern geometry is printable, which is why confidence is low. The
  transferable, purely mechanical part is the anisotropic peel resistance: a pad that
  resists pull-off in one direction and separates almost force-free in the other,
  which is what makes release fast under contact disturbance. OVERLAP: pad_scales
  (snake ventral scales) already owns anisotropic friction from rear-facing edges;
  this card is a different route to the same directional peel behaviour (through-cut
  pattern rather than scale tilt) and could be a merge candidate with a reference
  to the pattern geometry. bio_scale_mm is NOT a measured size - the abstract reports
  no dimensions at all, so 50-100 mm is my assumed fingertip-pad footprint for a two-finger
  gripper and should be treated as unverified; print_scale_mm is likewise a proposal.
  No full text was available for this hit (no text_file), so everything here comes
  from the abstract, and all four geometry parameters are null for that reason. Empty
  evidence lists: the abstract names no fabrication process.'
provenance:
  query: metamaterial finger
  seed: s203
  source: arxiv
  worker: s203
  batch: 1
---

# Directional cut-pattern electroadhesive pad

Organism: none (engineered electroadhesion combined with a cut-and-pattern adhesion metamaterial).

Structure. A thin soft gripping pad whose body carries a periodic cut-and-pattern layout, so the pad has a strong-hold direction and a weak-hold direction; the source mounts such pads on a two-finger gripper.

Function. Holds fragile, deformable and flexible sheets as well as heavy loads against the fingers without suction, then releases them quickly when peeled the other way, across objects with several different surfaces in one grasp.

Mechanism. Electrodes image charges into the counter-surface, so the holding force is electrostatic rather than atmospheric. The metamaterial cut pattern amplifies adhesion and grasping payload in one loading direction while deliberately reducing it in the other, which cancels the residual peel force that normally makes electroadhesive grippers slow to release. The design therefore trades maximum strength against peeling speed instead of maximising both, and the authors tune that ratio.

Scale: organism 50 to 100 mm; proposed brick 40 to 90 mm.

References:
- Hybrid Soft Electrostatic Metamaterial Gripper for Multi-surface, Multi-object Adaptation (2024), doi:10.1109/robosoft60065.2024.10522020

Notes. FLAG FOR THE CURATOR: the holding force is electroadhesion, which needs patterned electrodes and high voltage, so it is not mechanical actuation under promotion criterion 2 and an FDM brick in TPU/PETG/PLA cannot reproduce the adhesion itself - only the directional cut-pattern geometry is printable, which is why confidence is low. The transferable, purely mechanical part is the anisotropic peel resistance: a pad that resists pull-off in one direction and separates almost force-free in the other, which is what makes release fast under contact disturbance. OVERLAP: pad_scales (snake ventral scales) already owns anisotropic friction from rear-facing edges; this card is a different route to the same directional peel behaviour (through-cut pattern rather than scale tilt) and could be a merge candidate with a reference to the pattern geometry. bio_scale_mm is NOT a measured size - the abstract reports no dimensions at all, so 50-100 mm is my assumed fingertip-pad footprint for a two-finger gripper and should be treated as unverified; print_scale_mm is likewise a proposal. No full text was available for this hit (no text_file), so everything here comes from the abstract, and all four geometry parameters are null for that reason. Empty evidence lists: the abstract names no fabrication process.
