---
id: blk_curvature_matched_tendon_finger_chain
name: Curvature-matched tendon finger chain
organism: Aves (perching birds); UAV landing-gear realization
structure: Two opposing feet, each a chain of two or more segments linked so the digit
  curls inward, with one cable tendon running along the flexor (inner) side of the
  whole chain. The segments' rest shape is a gentle inward arc rather than a straight
  link.
function: Closes around a branch, rod or pipe of a wide range of cross-section shapes,
  sizes and orientations from a single tendon pull. The grasp is a wrap whose contact
  is spread along the target, not a point pinch, which is what lets one stroke hold
  differently sized perches.
mechanism: The empirical-computational model relates foot curvature to cable displacement
  and tension, and the tension to the weight the vehicle hangs from the perch, so
  a given tendon stroke predicts both the wrap arc and the force on the target. Underactuation
  at the intersegmental joints lets the chain conform to the object's surface without
  knowing its size in advance, and the opposing pair closes the loop into force closure.
  For a brick this means one cord plus a preset arc per segment is enough to grade
  a whole family of targets.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 10.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: segments_per_digit
  min: 2
  max: 4
  unit: count
  note: abstract states multi-segmented feet; the count is proposed, not reported
- name: segment_length_mm
  min: 12
  max: 35
  unit: mm
  note: proposed for a cobot finger chain; not in source
- name: digit_rest_curvature_radius_mm
  min: 10
  max: 60
  unit: mm
  note: proposed; the model's input is curvature but the abstract gives no values
- name: target_cross_section_mm
  min: 6
  max: 50
  unit: mm
  note: abstract claims a range of cross-section shapes and sizes; numbers set from
    the task targets (pipe, bowl rim, edge)
- name: wrap_arc_deg
  min: 150
  max: 320
  unit: deg
  note: proposed; full enclosure not needed once the arc passes about 180 deg
- name: tendon_stroke_mm
  min: 5
  max: 30
  unit: mm
  note: proposed span of the model's displacement input
references:
- doi: 10.1115/imece2018-86615
  arxiv: null
  title: Computational Design of a Bird-Inspired Perching Landing Gear Mechanism
  year: 2018
  resolved: true
- doi: 10.1126/scirobotics.abj7562
  arxiv: null
  title: Bird-inspired dynamic grasping and perching in arboreal environments
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: shares the organism and the tendon-driven toe closing with blk_bird_tendon_lock
  (brick ratchet), but its mechanism is geometry plus underactuated curvature, not
  the tendon-sheath ratchet, so it is a segment/finger brick where the ratchet is
  a lock brick - the curator may still call it a merge. print_scale_mm chosen from
  the gripper side, not from the source (which sizes a UAV foot): 10-120 mm is a three-segment
  wrapping finger that can enclose a 6-50 mm convex pipe or hook a bowl rim, which
  is the size band the registry''s segment and tip families already use. bio_scale_mm
  is an estimate of a passerine foot span, not a reported figure - the abstract gives
  no dimensions. No print evidence: neither available abstract states a fabrication
  process. Mechanical argument for a coupon: a 10-35 mm arced PETG or TPU 95A link
  with a 2-4 mm tendon channel prints lying flat at 0.4 mm nozzle without supports;
  the uncertainty is joint friction, not printability.'
provenance:
  query: bird foot perching grasp mechanism robot
  seed: s013
  source: crossref
  worker: s013
  batch: 1
---

# Curvature-matched tendon finger chain

Organism: Aves (perching birds); UAV landing-gear realization.

Structure. Two opposing feet, each a chain of two or more segments linked so the digit curls inward, with one cable tendon running along the flexor (inner) side of the whole chain. The segments' rest shape is a gentle inward arc rather than a straight link.

Function. Closes around a branch, rod or pipe of a wide range of cross-section shapes, sizes and orientations from a single tendon pull. The grasp is a wrap whose contact is spread along the target, not a point pinch, which is what lets one stroke hold differently sized perches.

Mechanism. The empirical-computational model relates foot curvature to cable displacement and tension, and the tension to the weight the vehicle hangs from the perch, so a given tendon stroke predicts both the wrap arc and the force on the target. Underactuation at the intersegmental joints lets the chain conform to the object's surface without knowing its size in advance, and the opposing pair closes the loop into force closure. For a brick this means one cord plus a preset arc per segment is enough to grade a whole family of targets.

Scale: organism 15 to 60 mm; proposed brick 10 to 120 mm.

References:
- Computational Design of a Bird-Inspired Perching Landing Gear Mechanism (2018), doi:10.1115/imece2018-86615
- Bird-inspired dynamic grasping and perching in arboreal environments (2021), doi:10.1126/scirobotics.abj7562

Notes. Overlap: shares the organism and the tendon-driven toe closing with blk_bird_tendon_lock (brick ratchet), but its mechanism is geometry plus underactuated curvature, not the tendon-sheath ratchet, so it is a segment/finger brick where the ratchet is a lock brick - the curator may still call it a merge. print_scale_mm chosen from the gripper side, not from the source (which sizes a UAV foot): 10-120 mm is a three-segment wrapping finger that can enclose a 6-50 mm convex pipe or hook a bowl rim, which is the size band the registry's segment and tip families already use. bio_scale_mm is an estimate of a passerine foot span, not a reported figure - the abstract gives no dimensions. No print evidence: neither available abstract states a fabrication process. Mechanical argument for a coupon: a 10-35 mm arced PETG or TPU 95A link with a 2-4 mm tendon channel prints lying flat at 0.4 mm nozzle without supports; the uncertainty is joint friction, not printability.
