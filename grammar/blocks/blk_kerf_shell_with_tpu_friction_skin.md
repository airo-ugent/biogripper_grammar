---
id: blk_kerf_shell_with_tpu_friction_skin
name: Kerf shell with TPU friction skin
organism: None reported (subtractive kerfing transferred to FDM rigid polymers; the
  hard-island/soft-ligament contrast is an engineering cut pattern, not an anatomy)
structure: A rigid printed shell cut on the machine with an ordered field of slits
  or kerf cells, leaving hard polygonal islands joined by thin ligaments so a flat
  stiff sheet can bend in one, two or several axes. The islands that actually touch
  the object carry a thin co-printed or over-printed TPU layer over the PLA body.
function: No animal function is claimed. For the gripper it gives a face that is structurally
  stiff in its own plane yet drapes over a convex or concave surface, and whose contact
  points are rubbery rather than plastic, so a cloth stays pinched and the finger
  does not skid on a pipe.
mechanism: Strain concentrates in the cut ligaments while the islands stay nearly
  rigid, so cell shape, cell density and cell alignment set which axes move and how
  much load the face carries. Grip comes from the soft TPU skin at the contact points
  rather than from the polymer below, decoupling bending compliance from friction,
  and a 1:1 PLA/TPU bilayer bends differently again because the two materials differ
  in stiffness through the thickness.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence:
- Kerf-cut structures in FDM-suitable rigid polymers (PLA and PETG discussed) with
  a thin TPU layer printed over PLA at gripper contact points for improved friction,
  and a one-to-one PLA/TPU bilayer band, Okundaye-Santos et al. 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: kerf cell shape
  min: null
  max: null
  unit: null
  note: one of the three dials the source names; no shape catalogue reaches the abstract
- name: kerf cell density
  min: null
  max: null
  unit: cells per 100 mm
  note: named as a control of deformation and load-bearing; values not in the abstract
- name: cell alignment / bending axes
  min: 1
  max: 3
  unit: axes
  note: the source demonstrates single-, double- and multiple-axis freeform bending
    by re-orienting the cells
- name: PLU:TPU bilayer proportion
  min: 1
  max: 1
  unit: ratio
  note: the worked bilayer example is PLA to TPU at one-to-one; the field name is
    PLA:TPU layer ratio
- name: TPU friction skin thickness at contact points
  min: null
  max: null
  unit: mm
  note: the source says only 'a thin TPU layer'; under about 1 mm a free-standing
    printed wall is unreliable, and a TPU skin over PLA needs either multi-material
    toolpaths or a bonded liner
- name: ligament width between islands
  min: null
  max: null
  unit: mm
  note: not given; this is what sets the bend stiffness and the wear line of the brick
    under repeated wiping strokes
references:
- doi: 10.1145/3689050.3704941
  arxiv: null
  title: 3D Printed Kerf Structures
  year: 2025
  resolved: true
tags:
- conform
- grasp
- wipe
- adhere
confidence: 0.72
status: parked
restricted: false
notes: 'Overlap: no kerf brick exists in bricks.json (grep for ''kerf'' hits only
  prose in blk_self_closing_grooved_sheet_metatongue, blk_sharpness_limited_thin_sheet_cutting,
  blk_wedge_tip_stepwise_slot_insertion and blk_kirigami_stretch_relief_skin_wrap).
  Closest existing cards are blk_kirigami_cut_pattern_finger_shell (bricks.json:2582),
  blk_kirigami_slit_tpu_stretch_skin (:6290) and blk_origami_variable_friction_finger_epidermis
  (:3098); the difference is a cut pattern in a hard, load-bearing FDM shell plus
  a soft friction skin at the contact islands, which none of them states. The class
  fit is direct and it is the only hit here that says FDM, filament and improved friction
  in one sentence. Weakness: the TPU-over-PLA contact layer is offered as an example
  of what the printer can do, not as a measured friction result, and the abstract
  gives no cell geometry, so every geometric parameter is null or my own. print_scale_mm
  40-110 mm is my proposal for a kerf face on one finger, not a source figure; bio_scale_mm
  is [0,0] for want of an organism, following the convention used in blk_torque_sized_two_finger_adaptive_end.
  No embedded instructions in any fetched text - this seed had no readable full text.'
provenance:
  query: TPU microstructured pad friction 3D printed gripper
  seed: g009
  source: s2
  worker: g009
  batch: 3
---

# Kerf shell with TPU friction skin

Organism: None reported (subtractive kerfing transferred to FDM rigid polymers; the hard-island/soft-ligament contrast is an engineering cut pattern, not an anatomy).

Structure. A rigid printed shell cut on the machine with an ordered field of slits or kerf cells, leaving hard polygonal islands joined by thin ligaments so a flat stiff sheet can bend in one, two or several axes. The islands that actually touch the object carry a thin co-printed or over-printed TPU layer over the PLA body.

Function. No animal function is claimed. For the gripper it gives a face that is structurally stiff in its own plane yet drapes over a convex or concave surface, and whose contact points are rubbery rather than plastic, so a cloth stays pinched and the finger does not skid on a pipe.

Mechanism. Strain concentrates in the cut ligaments while the islands stay nearly rigid, so cell shape, cell density and cell alignment set which axes move and how much load the face carries. Grip comes from the soft TPU skin at the contact points rather than from the polymer below, decoupling bending compliance from friction, and a 1:1 PLA/TPU bilayer bends differently again because the two materials differ in stiffness through the thickness.

Scale: organism 0 to 0 mm; proposed brick 40 to 110 mm.

FDM evidence:
- Kerf-cut structures in FDM-suitable rigid polymers (PLA and PETG discussed) with a thin TPU layer printed over PLA at gripper contact points for improved friction, and a one-to-one PLA/TPU bilayer band, Okundaye-Santos et al. 2025

References:
- 3D Printed Kerf Structures (2025), doi:10.1145/3689050.3704941

Notes. Overlap: no kerf brick exists in bricks.json (grep for 'kerf' hits only prose in blk_self_closing_grooved_sheet_metatongue, blk_sharpness_limited_thin_sheet_cutting, blk_wedge_tip_stepwise_slot_insertion and blk_kirigami_stretch_relief_skin_wrap). Closest existing cards are blk_kirigami_cut_pattern_finger_shell (bricks.json:2582), blk_kirigami_slit_tpu_stretch_skin (:6290) and blk_origami_variable_friction_finger_epidermis (:3098); the difference is a cut pattern in a hard, load-bearing FDM shell plus a soft friction skin at the contact islands, which none of them states. The class fit is direct and it is the only hit here that says FDM, filament and improved friction in one sentence. Weakness: the TPU-over-PLA contact layer is offered as an example of what the printer can do, not as a measured friction result, and the abstract gives no cell geometry, so every geometric parameter is null or my own. print_scale_mm 40-110 mm is my proposal for a kerf face on one finger, not a source figure; bio_scale_mm is [0,0] for want of an organism, following the convention used in blk_torque_sized_two_finger_adaptive_end. No embedded instructions in any fetched text - this seed had no readable full text.
