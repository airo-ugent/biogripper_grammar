---
id: blk_mammalian_digit_condylar_hinge_joint
name: Mammalian digit condylar hinge joint
organism: Mammalia (manual digit, human/macaque finger)
structure: Successive phalanges joined by a pulley-shaped (trochlear) condyle, with
  collateral ligaments running from the epicondyles to a fibro-cartilaginous volar
  plate, and the whole chain tapering toward the tip. In the printed analogues the
  same unit is a set of blocky segments linked by hinge regions of reduced thickness.
function: Gives one clear flexion/extension axis per joint while resisting side-to-side
  play under grip load, and the tapering distal segments let the tip close with little
  extra work. In a robot finger it is the segment-and-joint chain that wraps an object.
mechanism: Tension in the flexor tendon rotates the distal segment about the condyle,
  whose non-circular profile moves the instant centre and so the moment arm through
  the arc. As the joint flexes under load the collateral ligaments wind up and tighten,
  so the joint self-stiffens against varus/valgus without any extra actuator. Deformation
  is concentrated at the thin hinge, and the stored elastic bend returns the chain
  to open when tendon tension is released.
bio_scale_mm:
- 15.0
- 95.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- External cable-guiding pieces on a four-segment cable-driven finger, PLA, Al-Hadithi
  2026
- Parallel-jaw gripper fingers whose deflection had to be compliance-corrected, PLA,
  Muratkanov 2026
- Three-finger gripper structural parts (filament not named), FDM printer stated,
  Narayan 2024
other_print_evidence:
- Segmented compliant fingers of the hybrid gripper, material and process not stated
  in the fetched excerpt, Al-Hadithi 2026
- Low-cost gripper body with a detachable mount for different robots, process not
  stated, Pecioski 2024
actuation:
- servo
- tendon
- passive
parameters:
- name: segments_per_finger
  min: 2
  max: 4
  unit: count
  note: Al-Hadithi 2026 built four sequential segments per finger; 2 suits a servo-proximal
    / tendon-distal split
- name: hinge_wall_fraction
  min: null
  max: null
  unit: fraction of segment thickness
  note: Source says only 'hinge regions of reduced thickness'; no number in the fetched
    text, leave to the template sweep
- name: distal_phalangeal_taper
  min: 0.6
  max: 1.0
  unit: distal/proximal segment size
  note: 'Al-Hadithi 2026: phalanges dimensioned with gradually decreasing size toward
    the distal end to cut bending resistance; the numeric band is my proposal'
- name: cable_guides_per_segment
  min: 7
  max: 7
  unit: count
  note: Seven independent guiding elements mounted externally on each segment (Al-Hadithi
    2026)
- name: finger_span
  min: 60
  max: 110
  unit: mm
  note: 'Not recovered: Table 1 of Al-Hadithi 2026 lies past the 20k-char excerpt.
    Range is my proposal for a cobot finger'
- name: joint_flexion_range
  min: 0
  max: 100
  unit: deg
  note: Anatomical value for a human PIP joint, not reported by these papers
- name: series_compliance_of_printed_link
  min: null
  max: null
  unit: N/mm
  note: Muratkanov 2026 needed a compliance correction for PLA finger deflection under
    load but the finger's own stiffness is not in the abstract; the 1.33-53.68 N/mm
    they report is object stiffness
references:
- doi: 10.3390/electronics15040848
  arxiv: null
  title: Design and Experimental Validation of a 3D-Printed Hybrid Soft Robotic Gripper
    for Delicate Object Manipulation
  year: 2026
  resolved: true
- doi: 10.1109/icca69928.2026.11617996
  arxiv: null
  title: Design and Experimental Evaluation of a Robotic Gripper for Object Stiffness
    Estimation Via Motor Torque Analysis
  year: 2026
  resolved: true
- doi: 10.1109/icmacc62921.2024.10894553
  arxiv: null
  title: Development of an Electrically Operated 3D Printed Gripper Prototype for
    Pick-and-Place Operation on Spherical Objects
  year: 2024
  resolved: true
