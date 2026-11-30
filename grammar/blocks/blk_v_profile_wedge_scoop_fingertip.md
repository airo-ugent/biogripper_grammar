---
id: blk_v_profile_wedge_scoop_fingertip
name: V-profile wedge scoop fingertip
organism: None reported (engineered 135 deg V-profile wedge fingertips on a two-finger
  waste-collection gripper; the source claims no biological model)
structure: Two rigid fingers whose contact ends are shaped into a V-profile, so each
  tip presents a short inclined wedge instead of a flat or rounded pad. They are driven
  as a parallel jaw through a four-bar linkage with a 71.5 mm maximum opening.
function: The wedge edges plough under and around light, irregular waste such as bottles,
  cups and thin film rather than trying to pinch it, raking debris up off a surface;
  the source reports grasp success up to 80 percent on typical waste items.
mechanism: On approach the inclined faces convert forward motion into a lateral spreading
  force that parts the material and lets the tip slide beneath it, after which closing
  the jaws traps the object against the two flat flanks of the V. The four-bar keeps
  both V faces parallel and in surface contact through the stroke, so the wedge stays
  level with the substrate as it dives into a gap. The tip is rigid PLA, so the wedging
  load goes into the finger body rather than into compliance.
bio_scale_mm:
- 71.5
- 71.5
print_scale_mm:
- 25.0
- 71.5
fdm_evidence: []
other_print_evidence:
- Two-finger gripper structure with 135 deg V-profile fingertips, PLA, printed on
  a desktop 3D printer in about 10 h (the abstract names PLA and a desktop printer
  but never says filament or fused deposition), Habibi 2025
actuation:
- servo
- host_jaw
parameters:
- name: wedge apex angle
  min: 90
  max: 160
  unit: deg
  note: source builds 135 deg; a template could span a sharp rake to a near-flat scoop
- name: maximum jaw opening
  min: 40
  max: 71.5
  unit: mm
  note: 71.5 mm in the source, set by the four-bar geometry; sized for common cylindrical
    objects
- name: leading-edge land thickness
  min: 1.5
  max: 3
  unit: mm
  note: proposed, not reported; 2-3 perimeters of PLA keep a wedge edge from chipping
    while still entering under film
- name: contact face width
  min: null
  max: null
  unit: mm
  note: not dimensioned in the abstract I had access to
- name: structural load case
  min: 0.6
  max: 0.6
  unit: kg
  note: 'FEA load in the source: 12.75 MPa peak von Mises, safety factor 3.5, below
    PLA yield'
references:
- doi: 10.3390/robotics14070087
  arxiv: null
  title: Design and Experimental Validation of a 3D-Printed Two-Finger Gripper with
    a V-Shaped Profile for Lightweight Waste Collection
  year: 2025
  resolved: true
tags:
- reach
- grasp
- capture
- scrape
confidence: 0.9
status: verified
restricted: false
notes: 'OVERLAP: same wedge/scoop-under family as blk_human_fingertip_scoop_under_wedge,
  blk_crevice_wedging_tapered_probe_tip, blk_zero_gap_overlapping_mortise_fingertips
  and the tip_nail_scoop brick. What it adds that no bio brick has: an as-built wedge
  apex angle (135 deg), a rigid-PLA FEA load case for a wedging tip (12.75 MPa, SF
  3.5 at 0.6 kg) and a four-bar that holds the wedge level on entry. No organism in
  the source, so this is filed as engineering evidence for the scoop-under bricks
  rather than as new biology. Only the abstract was available (no text_file for this
  hit), so tip dimensions, print orientation and infill are unverified; the print
  therefore sits in other_print_evidence, not fdm_evidence, because the process is
  never named as filament. Source also notes the design fails on highly deformable
  thin films, which is exactly where a compliant TPU wedge might beat it.'
provenance:
  query: fingertip wedge insertion under object gripper printed
  seed: c020
  source: s2
  worker: c020
  batch: 2
---

# V-profile wedge scoop fingertip

Organism: None reported (engineered 135 deg V-profile wedge fingertips on a two-finger waste-collection gripper; the source claims no biological model).

Structure. Two rigid fingers whose contact ends are shaped into a V-profile, so each tip presents a short inclined wedge instead of a flat or rounded pad. They are driven as a parallel jaw through a four-bar linkage with a 71.5 mm maximum opening.

Function. The wedge edges plough under and around light, irregular waste such as bottles, cups and thin film rather than trying to pinch it, raking debris up off a surface; the source reports grasp success up to 80 percent on typical waste items.

Mechanism. On approach the inclined faces convert forward motion into a lateral spreading force that parts the material and lets the tip slide beneath it, after which closing the jaws traps the object against the two flat flanks of the V. The four-bar keeps both V faces parallel and in surface contact through the stroke, so the wedge stays level with the substrate as it dives into a gap. The tip is rigid PLA, so the wedging load goes into the finger body rather than into compliance.

Scale: organism 71.5 to 71.5 mm; proposed brick 25 to 71.5 mm.

Other print evidence (not FDM):
- Two-finger gripper structure with 135 deg V-profile fingertips, PLA, printed on a desktop 3D printer in about 10 h (the abstract names PLA and a desktop printer but never says filament or fused deposition), Habibi 2025

References:
- Design and Experimental Validation of a 3D-Printed Two-Finger Gripper with a V-Shaped Profile for Lightweight Waste Collection (2025), doi:10.3390/robotics14070087

Notes. OVERLAP: same wedge/scoop-under family as blk_human_fingertip_scoop_under_wedge, blk_crevice_wedging_tapered_probe_tip, blk_zero_gap_overlapping_mortise_fingertips and the tip_nail_scoop brick. What it adds that no bio brick has: an as-built wedge apex angle (135 deg), a rigid-PLA FEA load case for a wedging tip (12.75 MPa, SF 3.5 at 0.6 kg) and a four-bar that holds the wedge level on entry. No organism in the source, so this is filed as engineering evidence for the scoop-under bricks rather than as new biology. Only the abstract was available (no text_file for this hit), so tip dimensions, print orientation and infill are unverified; the print therefore sits in other_print_evidence, not fdm_evidence, because the process is never named as filament. Source also notes the design fails on highly deformable thin films, which is exactly where a compliant TPU wedge might beat it.
