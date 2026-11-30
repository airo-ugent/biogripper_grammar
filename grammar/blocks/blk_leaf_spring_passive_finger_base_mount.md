---
id: blk_leaf_spring_passive_finger_base_mount
name: Leaf-spring passive finger-base mount
organism: Homo sapiens (mobile fourth and fifth metacarpal of the palm)
structure: 'In the human palm the two inner metacarpals flex on the fixed carpal frame
  so the arch cups around a large object, with ligaments returning it. Ryu''s prosthesis
  puts the idea at the finger base: the mounting part is a plate carried on leaf springs
  with 2 passive DoF, and each finger module above it is a 4-DoF chain whose extra
  3 DoF come from linear and torsional springs rather than actuators.'
function: Cupping lets the hand span objects larger than its static width and keeps
  contact stress even across the grip. In the prosthesis the same 2-DoF plate absorbs
  push-back from irregular objects and lets the finger array be positioned against
  the patient's residual palm by changing the length of the vertical frame that carries
  the actuators.
mechanism: Leaf springs carry the joint load and define the restoring moment with
  no bearings at the mount, so compliance is set by beam geometry. Torsional springs
  at the four fingers give passive abduction and adduction, and linear springs in
  the middle and proximal phalanges let those joints rotate a further 25 degrees past
  the coupled range once a finger meets an object, which is the self-adaptive grasp.
  One actuated DoF per finger therefore drives a whole passive elastic network.
bio_scale_mm:
- 70.0
- 92.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence:
- All frames of the prosthetic hand printed in nylon by multi-jet-fusion except bearings,
  shafts, springs and the tendon-fixing frame; whole hand 174 x 77 x 11 mm, 152.32
  g, 18 joints, 4 actuators, Ryu 2020
actuation:
- passive
- tendon
- servo
parameters:
- name: mount thickness
  min: 11
  max: 11
  unit: mm
  note: minimum to bury motor drives, MCU and sensor; caps leaf-spring stack height
- name: mount passive rotation
  min: 0
  max: 15
  unit: deg
  note: per axis of the 2-DoF leaf-spring mounting plate
- name: abduction and adduction range
  min: 0
  max: 15
  unit: deg
  note: passive, from the torsional spring at each finger
- name: self-adaptive over-rotation
  min: 0
  max: 25
  unit: deg
  note: passive at middle and proximal phalanx via linear springs
- name: natural flexion range
  min: 0
  max: 90
  unit: deg
  note: actuated coupled range
- name: finger payload at tip
  min: 250
  max: 250
  unit: g
  note: design target per finger, enough to lift 1 kg with four fingers
- name: vertical frame length
  min: null
  max: null
  unit: mm
  note: the adjustment that sets finger array versus residual palm; value not reported
- name: assembly weight
  min: 152
  max: 160
  unit: g
  note: achieved versus target; a TPU print trades stiffness for mass here
references:
- doi: 10.3390/app10103536
  arxiv: null
  title: Development of a Lightweight Prosthetic Hand for Patients with Amputated
    Fingers
  year: 2020
  resolved: true
tags:
- grasp
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: a compliant-mount card, so it competes with dxl_wrist and wrist and
  with finger_root, and shares the stored-elastic-energy argument with return_strip,
  though here the element carries a whole passive DoF at the base. A 2-DoF leaf-spring
  plate is also the cheapest route to keeping a wiping pad flush on a curved target,
  so worth a merge review against the wrists and compliant mounts class. Print scale:
  plate sized to the reported 77 mm hand width minus the finger array, 45 to 80 mm.
  Honest caveat: the source''s own springs and leaf springs are metal parts excluded
  from the printed set, so a monolithic printed TPU or PETG leaf-spring version is
  my proposal, not their evidence. The metacarpal-arch framing is a general anatomy
  statement; the source is an engineering paper.'
provenance:
  query: adaptive prosthetic hand compliant fingers
  seed: s202
  source: openalex
  worker: s202
  batch: 1
---

# Leaf-spring passive finger-base mount

Organism: Homo sapiens (mobile fourth and fifth metacarpal of the palm).

Structure. In the human palm the two inner metacarpals flex on the fixed carpal frame so the arch cups around a large object, with ligaments returning it. Ryu's prosthesis puts the idea at the finger base: the mounting part is a plate carried on leaf springs with 2 passive DoF, and each finger module above it is a 4-DoF chain whose extra 3 DoF come from linear and torsional springs rather than actuators.

Function. Cupping lets the hand span objects larger than its static width and keeps contact stress even across the grip. In the prosthesis the same 2-DoF plate absorbs push-back from irregular objects and lets the finger array be positioned against the patient's residual palm by changing the length of the vertical frame that carries the actuators.

Mechanism. Leaf springs carry the joint load and define the restoring moment with no bearings at the mount, so compliance is set by beam geometry. Torsional springs at the four fingers give passive abduction and adduction, and linear springs in the middle and proximal phalanges let those joints rotate a further 25 degrees past the coupled range once a finger meets an object, which is the self-adaptive grasp. One actuated DoF per finger therefore drives a whole passive elastic network.

Scale: organism 70 to 92 mm; proposed brick 45 to 80 mm.

Other print evidence (not FDM):
- All frames of the prosthetic hand printed in nylon by multi-jet-fusion except bearings, shafts, springs and the tendon-fixing frame; whole hand 174 x 77 x 11 mm, 152.32 g, 18 joints, 4 actuators, Ryu 2020

References:
- Development of a Lightweight Prosthetic Hand for Patients with Amputated Fingers (2020), doi:10.3390/app10103536

Notes. Overlap: a compliant-mount card, so it competes with dxl_wrist and wrist and with finger_root, and shares the stored-elastic-energy argument with return_strip, though here the element carries a whole passive DoF at the base. A 2-DoF leaf-spring plate is also the cheapest route to keeping a wiping pad flush on a curved target, so worth a merge review against the wrists and compliant mounts class. Print scale: plate sized to the reported 77 mm hand width minus the finger array, 45 to 80 mm. Honest caveat: the source's own springs and leaf springs are metal parts excluded from the printed set, so a monolithic printed TPU or PETG leaf-spring version is my proposal, not their evidence. The metacarpal-arch framing is a general anatomy statement; the source is an engineering paper.