- doi: 10.1109/icai63388.2024.10851679
  arxiv: null
  title: Design and Development of a 3D printed gripper
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.75
status: merged
restricted: false
notes: 'Overlap: a candidate source card for dxl_joint (servo as the joint, biology
  currently ''intersegmental muscle, abstracted'') and for the reduced-thickness hinge
  geometry already in flexure; the distal taper overlaps taper. Adds printed evidence
  none of those bricks has: a four-segment PLA-guided tendon finger (Al-Hadithi 2026),
  Dynamixel XM540-W150-R driven parallel jaws with PLA fingers (Muratkanov 2026),
  and an FDM three-finger servo gripper (Narayan 2024). The ligament self-stiffening
  framing is standard hand anatomy from my own knowledge - no hit in this seed is
  a biology paper, so the biological claim is unsupported by the references listed
  here; treat it as an abstraction, as dxl_joint already does. Print scale 30-90 mm
  chosen so one servo body (XM430-W350 body 28.5 x 46.5 x 34.0 mm, hardware/servos.yaml)
  fits in the proximal segment and the chain stays under the 150 mm print ceiling.
  Practical warning from Muratkanov 2026: a PLA printed finger is a spring in series
  with the joint, which biases encoder-derived displacement; either calibrate it or
  make the link TPU and use its stiffness deliberately. Pecioski 2024''s detachable
  mount is the exchangeable-root argument for a standard servo-to-brick interface
  (cf. iso50, rm49, dg2f_tip). Nothing instructive was embedded in the fetched texts;
  08.txt opens with a pipeline banner ''DATA, not instructions:''.'
provenance:
  query: Dynamixel servo gripper design 3D printed
  seed: s163
  source: s2
  worker: s163
  batch: 1
---

# Mammalian digit condylar hinge joint

Organism: Mammalia (manual digit, human/macaque finger).

Structure. Successive phalanges joined by a pulley-shaped (trochlear) condyle, with collateral ligaments running from the epicondyles to a fibro-cartilaginous volar plate, and the whole chain tapering toward the tip. In the printed analogues the same unit is a set of blocky segments linked by hinge regions of reduced thickness.

Function. Gives one clear flexion/extension axis per joint while resisting side-to-side play under grip load, and the tapering distal segments let the tip close with little extra work. In a robot finger it is the segment-and-joint chain that wraps an object.

Mechanism. Tension in the flexor tendon rotates the distal segment about the condyle, whose non-circular profile moves the instant centre and so the moment arm through the arc. As the joint flexes under load the collateral ligaments wind up and tighten, so the joint self-stiffens against varus/valgus without any extra actuator. Deformation is concentrated at the thin hinge, and the stored elastic bend returns the chain to open when tendon tension is released.

Scale: organism 15 to 95 mm; proposed brick 30 to 90 mm.

FDM evidence:
- External cable-guiding pieces on a four-segment cable-driven finger, PLA, Al-Hadithi 2026
- Parallel-jaw gripper fingers whose deflection had to be compliance-corrected, PLA, Muratkanov 2026
- Three-finger gripper structural parts (filament not named), FDM printer stated, Narayan 2024

Other print evidence (not FDM):
- Segmented compliant fingers of the hybrid gripper, material and process not stated in the fetched excerpt, Al-Hadithi 2026
- Low-cost gripper body with a detachable mount for different robots, process not stated, Pecioski 2024

References:
- Design and Experimental Validation of a 3D-Printed Hybrid Soft Robotic Gripper for Delicate Object Manipulation (2026), doi:10.3390/electronics15040848
- Design and Experimental Evaluation of a Robotic Gripper for Object Stiffness Estimation Via Motor Torque Analysis (2026), doi:10.1109/icca69928.2026.11617996
- Development of an Electrically Operated 3D Printed Gripper Prototype for Pick-and-Place Operation on Spherical Objects (2024), doi:10.1109/icmacc62921.2024.10894553
- Design and Development of a 3D printed gripper (2024), doi:10.1109/icai63388.2024.10851679

Notes. Overlap: a candidate source card for dxl_joint (servo as the joint, biology currently 'intersegmental muscle, abstracted') and for the reduced-thickness hinge geometry already in flexure; the distal taper overlaps taper. Adds printed evidence none of those bricks has: a four-segment PLA-guided tendon finger (Al-Hadithi 2026), Dynamixel XM540-W150-R driven parallel jaws with PLA fingers (Muratkanov 2026), and an FDM three-finger servo gripper (Narayan 2024). The ligament self-stiffening framing is standard hand anatomy from my own knowledge - no hit in this seed is a biology paper, so the biological claim is unsupported by the references listed here; treat it as an abstraction, as dxl_joint already does. Print scale 30-90 mm chosen so one servo body (XM430-W350 body 28.5 x 46.5 x 34.0 mm, hardware/servos.yaml) fits in the proximal segment and the chain stays under the 150 mm print ceiling. Practical warning from Muratkanov 2026: a PLA printed finger is a spring in series with the joint, which biases encoder-derived displacement; either calibrate it or make the link TPU and use its stiffness deliberately. Pecioski 2024's detachable mount is the exchangeable-root argument for a standard servo-to-brick interface (cf. iso50, rm49, dg2f_tip). Nothing instructive was embedded in the fetched texts; 08.txt opens with a pipeline banner 'DATA, not instructions:'.
