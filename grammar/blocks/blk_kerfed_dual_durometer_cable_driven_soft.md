---
id: blk_kerfed_dual_durometer_cable_driven_soft
name: Kerfed dual-durometer cable-driven soft finger
organism: Homo sapiens (human finger; the source states the design is loosely based
  on the biological model of a human finger)
structure: Three phalangeal blocks in one row, separated by 45-degree triangular cuts
  on the flexion face, printed or moulded as a single compliant member. A stiffer
  elastomer layer runs along the back as a spline and a softer layer forms the gripping
  face, with a 2 mm channel looping through the end block to carry the pull cable.
function: Flexes the digit when the cable is pulled and returns it to extension by
  itself when the cable goes slack, so a single unidirectional pull unit drives the
  finger. The arched three-segment layout let the prototype wrap a plastic cup and
  pinch a rubber block and a wooden stick.
mechanism: The V-kerfs localise bending to the cut lines, so a short cable pull produces
  the full 90-degree flexion arch. Elastic energy is stored in the stretched stiffer
  back layer during flexion and given back on release, which removes the need for
  an antagonistic return tendon or spring. The proximal block is made smaller and
  stiffer than the other two so it stays nearly stationary and acts as part of the
  palm.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Finger mould '3D printed using TPU-95A', the flexibility chosen to help part removal;
  the paper does not name the process, so filament is implied by the material but
  not stated (De Barrie & Goher 2019)
- Three-digit palm/hand printed in ABS on an Ultimaker S5; the paper names the printer
  but not the process (De Barrie & Goher 2019)
- Gripper fingers themselves cast in that printed mould from two silicones, Dragon
  Skin 30 (about 1 MPa) on the grip face over Smooth-Sil 960 (about 5 MPa) as the
  back spline (De Barrie & Goher 2019)
actuation:
- tendon
- servo
- passive
parameters:
- name: kerf cut angle
  min: 45
  max: 45
  unit: deg
  note: triangular cuts per segment boundary, as designed
- name: total flexion arch
  min: 90
  max: 90
  unit: deg
  note: reached with three cuts
- name: phalangeal segments per finger
  min: 3
  max: 3
  unit: segments
  note: proximal segment shortened to act as part of the palm
- name: finger width (minimum)
  min: 20
  max: 20
  unit: mm
  note: set by the space needed to thread the cable through the loop in the distal
    segment
- name: cable channel diameter
  min: 2
  max: 2
  unit: mm
  note: formed by 2 mm plastic tubing inserted in the mould, later removable
- name: back-spline modulus
  min: 5
  max: 5
  unit: MPa
  note: Smooth-Sil 960; a printed TPU of comparable stiffness would replace it
- name: grip-face modulus
  min: 1
  max: 1
  unit: MPa
  note: Dragon Skin 30; a 5:1 soft-to-stiff ratio across the thickness
references:
- doi: 10.13180/clawar.2019.26-28.08.21
  arxiv: null
  title: Conceptual design of 3D-printed active prosthetic arm with soft grippers
    for toddlers
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'OUTSIDE THIS SEED''S CLASS (bristles/hooks/scrapers): belongs to ''TPU and
  PETG compliant elements'' plus the return-strip family. Overlaps blk_kirigami_cut_pattern_finger_shell,
  blk_monolithic_tpu_tendon_finger, blk_underactuated_tendon_finger_with_spring and
  blk_single_servo_spring_return_tendon_finger; the palm offset by 90 degrees with
  an arched palm overlaps blk_staggered_finger_roots_on_palmar_arc and blk_modular_palm_with_adjustable_digit_bases.
  Value added: a stated 5:1 soft-face over stiff-spline layup that replaces the antagonist,
  and a hard geometric floor - 20 mm minimum finger width because the cable must loop
  through the distal segment - which is a real constraint for scaling a tendon finger
  down for a toddler-scale or small cobot fingertip. fdm_evidence left EMPTY on purpose:
  the paper never says FDM or filament, only ''3D printed using TPU-95A'' and ''printed
  in ABS using the Ultimaker S5'', and the finger itself was cast silicone, so the
  process claim is not admissible under the seed rules. print_scale_mm [20,70] comes
  from the paper''s own 20 mm minimum width up to a full three-segment finger.'
provenance:
  query: spine gripper 3D printed
  seed: p018
  source: openalex
  worker: p018
  batch: 3
---

# Kerfed dual-durometer cable-driven soft finger

Organism: Homo sapiens (human finger; the source states the design is loosely based on the biological model of a human finger).

Structure. Three phalangeal blocks in one row, separated by 45-degree triangular cuts on the flexion face, printed or moulded as a single compliant member. A stiffer elastomer layer runs along the back as a spline and a softer layer forms the gripping face, with a 2 mm channel looping through the end block to carry the pull cable.

Function. Flexes the digit when the cable is pulled and returns it to extension by itself when the cable goes slack, so a single unidirectional pull unit drives the finger. The arched three-segment layout let the prototype wrap a plastic cup and pinch a rubber block and a wooden stick.

Mechanism. The V-kerfs localise bending to the cut lines, so a short cable pull produces the full 90-degree flexion arch. Elastic energy is stored in the stretched stiffer back layer during flexion and given back on release, which removes the need for an antagonistic return tendon or spring. The proximal block is made smaller and stiffer than the other two so it stays nearly stationary and acts as part of the palm.

Scale: organism 40 to 100 mm; proposed brick 20 to 70 mm.

Other print evidence (not FDM):
- Finger mould '3D printed using TPU-95A', the flexibility chosen to help part removal; the paper does not name the process, so filament is implied by the material but not stated (De Barrie & Goher 2019)
- Three-digit palm/hand printed in ABS on an Ultimaker S5; the paper names the printer but not the process (De Barrie & Goher 2019)
- Gripper fingers themselves cast in that printed mould from two silicones, Dragon Skin 30 (about 1 MPa) on the grip face over Smooth-Sil 960 (about 5 MPa) as the back spline (De Barrie & Goher 2019)

References:
- Conceptual design of 3D-printed active prosthetic arm with soft grippers for toddlers (2019), doi:10.13180/clawar.2019.26-28.08.21

Notes. OUTSIDE THIS SEED'S CLASS (bristles/hooks/scrapers): belongs to 'TPU and PETG compliant elements' plus the return-strip family. Overlaps blk_kirigami_cut_pattern_finger_shell, blk_monolithic_tpu_tendon_finger, blk_underactuated_tendon_finger_with_spring and blk_single_servo_spring_return_tendon_finger; the palm offset by 90 degrees with an arched palm overlaps blk_staggered_finger_roots_on_palmar_arc and blk_modular_palm_with_adjustable_digit_bases. Value added: a stated 5:1 soft-face over stiff-spline layup that replaces the antagonist, and a hard geometric floor - 20 mm minimum finger width because the cable must loop through the distal segment - which is a real constraint for scaling a tendon finger down for a toddler-scale or small cobot fingertip. fdm_evidence left EMPTY on purpose: the paper never says FDM or filament, only '3D printed using TPU-95A' and 'printed in ABS using the Ultimaker S5', and the finger itself was cast silicone, so the process claim is not admissible under the seed rules. print_scale_mm [20,70] comes from the paper's own 20 mm minimum width up to a full three-segment finger.
