---
id: blk_bird_of_paradise_hinge_less_lamella
name: Bird-of-paradise hinge-less lamella perch
organism: Strelitzia reginae (bird-of-paradise flower), the horizontal perch of the
  inflorescence that a feeding bird stands on
structure: Two elastic tapering lamellae run along a stiff central backbone and form
  the perch; there is no joint anywhere - lamellae, backbone and stalk are one continuous
  elastic system.
function: A bird pushing down off-axis makes the perch rotate about the stalk axis
  and yield smoothly, keeping the reproductive parts aligned without any hinge to
  wear out.
mechanism: 'Rotation comes from torsional buckling plus bending of the two lamellae:
  an off-axis push on the backbone stores elastic strain in the lamellae and releases
  it as twist about the stalk. The flectofin demonstrator copies this with two FRP
  lamellae clamped to a stiff backbone, reaching 90 degrees of bending when the backbone
  is pushed. Its near-homogeneous stiffness concentrates stress at the lamella roots
  and demands high actuation force, the reported cause of its limited fatigue life.'
bio_scale_mm:
- 90.0
- 160.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- host_jaw
- passive
parameters:
- name: lamella_length_mm
  min: 40
  max: 90
  unit: mm
  note: scaled from the source element of 500 x 300 mm; keep the 5:3 length-to-width
    ratio
- name: lamella_pair_spacing_mm
  min: 12
  max: 35
  unit: mm
  note: proposed; sets twist compliance, not reported
- name: root_wall_mm
  min: 1.2
  max: 4
  unit: mm
  note: thicken the root, the reported stress-concentration site
- name: wall_taper_ratio
  min: 0.3
  max: 1
  unit: ratio
  note: tip wall over root wall; graded stiffness is the fix the source lineage pursues
- name: hinge_zone_width_mm
  min: 8
  max: 18
  unit: mm
  note: 'source: bending angle increases with hinge width (100 mm hinge on a 500 mm
    panel, ratio 0.2)'
- name: target_rotation_deg
  min: 45
  max: 90
  unit: deg
  note: source demonstrator bends up to 90 degrees
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.3390/biomimetics6030049
  arxiv: null
  title: 'Biomimetics and Education in Europe: Challenges, Opportunities, and Variety'
  year: 2021
  resolved: true
tags:
- reach
- conform
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'No print of any process in the sources (hand-laid FRP lamellae), so both evidence
  lists are empty and the card carries a printable design rule only. No source reports
  the biological perch size; 90-160 mm is my own estimate for a Strelitzia spathe
  with flowers, and print_scale_mm keeps the source panel aspect 5:3 and its hinge-width
  ratio 0.2 at fingertip-module size. Values quoted from doi 10.3390/biomimetics6030043:
  up to 90 degrees of bending by pushing the backbone; test element 50 cm x 30 cm;
  hinge width 10 cm; clamp offset 2 cm; GFRP ET222 E 16,628.61 MPa with tensile 546.50
  MPa, elastomer HHZ99 E 15.98 MPa, TPU film E 126.43 MPa, Poisson 0.20/0.30/0.35;
  bending angle rises with hinge width and falls with material stiffness and is unaffected
  by flap stiffness; maximal actuation pressure capped by interlaminar adhesion (value
  beyond the 20k-char excerpt). No snap force, snap time, energy barrier, brushing
  force, peel or shear on fabric or foam, adhesion pressure or friction coefficient
  appears anywhere in this seed. Overlap: competes with flexure and wrist_cross_flexure
  and could substitute for dxl_wrist as a rotator, but unlike those it has no hinge
  line at all, so there is no thin flexure throat to fatigue. doi 10.3390/biomimetics6030049
  supplies only the hinge-less and torsional-buckling statement about the perch, no
  prints and no measurements.'
provenance:
  query: Flectofin Strelitzia hinge-less
  seed: c003
  source: openalex
  worker: c003
  batch: 4
---

# Bird-of-paradise hinge-less lamella perch

Organism: Strelitzia reginae (bird-of-paradise flower), the horizontal perch of the inflorescence that a feeding bird stands on.

Structure. Two elastic tapering lamellae run along a stiff central backbone and form the perch; there is no joint anywhere - lamellae, backbone and stalk are one continuous elastic system.

Function. A bird pushing down off-axis makes the perch rotate about the stalk axis and yield smoothly, keeping the reproductive parts aligned without any hinge to wear out.

Mechanism. Rotation comes from torsional buckling plus bending of the two lamellae: an off-axis push on the backbone stores elastic strain in the lamellae and releases it as twist about the stalk. The flectofin demonstrator copies this with two FRP lamellae clamped to a stiff backbone, reaching 90 degrees of bending when the backbone is pushed. Its near-homogeneous stiffness concentrates stress at the lamella roots and demands high actuation force, the reported cause of its limited fatigue life.

Scale: organism 90 to 160 mm; proposed brick 40 to 90 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- Biomimetics and Education in Europe: Challenges, Opportunities, and Variety (2021), doi:10.3390/biomimetics6030049

Notes. No print of any process in the sources (hand-laid FRP lamellae), so both evidence lists are empty and the card carries a printable design rule only. No source reports the biological perch size; 90-160 mm is my own estimate for a Strelitzia spathe with flowers, and print_scale_mm keeps the source panel aspect 5:3 and its hinge-width ratio 0.2 at fingertip-module size. Values quoted from doi 10.3390/biomimetics6030043: up to 90 degrees of bending by pushing the backbone; test element 50 cm x 30 cm; hinge width 10 cm; clamp offset 2 cm; GFRP ET222 E 16,628.61 MPa with tensile 546.50 MPa, elastomer HHZ99 E 15.98 MPa, TPU film E 126.43 MPa, Poisson 0.20/0.30/0.35; bending angle rises with hinge width and falls with material stiffness and is unaffected by flap stiffness; maximal actuation pressure capped by interlaminar adhesion (value beyond the 20k-char excerpt). No snap force, snap time, energy barrier, brushing force, peel or shear on fabric or foam, adhesion pressure or friction coefficient appears anywhere in this seed. Overlap: competes with flexure and wrist_cross_flexure and could substitute for dxl_wrist as a rotator, but unlike those it has no hinge line at all, so there is no thin flexure throat to fatigue. doi 10.3390/biomimetics6030049 supplies only the hinge-less and torsional-buckling statement about the perch, no prints and no measurements.
