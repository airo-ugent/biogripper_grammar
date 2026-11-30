---
id: blk_pangolin_shingle_jamming_layer
name: Pangolin shingle jamming layer
organism: Pholidota (pangolins, Manis spp.)
structure: 'A soft robotic finger built as two stacked layers: an outer variable-stiffness
  layer of overlapping, scale-like shingles and an inner pneumatic driving layer whose
  surface is toothed. The shingle layer wraps the finger the way imbricated scales
  wrap a pangolin, each tile lying partly over its neighbour so the sheet can open
  up in one direction.'
function: In the animal the scales stay loose and slippery during normal activity
  and are pressed into a tough continuous shell when the animal curls and is threatened.
  In the gripper the same layer keeps the finger compliant enough to wrap an object,
  then hardens so the arm can carry the load; the paper also uses the stiffness change
  as a safe-grasping variable in its autonomous controller.
mechanism: Pressurising the toothed actuator loads the shingle stack, so the overlapping
  tile edges bear on one another and on the toothed profile instead of sliding freely;
  the reported result is a gripper stiff to more than twice the level of the same
  pneumatic finger without the variable-stiffness layer. The abstract does not say
  whether the lock is frictional interlock, geometric wedging, or tooth ratcheting,
  which is the main open question for a brick template. Stiffness is set continuously
  by the same pressure that drives the finger, so no separate stiffening actuator
  is needed.
bio_scale_mm:
- 8.0
- 40.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Three-finger soft gripper fabricated by 3D printing plus moulding of a super-elastic
  material; the printing process and material are not stated, so it is not recorded
  as FDM - Sun et al. 2020
actuation:
- pneumatic
- passive
- tendon
parameters:
- name: shingle overlap fraction of tile length
  min: 0.25
  max: 0.5
  unit: '-'
  note: our proposal; the source gives no dimensions
- name: tile thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed PETG/TPU wall for a shingled skin; not in source
- name: tiles per finger row
  min: 3
  max: 8
  unit: count
  note: proposed, to cover a 60-140 mm finger with 15-30 mm tiles
- name: tooth pitch on the confining surface
  min: 1
  max: 4
  unit: mm
  note: the source has a 'toothed pneumatic actuator' but gives no tooth size
- name: stiffness gain over plain pneumatic finger
  min: 2
  max: 2.5
  unit: x
  note: 'source: ''more than twice higher than the pneumatic gripper without variable
    stiffness structure'''
- name: number of stacked layers
  min: 2
  max: 2
  unit: count
  note: variable-stiffness layer plus pneumatic driving layer, per the abstract
references:
- doi: 10.1016/j.rcim.2019.101848
  arxiv: null
  title: A soft gripper with variable stiffness inspired by pangolin scales, toothed
    pneumatic actuator and autonomous controller
  year: 2020
  resolved: true
tags:
- stiffen
- conform
- grasp
- wrap
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_pangolin_imbricated_scale_shingle_skin (same organism and same
  imbricated-shingle idea). What this card adds is a gripper-scale demonstration with
  a measured stiffness gain (>=2x) and a load path - a toothed surface pressed against
  the shingle stack - that a printed brick can copy directly, which the existing shingle
  brick does not carry. Class mismatch to flag: the source drives it with pressure,
  not a tendon or servo; ''tendon'' is listed only as our proposed equivalent (an
  inextensible sleeve cinched by one cord, as in blk_tendon_driven_finger_with_jamming_sheath),
  and the source supports neither numbers nor a latch for that variant. bio_scale_mm
  is NOT from the source, which gives no pangolin dimensions; 8-40 mm is the exposed
  span of one imbricated scale on a medium pangolin, taken as general knowledge and
  used only to fix a tile-to-finger ratio. print_scale_mm 60-140 mm is a cobot fingertip-to-finger
  span, also our choice. Only the abstract was available for this hit (no text_file),
  so mechanism details beyond the two layers are inferred from the abstract wording
  and should be re-checked against the full text before promoting.'
provenance:
  query: pangolin scale inspired flexible armour stiffness
  seed: j019
  source: s2
  worker: j019
  batch: 3
---

# Pangolin shingle jamming layer

Organism: Pholidota (pangolins, Manis spp.).

Structure. A soft robotic finger built as two stacked layers: an outer variable-stiffness layer of overlapping, scale-like shingles and an inner pneumatic driving layer whose surface is toothed. The shingle layer wraps the finger the way imbricated scales wrap a pangolin, each tile lying partly over its neighbour so the sheet can open up in one direction.

Function. In the animal the scales stay loose and slippery during normal activity and are pressed into a tough continuous shell when the animal curls and is threatened. In the gripper the same layer keeps the finger compliant enough to wrap an object, then hardens so the arm can carry the load; the paper also uses the stiffness change as a safe-grasping variable in its autonomous controller.

Mechanism. Pressurising the toothed actuator loads the shingle stack, so the overlapping tile edges bear on one another and on the toothed profile instead of sliding freely; the reported result is a gripper stiff to more than twice the level of the same pneumatic finger without the variable-stiffness layer. The abstract does not say whether the lock is frictional interlock, geometric wedging, or tooth ratcheting, which is the main open question for a brick template. Stiffness is set continuously by the same pressure that drives the finger, so no separate stiffening actuator is needed.

Scale: organism 8 to 40 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Three-finger soft gripper fabricated by 3D printing plus moulding of a super-elastic material; the printing process and material are not stated, so it is not recorded as FDM - Sun et al. 2020

References:
- A soft gripper with variable stiffness inspired by pangolin scales, toothed pneumatic actuator and autonomous controller (2020), doi:10.1016/j.rcim.2019.101848

Notes. Overlaps blk_pangolin_imbricated_scale_shingle_skin (same organism and same imbricated-shingle idea). What this card adds is a gripper-scale demonstration with a measured stiffness gain (>=2x) and a load path - a toothed surface pressed against the shingle stack - that a printed brick can copy directly, which the existing shingle brick does not carry. Class mismatch to flag: the source drives it with pressure, not a tendon or servo; 'tendon' is listed only as our proposed equivalent (an inextensible sleeve cinched by one cord, as in blk_tendon_driven_finger_with_jamming_sheath), and the source supports neither numbers nor a latch for that variant. bio_scale_mm is NOT from the source, which gives no pangolin dimensions; 8-40 mm is the exposed span of one imbricated scale on a medium pangolin, taken as general knowledge and used only to fix a tile-to-finger ratio. print_scale_mm 60-140 mm is a cobot fingertip-to-finger span, also our choice. Only the abstract was available for this hit (no text_file), so mechanism details beyond the two layers are inferred from the abstract wording and should be re-checked against the full text before promoting.
