---
id: blk_rough_face_miura_pinch_panels
name: Rough-face Miura pinch panels
organism: none (tessellated PLA grip panel with TPU living hinges, origami fabric
  gripper face)
structure: Stiff PLA parallelogram panels, 18 mm by 32 mm and 2.4 mm thick, joined
  by grooved TPU living hinges 1.2 mm wide into a Miura-folded jaw face, whose working
  surface is the print texture itself or an added coating.
function: The face closes 52 mm from full open to collapsed, pinches a limp dry ply
  across about 38 cm2 per face and lifts it with no observed fibre damage, while the
  hinged facets bend over sharp mould edges and steep flex regions instead of bridging
  them.
mechanism: Miura kinematics make the same fold both deploy and conform, so clamp load
  from the host jaw is distributed over many facets rather than at one ridge; grip
  comes from friction on that printed roughness, which is why the authors' design
  rule is to 'enhance the surface friction using built-in roughness fabrication methods
  or by adding coatings'. Wrinkle removal is delegated to a separate enclosed pneumatic
  bladder press at 103 kPa (15 psi) supply giving 1.5-2.1 N/cm2 over roughly 180 cm2,
  inflated in about 1.2 s, which presses the fabric into concavities but springs back
  at sharp internal corners.
bio_scale_mm:
- 18.0
- 32.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Miura-fold gripper faces with rigid tessellations and flexible hinge connections,
  PLA panels plus TPU hinges printed on a Prusa i3 MK3S+ desktop machine (material
  extrusion, MEX), tested picking microfiber, cotton, polyester and carbon fabric
  on a Hand-E UR5e cobot, Alebooyeh 2026
other_print_evidence: []
actuation:
- host_jaw
- pneumatic
parameters:
- name: panel_short_side_mm
  min: 18
  max: 18
  unit: mm
  note: measured build value, Alebooyeh 2026
- name: panel_long_side_mm
  min: 32
  max: 32
  unit: mm
  note: measured build value; design rule keeps panel length at 30-50% of the closing
    distance
- name: panel_acute_angle_deg
  min: 35
  max: 45
  unit: deg
  note: design rule; the tested build used 37 deg
- name: panel_thickness_mm
  min: 2.4
  max: 2.4
  unit: mm
  note: PLA tessellation thickness as built
- name: hinge_width_mm
  min: 1.2
  max: 1.2
  unit: mm
  note: TPU living hinge, with variable groove cutouts in the mid-region for directional
    compliance
- name: closing_distance_mm
  min: 52
  max: 52
  unit: mm
  note: fully open to fully collapsed
- name: contact_area_mm2
  min: 3800
  max: 3800
  unit: mm2
  note: about 38 cm2 per gripper face, the geometry that makes a rough face work on
    a 0.11 mm ply
- name: face_ridge_relief_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed only; the paper states built-in roughness or a coating but never
    measures a ridge height, a friction coefficient or a grip force
references:
- doi: 10.1007/978-3-032-16889-4_80
  arxiv: null
  title: A Prototype System Integration Solution for Limp Fabric Handling Utilizing
    Reconfigurable and Scalable Grippers
  year: 2026
  resolved: true
- doi: 10.1109/iros55552.2023.10341428
  arxiv: '2301.09688'
  title: Rapid Grasping of Fabric Using Bionic Soft Grippers with Elastic Instability
  year: 2023
  resolved: true
tags:
- grasp
- conform
- capture
- wrap
confidence: 0.85
status: promoted
restricted: false
notes: 'Only hit in this seed with genuine FDM evidence, and it is on microfiber,
  so it carries this class even though the working surface is printed roughness rather
  than hooks. Measured values from Alebooyeh 2026: fabrics microfiber 95 g/m2 / 0.11
  mm, polyester 110/0.14, cotton 170/0.18, carbon 255/0.20; gripper mass 310 g without
  frame; average cycle (grip, lift 25 cm, place, open) 38-41 s per fabric against
  a 75 pcs/h target; no grip force, no friction coefficient and no removal fraction
  reported, which is the gap a template build must fill. bio_scale_mm is the reported
  panel footprint (18 x 32 mm) because there is no organism; print_scale_mm [30, 70]
  is chosen so one fingertip face holds several panels and approaches the demonstrated
  38 cm2 contact area, and the 52 mm closing distance sets the lower bound. Overlaps:
  pad_tread (print-ridge and layer-ridge directional friction faces, knurled TPU insert)
  for the roughness mechanism, and wrist_waterbomb for the origami panel family (waterbomb,
  not Miura); the fabric-cusp snap-pinch line of tip_bistable is untouched. Xiong
  2023 is listed only for contrast and is deliberately not carded: it is a prestressed
  semi-rigid snap-pinch gripper, already three times in tip_bistable (thumb-index
  snap pinch, bistable snap pinch gathers fabric cusp, prestressed ribbon snap-pinch),
  and its abstract adds measured numbers but no confirmed filament - span 86 mm fully
  open, 46 ms rapid close, 2.7x the span and 10.9x the speed of its reference gripper,
  i.e. 3 orders of magnitude faster than the 38-41 s compliant cycle above; if a later
  pass wants the 46 ms figure in the library it should be added to tip_bistable, not
  carded as a new mechanism. Also in scope of the bladder press in Alebooyeh 2026
  (pneumatic de-wrinkling tool, springback at sharp concave corners) but that is a
  flattening tool, not a hook class, so no card. No embedded instructions found in
  any fetched text.'
