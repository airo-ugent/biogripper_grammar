---
id: blk_membrane_enclosed_flexure_hinge_finger
name: Membrane-enclosed flexure hinge finger
organism: Homo sapiens (digit hinge joint under continuous skin; the hinge form itself
  is engineered)
structure: Phalanges joined inside one continuous printed body, each hinge being thin
  flexure necks bridged and sealed by a printed membrane skin. Palm, fingers and thumb
  come off the printer as a single soft part with no screws, pins or bosses.
function: Flexes the finger along defined hinge lines while keeping the joint interior
  sealed against dirt and moisture, so one cable pull from the forearm closes the
  digit with nothing to assemble or misalign.
mechanism: Bending concentrates in the thin necks because they are the only compliant
  material at the joint, leaving each segment effectively rigid. The enclosing membrane
  keeps the necks located and adds a small elastic restoring moment that re-extends
  the finger when the cable slackens. Enclosed voids sized by the slicer infill remove
  mass without opening the shell.
bio_scale_mm:
- 106.0
- 196.0
print_scale_mm:
- 80.0
- 180.0
fdm_evidence:
- Monolithic hand with membrane-enclosed flexure finger joints, TPU90 Shore 90A, FDM
  on a FlashForge Guider II, Mohammadi 2020
other_print_evidence:
- Monolithic flexible TPU hand that flexes at its joints and needs no assembly, coiled-SMA
  actuated, additive process not stated, Deng and Tadesse 2020
actuation:
- tendon
- passive
- sma
- other
parameters:
- name: hand envelope length
  min: 100
  max: 196
  unit: mm
  note: design bound is the average male hand length 196 plus or minus 9 mm reported
    in Mohammadi 2020
- name: hand envelope breadth
  min: 97
  max: 115
  unit: mm
  note: average male hand breadth 106 plus or minus 9 mm, the ceiling the printed
    hand must stay under
- name: flexure neck thickness
  min: null
  max: null
  unit: mm
  note: neck is thin relative to the segment it hinges; the value lies beyond the
    20k-character extract
- name: slicer infill percentage
  min: null
  max: null
  unit: percent
  note: used to size the enclosed hollow spaces instead of moulding a cavity; no number
    in the extract
- name: printed elastomer hardness
  min: 90
  max: 90
  unit: Shore A
  note: TPU90; soft enough to hinge, tough enough for 45000 cycles
- name: printed hand mass
  min: 250
  max: 400
  unit: g
  note: the print achieved 253 g and the target was to undercut the roughly 400 g
    human hand
- name: power grip force
  min: 21.5
  max: 68
  unit: N
  note: measured 21.5 N; the same paper quotes 45 N and 68 N as daily-living requirements
- name: demonstrated cycle life
  min: 45000
  max: 45000
  unit: cycles
  note: minimum grasping cycles while keeping original function
references:
- doi: 10.1371/journal.pone.0232766
  arxiv: null
  title: A practical 3D-printed soft robotic prosthetic hand with multi-articulating
    capabilities
  year: 2020
  resolved: true
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.9
status: verified
restricted: false
notes: 'Overlap: repeats the mechanism of blk_monolithic_compliant_jointed_soft_finger,
  blk_self_sensing_monolithic_flexure_finger and the flexure brick, and the sealed-membrane
  hinge already in blk_arthropod_arthrodial_membrane_hinge and blk_crustacean_arthrodial_membrane_webbing.
  New content: this is the only hit in the seed that names the process outright (FDM,
  TPU90 Shore 90A, FlashForge Guider II, whole hand in a single print), plus a 45000-cycle
  life, 21.5 N power grip and the trick of sizing enclosed voids with slicer infill
  rather than a moulded cavity. Design files are open (GitHub MelbourneUniHRL/X-Limb),
  so the geometry is checkable. Deng and Tadesse 2020 is cited for the same jointless-flex-at-the-hinge
  logic in TPU but its abstract never names the process, so it sits in other_print_evidence.
  Only the first 20000 characters of full text were available, so neck and membrane
  thicknesses are missing; the 1.3 s whole-hand flexion time is mentioned in the extract
  but kept out of parameters because it is a performance figure. bio_scale_mm is the
  source''s own reported hand envelope, not a phalanx measurement. Fetched text carried
  no embedded instructions.'
provenance:
  query: Dynamixel wrist joint 3D printed end effector
  seed: v047
  source: openalex
  worker: v047
  batch: 2
---

# Membrane-enclosed flexure hinge finger

Organism: Homo sapiens (digit hinge joint under continuous skin; the hinge form itself is engineered).

Structure. Phalanges joined inside one continuous printed body, each hinge being thin flexure necks bridged and sealed by a printed membrane skin. Palm, fingers and thumb come off the printer as a single soft part with no screws, pins or bosses.

Function. Flexes the finger along defined hinge lines while keeping the joint interior sealed against dirt and moisture, so one cable pull from the forearm closes the digit with nothing to assemble or misalign.

Mechanism. Bending concentrates in the thin necks because they are the only compliant material at the joint, leaving each segment effectively rigid. The enclosing membrane keeps the necks located and adds a small elastic restoring moment that re-extends the finger when the cable slackens. Enclosed voids sized by the slicer infill remove mass without opening the shell.

Scale: organism 106 to 196 mm; proposed brick 80 to 180 mm.

FDM evidence:
- Monolithic hand with membrane-enclosed flexure finger joints, TPU90 Shore 90A, FDM on a FlashForge Guider II, Mohammadi 2020

Other print evidence (not FDM):
- Monolithic flexible TPU hand that flexes at its joints and needs no assembly, coiled-SMA actuated, additive process not stated, Deng and Tadesse 2020

References:
- A practical 3D-printed soft robotic prosthetic hand with multi-articulating capabilities (2020), doi:10.1371/journal.pone.0232766
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006

Notes. Overlap: repeats the mechanism of blk_monolithic_compliant_jointed_soft_finger, blk_self_sensing_monolithic_flexure_finger and the flexure brick, and the sealed-membrane hinge already in blk_arthropod_arthrodial_membrane_hinge and blk_crustacean_arthrodial_membrane_webbing. New content: this is the only hit in the seed that names the process outright (FDM, TPU90 Shore 90A, FlashForge Guider II, whole hand in a single print), plus a 45000-cycle life, 21.5 N power grip and the trick of sizing enclosed voids with slicer infill rather than a moulded cavity. Design files are open (GitHub MelbourneUniHRL/X-Limb), so the geometry is checkable. Deng and Tadesse 2020 is cited for the same jointless-flex-at-the-hinge logic in TPU but its abstract never names the process, so it sits in other_print_evidence. Only the first 20000 characters of full text were available, so neck and membrane thicknesses are missing; the 1.3 s whole-hand flexion time is mentioned in the extract but kept out of parameters because it is a performance figure. bio_scale_mm is the source's own reported hand envelope, not a phalanx measurement. Fetched text carried no embedded instructions.
