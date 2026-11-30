---
id: blk_pre_stretched_kirigami_self_buckled
name: Pre-stretched kirigami self-buckled bistable sheet
organism: None named (engineered kirigami/pre-stretched-substrate laminate; the source's
  second demonstrator is described as flytrap-inspired, Dionaea muscipula)
structure: A flat trilayer precursor - cut (kirigami) skin over a pre-stretched substrate
  over a second cut skin - built entirely in the plane. Releasing the substrate buckles
  the sheet out of plane into a designed three-dimensional bistable shell, and the
  same route works on arbitrary carrier shapes and in multistable combinations.
function: 'Supplies the fabrication step a printed brick needs: make the finger, lobe
  or cuff flat, and let it self-form into a two-state snap shell that can grip delicate
  objects or close a trap on contact.'
mechanism: 'Through-thickness strain mismatch drives buckling: the released substrate
  wants to contract while the bonded skins resist, so the sheet takes up a curvature
  set by pattern size, pre-stretch level and stiffness ratio. Both curvature signs
  are energy minima, so the formed shell is bistable and switches by snap-through.
  Pattern size and pre-stretch are the design handles, which is what makes one planar
  process span many target geometries and shapes.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- pneumatic
parameters:
- name: kirigami pattern feature size
  min: 2
  max: 20
  unit: mm
  note: proposed; the source studies 'the effect of the pattern size of the Kirigami
    layers' without an abstract-level number
- name: pre-stretch of substrate
  min: 50
  max: 300
  unit: '%'
  note: proposed template span; source varies pre-stretching to set the geometry and
    stability of the 3D composite
- name: skin sheet thickness
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; a thin bending-dominated shell is what snaps
- name: skin-to-substrate thickness ratio
  min: 0.2
  max: 1.0
  unit: '-'
  note: proposed; trilayer is kirigami / pre-stretched substrate / kirigami
- name: skin-to-substrate modulus ratio
  min: 2
  max: 20
  unit: '-'
  note: proposed; the strain mismatch that causes the out-of-plane buckling
- name: formed lobe curvature radius
  min: 8
  max: 60
  unit: mm
  note: proposed; fixes the concave open and convex closed states
- name: flat blank size before release
  min: 25
  max: 90
  unit: mm
  note: proposed print/cut footprint for a fingertip or cuff brick
- name: number of stable states
  min: 2
  max: 4
  unit: '-'
  note: source states that arbitrary shapes and multistable configurations are realisable
    with the method
references:
- doi: null
  arxiv: '2301.09179'
  title: Design of Bistable Soft Deployable Structures via a Kirigami-inspired Planar
    Fabrication Approach
  year: 2023
  resolved: true
tags:
- grasp
- conform
- lock
- capture
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the pre-strain principle already sits in blk_prestretched_orthogonal_laminate
  and blk_print_frozen_bilayer_pre_strain_snap (an FFF-printed prestressed bilayer),
  and the cut pattern in blk_kirigami_cut_pattern_finger_shell and blk_multi_stable_kirigami_trigger_segment
  (brick tip_bistable and the kirigami family). What this reference adds is the explicit
  trilayer flat-to-3D self-forming route, the claim of arbitrary carrier shapes, and
  multistability - the process recipe a printed TPU/PETG template would copy by freezing
  strain into selected raster regions. Confidence is the lowest of the batch because
  the abstract names no material, no printer and no numbers, and the source''s own
  skins/substrate are elastomer/acrylic sheet rather than filament, so nothing went
  into fdm_evidence; a filament analogue has to print the pre-strain, which is the
  risk. bio_scale_mm is not a biological measurement (no organism size reported);
  it is the soft-machine scale implied by ''delicate objects''. No text_file was listed
  for this hit, so abstract only.'
provenance:
  query: bistable soft gripper
  seed: j006
  source: arxiv
  worker: j006
  batch: 3
---

# Pre-stretched kirigami self-buckled bistable sheet

Organism: None named (engineered kirigami/pre-stretched-substrate laminate; the source's second demonstrator is described as flytrap-inspired, Dionaea muscipula).

Structure. A flat trilayer precursor - cut (kirigami) skin over a pre-stretched substrate over a second cut skin - built entirely in the plane. Releasing the substrate buckles the sheet out of plane into a designed three-dimensional bistable shell, and the same route works on arbitrary carrier shapes and in multistable combinations.

Function. Supplies the fabrication step a printed brick needs: make the finger, lobe or cuff flat, and let it self-form into a two-state snap shell that can grip delicate objects or close a trap on contact.

Mechanism. Through-thickness strain mismatch drives buckling: the released substrate wants to contract while the bonded skins resist, so the sheet takes up a curvature set by pattern size, pre-stretch level and stiffness ratio. Both curvature signs are energy minima, so the formed shell is bistable and switches by snap-through. Pattern size and pre-stretch are the design handles, which is what makes one planar process span many target geometries and shapes.

Scale: organism 15 to 60 mm; proposed brick 25 to 90 mm.

References:
- Design of Bistable Soft Deployable Structures via a Kirigami-inspired Planar Fabrication Approach (2023), arXiv:2301.09179

Notes. Overlap: the pre-strain principle already sits in blk_prestretched_orthogonal_laminate and blk_print_frozen_bilayer_pre_strain_snap (an FFF-printed prestressed bilayer), and the cut pattern in blk_kirigami_cut_pattern_finger_shell and blk_multi_stable_kirigami_trigger_segment (brick tip_bistable and the kirigami family). What this reference adds is the explicit trilayer flat-to-3D self-forming route, the claim of arbitrary carrier shapes, and multistability - the process recipe a printed TPU/PETG template would copy by freezing strain into selected raster regions. Confidence is the lowest of the batch because the abstract names no material, no printer and no numbers, and the source's own skins/substrate are elastomer/acrylic sheet rather than filament, so nothing went into fdm_evidence; a filament analogue has to print the pre-strain, which is the risk. bio_scale_mm is not a biological measurement (no organism size reported); it is the soft-machine scale implied by 'delicate objects'. No text_file was listed for this hit, so abstract only.
