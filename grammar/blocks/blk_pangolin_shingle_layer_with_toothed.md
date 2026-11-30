---
id: blk_pangolin_shingle_layer_with_toothed
name: Pangolin shingle layer with toothed actuator
organism: Pholidota / Manis (pangolins)
structure: Imbricated keratin scales shingling the pangolin's armour, copied as a
  variable-stiffness scale layer over the back of a finger, paired with a toothed
  pneumatic actuator that supplies the drive; the three-finger gripper was made by
  3D printing and moulding a superelastic material.
function: The animal's scales lie loose and flexible through normal movement and brace
  into a tough shield when a predator threatens, so the same arm is mobile and armoured;
  in the gripper the layer lets the finger wrap a soft object and then hold it firmly.
mechanism: Bending is cheap while the shingles can slide past each other on their
  edges; the actuator loads the layer so the scales engage and jam, and the finger's
  bending stiffness rises - the tested gripper was more than twice as stiff as the
  same pneumatic finger with no variable-stiffness layer. Sun 2020 presents the teeth
  as force transmission with increased stiffness, not as a ratchet that holds without
  pressure, so I do not claim a self-holding pawl. A controller reads the grasping
  stage and switches stiffness autonomously rather than by open-loop preset.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Three-finger gripper body made by 3D printing together with moulding of a superelastic
  material, printer, filament and process not identified, Sun 2020
actuation:
- pneumatic
- passive
- other
parameters:
- name: stiffness_gain
  min: 2
  max: 2
  unit: x
  note: more than twice the stiffness of the same pneumatic finger without the scale
    layer
- name: finger_count
  min: 3
  max: 3
  unit: '-'
  note: three-finger gripper
- name: shingle_overlap
  min: null
  max: null
  unit: '%'
  note: not stated; the print parameter that decides how far the layer bends before
    the edges jam
- name: scale_pitch
  min: null
  max: null
  unit: mm
  note: not stated; sweep 4-12 mm for a 40-100 mm printed finger segment
- name: tooth_pitch
  min: null
  max: null
  unit: mm
  note: toothed actuator geometry not given in the abstract
- name: drive_pressure
  min: null
  max: null
  unit: kPa
  note: not stated; reported as enhanced pneumatic input
references:
- doi: 10.1016/j.rcim.2019.101848
  arxiv: null
  title: A soft gripper with variable stiffness inspired by pangolin scales, toothed
    pneumatic actuator and autonomous controller
  year: 2020
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: blk_pangolin_imbricated_scale_shingle_skin (verified) already carries
  the biology, and blk_armadillo_osteoderm_layer_jamming plus blk_overlapping_laminate_layer_jamming
  (verified) carry the jamming physics. This card earns its place on the robot side
  only: printed-and-moulded pangolin-style shingle layer measured at more than double
  the stiffness of the plain pneumatic finger, the toothed actuator as the load path,
  and a stiffness switch driven by grasp feedback in three control layers. Abstract
  only, no text file, so the print process is unidentifiable (3D printing and moulding,
  superelastic material) and both scale fields are estimates - bio_scale_mm for a
  single imbricated scale plate and print_scale_mm for a printed shingle segment on
  a 40-100 mm finger, sized so the teeth and scale edges stay above FDM feature limits.
  Doubt: the mechanism needs an engaged toothed drive to hold, so it is pneumatic
  first, not the tendon or servo route this seed was asked for.'
provenance:
  query: servo-driven variable stiffness finger sliding layers
  seed: j016
  source: s2
  worker: j016
  batch: 3
---

# Pangolin shingle layer with toothed actuator

Organism: Pholidota / Manis (pangolins).

Structure. Imbricated keratin scales shingling the pangolin's armour, copied as a variable-stiffness scale layer over the back of a finger, paired with a toothed pneumatic actuator that supplies the drive; the three-finger gripper was made by 3D printing and moulding a superelastic material.

Function. The animal's scales lie loose and flexible through normal movement and brace into a tough shield when a predator threatens, so the same arm is mobile and armoured; in the gripper the layer lets the finger wrap a soft object and then hold it firmly.

Mechanism. Bending is cheap while the shingles can slide past each other on their edges; the actuator loads the layer so the scales engage and jam, and the finger's bending stiffness rises - the tested gripper was more than twice as stiff as the same pneumatic finger with no variable-stiffness layer. Sun 2020 presents the teeth as force transmission with increased stiffness, not as a ratchet that holds without pressure, so I do not claim a self-holding pawl. A controller reads the grasping stage and switches stiffness autonomously rather than by open-loop preset.

Scale: organism 20 to 80 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Three-finger gripper body made by 3D printing together with moulding of a superelastic material, printer, filament and process not identified, Sun 2020

References:
- A soft gripper with variable stiffness inspired by pangolin scales, toothed pneumatic actuator and autonomous controller (2020), doi:10.1016/j.rcim.2019.101848

Notes. OVERLAP: blk_pangolin_imbricated_scale_shingle_skin (verified) already carries the biology, and blk_armadillo_osteoderm_layer_jamming plus blk_overlapping_laminate_layer_jamming (verified) carry the jamming physics. This card earns its place on the robot side only: printed-and-moulded pangolin-style shingle layer measured at more than double the stiffness of the plain pneumatic finger, the toothed actuator as the load path, and a stiffness switch driven by grasp feedback in three control layers. Abstract only, no text file, so the print process is unidentifiable (3D printing and moulding, superelastic material) and both scale fields are estimates - bio_scale_mm for a single imbricated scale plate and print_scale_mm for a printed shingle segment on a 40-100 mm finger, sized so the teeth and scale edges stay above FDM feature limits. Doubt: the mechanism needs an engaged toothed drive to hold, so it is pneumatic first, not the tendon or servo route this seed was asked for.
