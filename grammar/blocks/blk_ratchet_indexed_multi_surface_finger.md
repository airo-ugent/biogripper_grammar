---
id: blk_ratchet_indexed_multi_surface_finger
name: Ratchet-indexed multi-surface finger prism
organism: None surveyed (the source gives a mechanism, not an organism)
structure: The finger body is a prism whose long faces are different contact tools
  - flat, convex and concave faces in rigid PLA, and on the four-sided finger a fourth
  deformable face of silicone - keyed to a shaft so the whole face set rotates about
  the finger's own axis. Its base carries a pawl that drops into a toothed collar
  with one tooth per face.
function: Swaps which surface meets the target instead of swapping the finger or fitting
  a tool changer, so one gripper can pinch a thin sheet, cradle a curved part, or
  present a flat or a soft face for pressing. The two fingers with three and four
  faces give nine combinations.
mechanism: Gear ratios between the two finger shafts are tuned so that whenever one
  finger lands a face forward the other does too, which is what lets one motor input
  index both fingers. The pawl permits the spin only in the direction the motor turns
  while the fingers are open, so the selection cannot fire mid-grasp, and it doubles
  as a positive stop for the chosen orientation. Surface geometry, not joint posture,
  is the variable being changed.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Flat, convex and concave finger faces of rigid PLA resin plus a silicone Dragon
  Skin 30 deformable face; process not stated, Nishimura 2024
actuation:
- servo
- passive
parameters:
- name: faces_per_finger
  min: 3
  max: 4
  unit: count
  note: the two finger variants built
- name: face_geometry_variants
  min: 3
  max: 4
  unit: count
  note: flat, convex, concave, and one deformable face added on the four-sided finger
- name: ratchet_teeth
  min: 3
  max: 4
  unit: count
  note: one per face, on the body; one pawl on the base
- name: indexing_gear_pair
  min: null
  max: null
  unit: null
  note: ratio chosen so both fingers present a face forward together; the two driving-shaft
    and two body pitch radii are symbols only in the text read
- name: compliant_face_hardness
  min: null
  max: null
  unit: Shore A
  note: the silicone is named only as Dragon Skin 30; the source states no measured
    hardness
- name: grasp_configurations
  min: 9
  max: 9
  unit: count
  note: surface pairings available from a 3-face and a 4-face finger
- name: min_object_thickness
  min: null
  max: 1
  unit: mm
  note: flat faces are the route to sub-millimetre sheets in the stated requirement
- name: face_width_mm
  min: null
  max: null
  unit: mm
  note: proposed 15 to 30 mm per face so a 30 to 40 mm prism fits a cobot fingertip;
    the source gives no face dimensions
references:
- doi: 10.1109/lra.2024.3376953
  arxiv: null
  title: Single-Motor Robotic Gripper With Multi-Surface Fingers for Variable Grasping
    Configurations
  year: 2024
  resolved: true
tags:
- grasp
- conform
- wipe
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'Second card from the same paper and deliberately split: that paper''s prism
  finger is the brick-shaped payload, the previous card is the selector, and the curator
  may merge them. Best task-set fit in the seed, read against assets/tasks: a flat
  face wipes a tile, a convex face loads a concave bowl, a concave face rolls over
  a 63 mm pipe, and the compliant face is a cloth or media carrier; only the face
  shapes, not the curvatures, come from the source. Both bio_scale_mm and print_scale_mm
  are proposals - the source reports no finger length - with the scale set by an XM430-class
  axis and a gripper that must span objects over 5 kg. No FDM statement in the text
  read; PLA is named as a material but not as a printing process. Overlap with pad_plain,
  pad_pocket and tip_nail_scoop: those are single fixed tips, and this is the first
  card here that indexes several contact geometries on one shaft; overlap with the
  detent card above for the pawl.'
provenance:
  query: single motor multi-finger gripper linkage
  seed: k014
  source: openalex
  worker: k014
  batch: 2
---

# Ratchet-indexed multi-surface finger prism

Organism: None surveyed (the source gives a mechanism, not an organism).

Structure. The finger body is a prism whose long faces are different contact tools - flat, convex and concave faces in rigid PLA, and on the four-sided finger a fourth deformable face of silicone - keyed to a shaft so the whole face set rotates about the finger's own axis. Its base carries a pawl that drops into a toothed collar with one tooth per face.

Function. Swaps which surface meets the target instead of swapping the finger or fitting a tool changer, so one gripper can pinch a thin sheet, cradle a curved part, or present a flat or a soft face for pressing. The two fingers with three and four faces give nine combinations.

Mechanism. Gear ratios between the two finger shafts are tuned so that whenever one finger lands a face forward the other does too, which is what lets one motor input index both fingers. The pawl permits the spin only in the direction the motor turns while the fingers are open, so the selection cannot fire mid-grasp, and it doubles as a positive stop for the chosen orientation. Surface geometry, not joint posture, is the variable being changed.

Scale: organism 40 to 120 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Flat, convex and concave finger faces of rigid PLA resin plus a silicone Dragon Skin 30 deformable face; process not stated, Nishimura 2024

References:
- Single-Motor Robotic Gripper With Multi-Surface Fingers for Variable Grasping Configurations (2024), doi:10.1109/lra.2024.3376953

Notes. Second card from the same paper and deliberately split: that paper's prism finger is the brick-shaped payload, the previous card is the selector, and the curator may merge them. Best task-set fit in the seed, read against assets/tasks: a flat face wipes a tile, a convex face loads a concave bowl, a concave face rolls over a 63 mm pipe, and the compliant face is a cloth or media carrier; only the face shapes, not the curvatures, come from the source. Both bio_scale_mm and print_scale_mm are proposals - the source reports no finger length - with the scale set by an XM430-class axis and a gripper that must span objects over 5 kg. No FDM statement in the text read; PLA is named as a material but not as a printing process. Overlap with pad_plain, pad_pocket and tip_nail_scoop: those are single fixed tips, and this is the first card here that indexes several contact geometries on one shaft; overlap with the detent card above for the pawl.
