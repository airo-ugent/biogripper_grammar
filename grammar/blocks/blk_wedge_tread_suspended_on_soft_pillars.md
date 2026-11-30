---
id: blk_wedge_tread_suspended_on_soft_pillars
name: Wedge tread suspended on soft pillars
organism: Gekkonidae (geckos); lamella-seta-spatula hierarchy of the toe pad
structure: 'A two-layer elastomer patch: a top face of directional microwedges that
  does the sticking, carried on an array of much taller, softer pillars that does
  the conforming. The layers are bonded with the pillars plunged into the uncured
  wedge layer, and the finished patch is a few millimetres across, a fraction of a
  millimetre in the surface features and about 2 mm in overall thickness.'
function: The hierarchy lets a small fingertip pad conform to curved and textured
  objects while still keeping a large real contact area, and it doubles as the deformable
  membrane of a vision-based tactile sensor that reports contact area, shear force
  and incipient slip at 24 Hz. Measured against the same wedge face on a solid backing,
  the two-layer structure gave about 1.5 times the normal adhesion and twice the contact
  area.
mechanism: Under shear preload the pillars buckle first and then bend along the sliding
  direction, which pulls the wedge face down flat onto the surface and grows the contact
  area as the shear displacement increases. Using different hardness for the two layers
  beats a single-hardness stack, mimicking the gecko's own arrangement in which each
  finer branch is effectively softer. Coloured dots stamped into the back of the wedge
  layer during its half-cured state carry a deformation image to a camera and polariser
  stack in the fingertip, so the adhesive itself is the sensor.
bio_scale_mm:
- 2.0
- 3.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'Hierarchical PDMS patch: pillar layer cast in a laser-cut mould and microwedge
  layer cast in a separate wedge mould then co-cured, with dot markers stamped by
  a 10x10 pin array, Pang et al. 2022'
- Sensor module inner diffuser and housing printed in white resin (SLA-type), adhesive
  patch bonded to an acrylic plate with Sil-Poxy, Pang et al. 2022
actuation:
- host_jaw
- servo
- passive
parameters:
- name: face_layer_shore_hardness
  min: 30
  max: 30
  unit: Shore A
  note: Mold Star 30 for the microwedge face, chosen for its balance of surface energy
    and compliance
- name: pillar_layer_shore_hardness
  min: 16
  max: 40
  unit: Shore A
  note: Mold Star 16A to Sorta Clear 40A tested; similar shear adhesion but the 40A
    won on normal adhesion, so make the suspension softer than the face
- name: pillar_diameter
  min: 300
  max: 300
  unit: um
  note: laser-mould hole diameter; the extracted text dropped the unit glyph, um inferred
    from the stated 500 um scale bar in Fig. 3(c)
- name: pillar_pitch
  min: 600
  max: 600
  unit: um
  note: centre-to-centre spacing; unit inferred as above. Contact splitting is the
    mechanism, so a printed analogue needs many pillars across the pad
- name: pillar_height
  min: 2
  max: 2
  unit: mm
  note: mould hole depth, i.e. the suspension thickness; this is the one dimension
    already in FDM range
- name: wedge_height
  min: 100
  max: 100
  unit: um
  note: microwedge mould depth; far below FDM resolution, so a printed tread must
    scale it up by an order of magnitude and will lose the van der Waals component
- name: wedge_tip_angle
  min: 25.5
  max: 25.5
  unit: deg
  note: directional wedge tip angle; printable as a coarse ramp in TPU
- name: fingertip_pitch_angle
  min: 30
  max: 30
  unit: deg
  note: predecessor gripper (arXiv 2105.00680, abstract only) held a maximum payload
    of 8 N at this low fingertip pitch angle, a usable figure for the engage-angle
    budget of a wedge face
references:
- doi: null
  arxiv: '2204.10082'
  title: 'Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile
    Sensor'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2105.00680'
  title: 'Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor'
  year: 2021
  resolved: true
- doi: null
  arxiv: '2409.05928'
  title: Machine Learning Based Optimal Design of Fibrillar Adhesives
  year: 2024
  resolved: true