provenance:
  query: needle gripper composite fabric handling
  seed: h009
  source: openalex
  worker: h009
  batch: 4
---

# Rough-face Miura pinch panels

Organism: none (tessellated PLA grip panel with TPU living hinges, origami fabric gripper face).

Structure. Stiff PLA parallelogram panels, 18 mm by 32 mm and 2.4 mm thick, joined by grooved TPU living hinges 1.2 mm wide into a Miura-folded jaw face, whose working surface is the print texture itself or an added coating.

Function. The face closes 52 mm from full open to collapsed, pinches a limp dry ply across about 38 cm2 per face and lifts it with no observed fibre damage, while the hinged facets bend over sharp mould edges and steep flex regions instead of bridging them.

Mechanism. Miura kinematics make the same fold both deploy and conform, so clamp load from the host jaw is distributed over many facets rather than at one ridge; grip comes from friction on that printed roughness, which is why the authors' design rule is to 'enhance the surface friction using built-in roughness fabrication methods or by adding coatings'. Wrinkle removal is delegated to a separate enclosed pneumatic bladder press at 103 kPa (15 psi) supply giving 1.5-2.1 N/cm2 over roughly 180 cm2, inflated in about 1.2 s, which presses the fabric into concavities but springs back at sharp internal corners.

Scale: organism 18 to 32 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Miura-fold gripper faces with rigid tessellations and flexible hinge connections, PLA panels plus TPU hinges printed on a Prusa i3 MK3S+ desktop machine (material extrusion, MEX), tested picking microfiber, cotton, polyester and carbon fabric on a Hand-E UR5e cobot, Alebooyeh 2026

References:
- A Prototype System Integration Solution for Limp Fabric Handling Utilizing Reconfigurable and Scalable Grippers (2026), doi:10.1007/978-3-032-16889-4_80
- Rapid Grasping of Fabric Using Bionic Soft Grippers with Elastic Instability (2023), doi:10.1109/iros55552.2023.10341428

Notes. Only hit in this seed with genuine FDM evidence, and it is on microfiber, so it carries this class even though the working surface is printed roughness rather than hooks. Measured values from Alebooyeh 2026: fabrics microfiber 95 g/m2 / 0.11 mm, polyester 110/0.14, cotton 170/0.18, carbon 255/0.20; gripper mass 310 g without frame; average cycle (grip, lift 25 cm, place, open) 38-41 s per fabric against a 75 pcs/h target; no grip force, no friction coefficient and no removal fraction reported, which is the gap a template build must fill. bio_scale_mm is the reported panel footprint (18 x 32 mm) because there is no organism; print_scale_mm [30, 70] is chosen so one fingertip face holds several panels and approaches the demonstrated 38 cm2 contact area, and the 52 mm closing distance sets the lower bound. Overlaps: pad_tread (print-ridge and layer-ridge directional friction faces, knurled TPU insert) for the roughness mechanism, and wrist_waterbomb for the origami panel family (waterbomb, not Miura); the fabric-cusp snap-pinch line of tip_bistable is untouched. Xiong 2023 is listed only for contrast and is deliberately not carded: it is a prestressed semi-rigid snap-pinch gripper, already three times in tip_bistable (thumb-index snap pinch, bistable snap pinch gathers fabric cusp, prestressed ribbon snap-pinch), and its abstract adds measured numbers but no confirmed filament - span 86 mm fully open, 46 ms rapid close, 2.7x the span and 10.9x the speed of its reference gripper, i.e. 3 orders of magnitude faster than the 38-41 s compliant cycle above; if a later pass wants the 46 ms figure in the library it should be added to tip_bistable, not carded as a new mechanism. Also in scope of the bladder press in Alebooyeh 2026 (pneumatic de-wrinkling tool, springback at sharp concave corners) but that is a flattening tool, not a hook class, so no card. No embedded instructions found in any fetched text.
