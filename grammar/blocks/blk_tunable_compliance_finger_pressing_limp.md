---
id: blk_tunable_compliance_finger_pressing_limp
name: Tunable-compliance finger pressing limp cloth
organism: None named by the sources (CloPeMa garment-handling gripper); the biological
  reading is a vertebrate limb joint whose stiffness is set by antagonist co-contraction,
  with the human hand as the model the authors cite
structure: 'A two-degree-of-freedom planar gripper mixing rigid and flexible elements,
  driven by one standard actuator plus one biphasic variable-stiffness actuator: a
  rigid member inside a compliant, hydraulically loaded one.'
function: 'It lets the same finger go soft to explore and press an unstable textile,
  then stiff to pull a ply against friction. That covers both halves of a wiping stroke:
  keep normal force where cloth friction is useful, avoid crushing or dragging the
  whole sheet.'
mechanism: Pressure in the biphasic actuator sets the joint's resistance to deflection
  independently of its angle, so compliance is a control variable rather than a fixed
  structure. Sensor feedback holds the contact force in the useful band while the
  arm moves. The later version of this gripper line was re-designed for polymeric
  additive manufacturing, using the process's anisotropy and integrated linkages to
  cut the part count.
bio_scale_mm:
- 80.0
- 110.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence:
- miniaturised garment-handling gripper links re-designed for polymeric additive manufacturing,
  tested and modelled in polylactide, polyethylene terephthalate, ABS, acrylonitrile
  styrene acrylate and a polycarbonate/polybutylene terephthalate blend (the abstract
  names only additive manufacturing, not a filament process), Jilich et al. 2019
actuation:
- hydraulic
- pneumatic
- servo
parameters:
- name: degrees of freedom
  min: 2
  max: 2
  unit: count
  note: one standard plus one variable-stiffness actuator, Le et al. 2014
- name: joint stiffness
  min: null
  max: null
  unit: N m/rad
  note: set by the biphasic actuator's fluid pressure; no figures in the abstract
- name: actuator fluid pressure
  min: null
  max: null
  unit: MPa
  note: the control input for stiffness; value not stated
- name: printed material set
  min: null
  max: null
  unit: polymer
  note: PLA, PET, ABS, ASA, PC/PBT blend characterised for the model, Jilich et al.
    2019
- name: print orientation
  min: null
  max: null
  unit: deg
  note: the source assigns the AM anisotropy a design role by choosing shapes and
    linkages; no angles reported
- name: part count reduction
  min: null
  max: null
  unit: count
  note: integrated functions give lower complexity and fewer components; no number
    stated
references:
- doi: 10.1115/detc2014-35396
  arxiv: null
  title: Application of a Biphasic Actuator in the Design of a Robot Gripper for Garment
    Handling
  year: 2014
  resolved: true
- doi: 10.1115/detc2013-13150
  arxiv: null
  title: Development and Analysis of a New Specialized Gripper Mechanism for Garment
    Handling
  year: 2013
  resolved: true
- doi: 10.12720/joace.1.3.255-259
  arxiv: null
  title: On the Development of a Specialized Flexible Gripper for Garment Handling
  year: 2013
  resolved: true
- doi: 10.1177/0954406219857763
  arxiv: null
  title: Development of a gripper for garment handling designed for additive manufacturing
  year: 2019
  resolved: true
tags:
- conform
- stiffen
- wipe
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps blk_flow_restricted_biphasic_joint_damper, blk_human_fingertip_dual_stiffness_pad,
  blk_dual_stiffness_fingertip_contact_shell, the antagonistic co-contraction family
  and the layer-jamming family. Its main value is the reference set: no CloPeMa /
  Le / Zoppi / Jilich source appears anywhere in the library index, and this lineage
  is the closest thing in the seed to a printed, cloth-specific compliance control.
  Two doubts to carry forward: the stiffness switch in the source is hydraulic, so
  a 5-150 mm TPU or PETG brick would have to substitute layer jamming or tendon co-contraction,
  which is why confidence is only 0.4; and the 2013 papers are about tactile exploration
  of textiles (embedded fingertip tactile sensors plus vision), which belongs to the
  pad_pocket sensing brick rather than to cloth holding. bio_scale_mm is my estimate
  of a human finger as the functional unit; the 2019 abstract gives no print process
  beyond additive manufacturing, so its evidence sits in other_print_evidence.'
provenance:
  query: garment grasping gripper
  seed: m014
  source: openalex
  worker: m014
  batch: 3
---

# Tunable-compliance finger pressing limp cloth

Organism: None named by the sources (CloPeMa garment-handling gripper); the biological reading is a vertebrate limb joint whose stiffness is set by antagonist co-contraction, with the human hand as the model the authors cite.

Structure. A two-degree-of-freedom planar gripper mixing rigid and flexible elements, driven by one standard actuator plus one biphasic variable-stiffness actuator: a rigid member inside a compliant, hydraulically loaded one.

Function. It lets the same finger go soft to explore and press an unstable textile, then stiff to pull a ply against friction. That covers both halves of a wiping stroke: keep normal force where cloth friction is useful, avoid crushing or dragging the whole sheet.

Mechanism. Pressure in the biphasic actuator sets the joint's resistance to deflection independently of its angle, so compliance is a control variable rather than a fixed structure. Sensor feedback holds the contact force in the useful band while the arm moves. The later version of this gripper line was re-designed for polymeric additive manufacturing, using the process's anisotropy and integrated linkages to cut the part count.

Scale: organism 80 to 110 mm; proposed brick 60 to 130 mm.

Other print evidence (not FDM):
- miniaturised garment-handling gripper links re-designed for polymeric additive manufacturing, tested and modelled in polylactide, polyethylene terephthalate, ABS, acrylonitrile styrene acrylate and a polycarbonate/polybutylene terephthalate blend (the abstract names only additive manufacturing, not a filament process), Jilich et al. 2019

References:
- Application of a Biphasic Actuator in the Design of a Robot Gripper for Garment Handling (2014), doi:10.1115/detc2014-35396
- Development and Analysis of a New Specialized Gripper Mechanism for Garment Handling (2013), doi:10.1115/detc2013-13150
- On the Development of a Specialized Flexible Gripper for Garment Handling (2013), doi:10.12720/joace.1.3.255-259
- Development of a gripper for garment handling designed for additive manufacturing (2019), doi:10.1177/0954406219857763

Notes. Overlaps blk_flow_restricted_biphasic_joint_damper, blk_human_fingertip_dual_stiffness_pad, blk_dual_stiffness_fingertip_contact_shell, the antagonistic co-contraction family and the layer-jamming family. Its main value is the reference set: no CloPeMa / Le / Zoppi / Jilich source appears anywhere in the library index, and this lineage is the closest thing in the seed to a printed, cloth-specific compliance control. Two doubts to carry forward: the stiffness switch in the source is hydraulic, so a 5-150 mm TPU or PETG brick would have to substitute layer jamming or tendon co-contraction, which is why confidence is only 0.4; and the 2013 papers are about tactile exploration of textiles (embedded fingertip tactile sensors plus vision), which belongs to the pad_pocket sensing brick rather than to cloth holding. bio_scale_mm is my estimate of a human finger as the functional unit; the 2019 abstract gives no print process beyond additive manufacturing, so its evidence sits in other_print_evidence.
