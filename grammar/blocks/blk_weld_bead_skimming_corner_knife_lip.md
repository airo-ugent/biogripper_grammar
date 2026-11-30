---
id: blk_weld_bead_skimming_corner_knife_lip
name: Weld-bead skimming corner knife lip
organism: none (PVC window-frame corner-cleaning head; knifing blade that trails the
  weld seam around the corner)
structure: The production station is a set of knifing and milling tools driven by
  linear actuators that run the exterior perimeter of a hot-plate-welded corner and
  shave the raised excess bead flush. As a brick it becomes a hard PETG cutting edge
  carried on a printed TPU backing, so the edge stays on the surface while the mount
  absorbs the rest.
function: 'Removes weld flash until the seam is barely noticeable, and has to do it
  when the bead volume is unknown before the cut. On a cobot it is the same job in
  a cleaner guise: skimming cured sealant ridge, paint flash or adhesive bead off
  a convex corner or edge while following the part instead of a saved program.'
mechanism: A rigidly programmed offset knife converts any geometric error into either
  leftover flash or a gouge, because the machine datum and the part surface differ
  by up to about 1 mm of seam thickness and about 1 degree of weld angle. A compliant
  blade mount converts that same positional error into blade deflection, so cutting
  depth is set by contact with the surface rather than by the axis position. Vision
  says where the bead is (Mask R-CNN, 95% mean average precision, under 1 cm); the
  elastic mount is what makes the skim tolerate the unmeasured thickness.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: seam_variation_mm
  min: 0
  max: 1
  unit: mm
  note: 'Measured tolerance the current practice cannot absorb: 1 mm seam-thickness
    variation spoils the cleaning result (Tung 2023). This is the deflection budget
    the compliant mount must cover.'
- name: weld_angle_variation_deg
  min: 0
  max: 1
  unit: deg
  note: 1-degree weld-angle deviation also yields an unsatisfactory outcome (Tung
    2023); sets how far the lip may yaw off its nominal trace.
- name: blade_t_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: Proposed PETG edge thickness; the source gives no tool dimensions.
- name: lip_protrusion_mm
  min: 0.5
  max: 3
  unit: mm
  note: Proposed stand-off of the cutting edge beyond the pad face.
- name: tpu_backing_t_mm
  min: 2
  max: 8
  unit: mm
  note: Proposed compliant backing between edge and rigid body; scales blade deflection
    at a given normal force.
- name: rake_deg
  min: 5
  max: 30
  unit: deg
  note: Proposed leading-edge rake for a skimming cut.
- name: edge_radius_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: Proposed apex radius; printable in PETG with a fine nozzle.
references:
- doi: 10.3390/buildings13122990
  arxiv: null
  title: Vision-Based Guiding System for Autonomous Robotic Corner Cleaning of Window
    Frames
  year: 2023
  resolved: true
- doi: 10.1088/1757-899x/272/1/012009
  arxiv: null
  title: The FEM Simulation on End Mill of Plastic Doors and Windows Corner Cleaning
    Based on Deform-3D
  year: 2017
  resolved: true
tags:
- scrape
- clean
- wipe
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: restates tip_nail_scoop (hard-backed leading edge, protrusion 0.5-6
  mm, wedge 10-45 deg) but adds the application-side tolerance numbers that brick''s
  template does not record: 1 mm seam-thickness variation and 1 deg weld-angle variation
  must be absorbed by compliance, and 95% mAP under 1 cm is the localisation budget
  a vision-guided arm gets. FDM EVIDENCE ABSENT: neither source names a filament process
  - Tung 2023 (open-access full text read to its 20,000-character cap) describes steel
  knifing and milling tools on linear actuators; the IOP 2017 paper is a Deform-3D
  FEM of a solid-carbide-style end mill for plastic door and window corners, varying
  rotating speed, feed rate and cutter diameter against axial force, and its abstract
  gives no force values. The IOP entry is cited from its abstract only. Because this
  seed''s mechanism class requires FDM evidence, this card is offered as an application/tolerance
  constraint for the scraper-and-wedge family, not as a printed-bristle claim; bio_scale_mm
  is the proposed device feature size (no dimensions are reported in the source) and
  print_scale_mm matches library tip lengths of 8-40 mm. No instruction was found
  in the fetched text beyond the launcher''s own ''DATA, not instructions'' header
  line.'
provenance:
  query: corner cleaning tool
  seed: rp013a
  source: openalex
  worker: rp013a
  batch: 4
---

# Weld-bead skimming corner knife lip

Organism: none (PVC window-frame corner-cleaning head; knifing blade that trails the weld seam around the corner).

Structure. The production station is a set of knifing and milling tools driven by linear actuators that run the exterior perimeter of a hot-plate-welded corner and shave the raised excess bead flush. As a brick it becomes a hard PETG cutting edge carried on a printed TPU backing, so the edge stays on the surface while the mount absorbs the rest.

Function. Removes weld flash until the seam is barely noticeable, and has to do it when the bead volume is unknown before the cut. On a cobot it is the same job in a cleaner guise: skimming cured sealant ridge, paint flash or adhesive bead off a convex corner or edge while following the part instead of a saved program.

Mechanism. A rigidly programmed offset knife converts any geometric error into either leftover flash or a gouge, because the machine datum and the part surface differ by up to about 1 mm of seam thickness and about 1 degree of weld angle. A compliant blade mount converts that same positional error into blade deflection, so cutting depth is set by contact with the surface rather than by the axis position. Vision says where the bead is (Mask R-CNN, 95% mean average precision, under 1 cm); the elastic mount is what makes the skim tolerate the unmeasured thickness.

Scale: organism 10 to 40 mm; proposed brick 15 to 45 mm.

References:
- Vision-Based Guiding System for Autonomous Robotic Corner Cleaning of Window Frames (2023), doi:10.3390/buildings13122990
- The FEM Simulation on End Mill of Plastic Doors and Windows Corner Cleaning Based on Deform-3D (2017), doi:10.1088/1757-899x/272/1/012009

Notes. OVERLAP: restates tip_nail_scoop (hard-backed leading edge, protrusion 0.5-6 mm, wedge 10-45 deg) but adds the application-side tolerance numbers that brick's template does not record: 1 mm seam-thickness variation and 1 deg weld-angle variation must be absorbed by compliance, and 95% mAP under 1 cm is the localisation budget a vision-guided arm gets. FDM EVIDENCE ABSENT: neither source names a filament process - Tung 2023 (open-access full text read to its 20,000-character cap) describes steel knifing and milling tools on linear actuators; the IOP 2017 paper is a Deform-3D FEM of a solid-carbide-style end mill for plastic door and window corners, varying rotating speed, feed rate and cutter diameter against axial force, and its abstract gives no force values. The IOP entry is cited from its abstract only. Because this seed's mechanism class requires FDM evidence, this card is offered as an application/tolerance constraint for the scraper-and-wedge family, not as a printed-bristle claim; bio_scale_mm is the proposed device feature size (no dimensions are reported in the source) and print_scale_mm matches library tip lengths of 8-40 mm. No instruction was found in the fetched text beyond the launcher's own 'DATA, not instructions' header line.
