---
id: blk_flytrap_lobe_thickness_gradient_snap
name: Flytrap lobe thickness-gradient snap
organism: Dionaea muscipula (Venus flytrap)
structure: 'Two hinged leaf lobes forming a bi-axially curved shell: the open trap
  is concave (saddle-like) and the closed trap convex, with a growth-derived through-thickness
  strain gradient across the lobe and characteristic length-to-width and length-to-thickness
  ratios concentrated at the midrib and margins.'
function: Two consecutive touches of a potential prey by the trigger hairs load the
  shell past its barrier, after which the lobes invert and catch the prey 100-500
  ms later. The plant keeps the trap in a loaded concave state so closure costs almost
  no metabolic time or force.
mechanism: Turgor-driven growth pre-stresses the concave lobe, storing elastic energy
  in a bistable shell with two low-energy states; the trigger only supplies the activation
  step, then curvature inversion of both principal curvatures runs the closing at
  speeds the growth itself could never produce. The authors transferred the identified
  geometry - dimensional ratios and the thickness gradient - into two bistable lobe
  models, one matching the simulated flytrap geometry and one designed directly in
  CAD, and both show concave-convex bistability and snap closure.
bio_scale_mm:
- 20.0
- 35.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- two bistable snapping lobe demonstrators, one mirroring the simulated flytrap lobe
  geometry and one CAD-designed, 3D printed (process and material not stated), Wermelink
  2025
actuation:
- passive
- other
parameters:
- name: lobe length-to-width ratio
  min: null
  max: null
  unit: dimensionless
  note: identified by the authors as one of the geometrical characteristics controlling
    the bistability and transferred to both printed models; the ratio values are not
    in the abstract available to me.
- name: through-lobe thickness gradient
  min: null
  max: null
  unit: ratio of midrib to margin thickness
  note: the second transferred characteristic; in FDM this becomes a variable-wall
    or variable-infill lobe rather than a material change.
- name: open-state principal curvatures
  min: null
  max: null
  unit: 1/mm
  note: concave open state must hold stored energy; the sign flip of both principal
    curvatures is the snap event.
- name: lobe shell thickness
  min: null
  max: null
  unit: mm
  note: not stated; scale with print nozzle so at least four perimeters cross the
    thinnest region, which is what the fluidic-chamber brick does.
- name: hinge (midrib) length
  min: null
  max: null
  unit: mm
  note: sets the aperture of the pair of snapping lobes as a fingertip.
- name: trigger threshold
  min: 2
  max: 2
  unit: touches
  note: two consecutive trigger-hair stimulations gate the snap in the plant; as a
    brick parameter this reads as the minimum impulse needed to fire the latch.
references:
- doi: 10.1007/978-3-032-07448-5_16
  arxiv: '2511.01350'
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    it to a 3D-printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2301.09179'
  title: Design of Bistable Soft Deployable Structures via a Kirigami-inspired Planar
    Fabrication Approach
  year: 2023
  resolved: true
tags:
- grasp
- capture
- lock
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Deliberate duplicate of an existing mechanism: the library already holds tip_bistable
  (blk_venus_flytrap) and blk_venus_flytrap_bistable_snapping_lobe. I kept it because
  it adds printed evidence and a new parameter set the existing cards do not carry
  - two 3D-printed bistable lobes that actually snap close, plus a transferable geometric
  recipe (dimensional ratios and through-thickness gradient) rather than the curvature-inversion
  principle alone. 2301.09179 is cited as the alternative planar route to the same
  bistable shell (pre-stretch plus kirigami buckling, demonstrated as a delicate-object
  bistable soft gripper and a flytrap-inspired capture robot); it states no filament
  process. Scales: the abstract available to me gives a closure time (100-500 ms)
  but no lobe size, so bio_scale_mm 20-35 mm is the typical trap-lobe scale and is
  flagged as unverified by my sources; print_scale_mm 40-90 mm is a pair of snapping
  lobes used as a fingertip, sized so the shell stays printable with several perimeters
  through the thin margin. Confidence 0.55: concave-convex snapping prints well in
  PETG, but the thickness gradient in FDM must come from geometry or infill grading,
  and neither printed model is reported in TPU or PETG.'
provenance:
  query: bistable gripper
  seed: t004
  source: arxiv
  worker: t004
  batch: 2
---

# Flytrap lobe thickness-gradient snap

Organism: Dionaea muscipula (Venus flytrap).

Structure. Two hinged leaf lobes forming a bi-axially curved shell: the open trap is concave (saddle-like) and the closed trap convex, with a growth-derived through-thickness strain gradient across the lobe and characteristic length-to-width and length-to-thickness ratios concentrated at the midrib and margins.

Function. Two consecutive touches of a potential prey by the trigger hairs load the shell past its barrier, after which the lobes invert and catch the prey 100-500 ms later. The plant keeps the trap in a loaded concave state so closure costs almost no metabolic time or force.

Mechanism. Turgor-driven growth pre-stresses the concave lobe, storing elastic energy in a bistable shell with two low-energy states; the trigger only supplies the activation step, then curvature inversion of both principal curvatures runs the closing at speeds the growth itself could never produce. The authors transferred the identified geometry - dimensional ratios and the thickness gradient - into two bistable lobe models, one matching the simulated flytrap geometry and one designed directly in CAD, and both show concave-convex bistability and snap closure.

Scale: organism 20 to 35 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- two bistable snapping lobe demonstrators, one mirroring the simulated flytrap lobe geometry and one CAD-designed, 3D printed (process and material not stated), Wermelink 2025

References:
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring it to a 3D-printed Bistable Soft Robotic Demonstrator (2025), doi:10.1007/978-3-032-07448-5_16
- Design of Bistable Soft Deployable Structures via a Kirigami-inspired Planar Fabrication Approach (2023), arXiv:2301.09179

Notes. Deliberate duplicate of an existing mechanism: the library already holds tip_bistable (blk_venus_flytrap) and blk_venus_flytrap_bistable_snapping_lobe. I kept it because it adds printed evidence and a new parameter set the existing cards do not carry - two 3D-printed bistable lobes that actually snap close, plus a transferable geometric recipe (dimensional ratios and through-thickness gradient) rather than the curvature-inversion principle alone. 2301.09179 is cited as the alternative planar route to the same bistable shell (pre-stretch plus kirigami buckling, demonstrated as a delicate-object bistable soft gripper and a flytrap-inspired capture robot); it states no filament process. Scales: the abstract available to me gives a closure time (100-500 ms) but no lobe size, so bio_scale_mm 20-35 mm is the typical trap-lobe scale and is flagged as unverified by my sources; print_scale_mm 40-90 mm is a pair of snapping lobes used as a fingertip, sized so the shell stays printable with several perimeters through the thin margin. Confidence 0.55: concave-convex snapping prints well in PETG, but the thickness gradient in FDM must come from geometry or infill grading, and neither printed model is reported in TPU or PETG.