- doi: null
  arxiv: '2506.20745'
  title: Pull-off strength of mushroom-shaped fibrils adhered to rigid substrates
  year: 2025
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: this is essentially the same claim as blk_two_scale_hardness_graded_gecko_adhesion
  (two-scale hardness-graded gecko pad) and it also overlaps blk_gecko_directional_micro_wedge_traction
  and blk_gecko_setal_fibrillar_array; what it adds is the geometric numbers above
  and the FDM upscaling argument. It also overlaps blk_contact_area_reading_adhesive_fingertip
  on the sensing half - the reading is the same trick (patterned deformable membrane
  plus camera), so only the tread geometry is worth keeping here. LOW CONFIDENCE EXPLICITLY:
  the sticking features are 100-600 um, which an FDM nozzle cannot resolve; what is
  printable is the 2 mm suspension layer (a TPU pillar or lattice layer) under a coarser
  directional ramp face, and at that scale adhesion becomes conformal and frictional
  rather than van der Waals, so I would expect a large loss in normal adhesion. Two
  abstract-only references are cited as design rules for that printed analogue: 2409.05928
  optimises the spatial distribution of fibril compliance across an array so that
  all contacts share the load equally (an infill-graded or diameter-graded TPU array
  is the direct FDM equivalent, compare blk_infill_graded_tpu_friction_face), and
  2506.20745 finds that a wide thin cap lowers the stress concentration and moves
  debonding to the centre but that detachment is unstable under load control, which
  argues for driving such a pad in displacement, not force. bio_scale_mm [2, 3] is
  the source''s own patch size, not a gecko measurement - the paper describes the
  gecko hierarchy qualitatively and gives no pad dimensions. print_scale_mm 25-60
  mm is a replaceable fingertip tread patch on a cobot finger, chosen so the pad is
  large enough to host tens of printable 2-4 mm pillars.'
provenance:
  query: gecko-inspired adhesive
  seed: g002
  source: arxiv
  worker: g002
  batch: 3
---

# Wedge tread suspended on soft pillars

Organism: Gekkonidae (geckos); lamella-seta-spatula hierarchy of the toe pad.

Structure. A two-layer elastomer patch: a top face of directional microwedges that does the sticking, carried on an array of much taller, softer pillars that does the conforming. The layers are bonded with the pillars plunged into the uncured wedge layer, and the finished patch is a few millimetres across, a fraction of a millimetre in the surface features and about 2 mm in overall thickness.

Function. The hierarchy lets a small fingertip pad conform to curved and textured objects while still keeping a large real contact area, and it doubles as the deformable membrane of a vision-based tactile sensor that reports contact area, shear force and incipient slip at 24 Hz. Measured against the same wedge face on a solid backing, the two-layer structure gave about 1.5 times the normal adhesion and twice the contact area.

Mechanism. Under shear preload the pillars buckle first and then bend along the sliding direction, which pulls the wedge face down flat onto the surface and grows the contact area as the shear displacement increases. Using different hardness for the two layers beats a single-hardness stack, mimicking the gecko's own arrangement in which each finer branch is effectively softer. Coloured dots stamped into the back of the wedge layer during its half-cured state carry a deformation image to a camera and polariser stack in the fingertip, so the adhesive itself is the sensor.

Scale: organism 2 to 3 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Hierarchical PDMS patch: pillar layer cast in a laser-cut mould and microwedge layer cast in a separate wedge mould then co-cured, with dot markers stamped by a 10x10 pin array, Pang et al. 2022
- Sensor module inner diffuser and housing printed in white resin (SLA-type), adhesive patch bonded to an acrylic plate with Sil-Poxy, Pang et al. 2022

References:
- Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile Sensor (2022), arXiv:2204.10082
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), arXiv:2105.00680
- Machine Learning Based Optimal Design of Fibrillar Adhesives (2024), arXiv:2409.05928
- Pull-off strength of mushroom-shaped fibrils adhered to rigid substrates (2025), arXiv:2506.20745

Notes. OVERLAP: this is essentially the same claim as blk_two_scale_hardness_graded_gecko_adhesion (two-scale hardness-graded gecko pad) and it also overlaps blk_gecko_directional_micro_wedge_traction and blk_gecko_setal_fibrillar_array; what it adds is the geometric numbers above and the FDM upscaling argument. It also overlaps blk_contact_area_reading_adhesive_fingertip on the sensing half - the reading is the same trick (patterned deformable membrane plus camera), so only the tread geometry is worth keeping here. LOW CONFIDENCE EXPLICITLY: the sticking features are 100-600 um, which an FDM nozzle cannot resolve; what is printable is the 2 mm suspension layer (a TPU pillar or lattice layer) under a coarser directional ramp face, and at that scale adhesion becomes conformal and frictional rather than van der Waals, so I would expect a large loss in normal adhesion. Two abstract-only references are cited as design rules for that printed analogue: 2409.05928 optimises the spatial distribution of fibril compliance across an array so that all contacts share the load equally (an infill-graded or diameter-graded TPU array is the direct FDM equivalent, compare blk_infill_graded_tpu_friction_face), and 2506.20745 finds that a wide thin cap lowers the stress concentration and moves debonding to the centre but that detachment is unstable under load control, which argues for driving such a pad in displacement, not force. bio_scale_mm [2, 3] is the source's own patch size, not a gecko measurement - the paper describes the gecko hierarchy qualitatively and gives no pad dimensions. print_scale_mm 25-60 mm is a replaceable fingertip tread patch on a cobot finger, chosen so the pad is large enough to host tens of printable 2-4 mm pillars.
