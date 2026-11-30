---
id: blk_rubbing_fingertips_raising_a_fabric_cusp
name: Rubbing fingertips raising a fabric cusp
organism: Homo sapiens (paired-fingertip rubbing and wipe-pinch pick-up of cloth)
structure: Two opposed compliant fingertip pads that press and run a short back-and-forth
  rubbing stroke across the fabric surface, with a magnetic sensing system watching
  the contact so the sliding surface is visible to the controller.
function: Separates one fabric layer from a stack reliably and, unlike a one-shot
  crease grasp, lets the layer count be corrected after the first attempt by rubbing
  more or less.
mechanism: Repeated rubbing accumulates a local wrinkle through differential friction
  between pad and cloth, and the raised cusp becomes something the pads can pinch
  - the same trick a person uses to lift a cloth off a table. Sliding-surface detection
  tells the controller when exactly one layer is moving, at 87.00 percent accuracy,
  and the routine reaches 96.67 percent separation success over 15 fabrics of differing
  weave. Adhesive end-effectors fail across incompatible or contaminated materials,
  and purely passive crease grasps are unreliable, which is what makes an active rubbing
  stroke worth the extra actuator.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: fabrics separated (weave diversity)
  min: 15
  max: 15
  unit: fabrics
  note: Span of weaving patterns in the evaluation.
- name: separation success rate
  min: 96.67
  max: null
  unit: '%'
  note: Across the 15 fabrics.
- name: sliding-surface detection accuracy
  min: 87.0
  max: null
  unit: '%'
  note: Tactile/magnetic sensing of the moving surface that gates the pinch.
- name: rubbing stroke amplitude
  min: null
  max: null
  unit: mm
  note: Not reported in the abstract; the parameter a template would sweep.
- name: pad normal pressure
  min: null
  max: null
  unit: kPa
  note: Not reported; in the recycling system of the same seed force is modulated
    from optical flow instead.
- name: tactile weave classes
  min: 191
  max: 191
  unit: categories
  note: Weaving-pattern classes in the companion tactile dataset; supports picking
    pad texture per fabric.
references:
- doi: 10.1109/icra57385.2026.11696008
  arxiv: null
  title: A Tactile Rubbing Gripper for Reliable Fabric Separation
  year: 2026
  resolved: true
- doi: 10.1108/ir-07-2022-0173
  arxiv: null
  title: A systematic automated grasping approach for automatic manipulation of fabric
    with soft robot grippers
  year: 2023
  resolved: true
- doi: 10.1109/jsen.2026.3656234
  arxiv: null
  title: Vision-Tactile Sensor Fusion System for Fabric Sorting and Robotic Grasping
    in Textile Recycling
  year: 2026
  resolved: true
tags:
- grasp
- capture
- wipe
- brush
- clean
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: strong with blk_fingertip_rubbing_granular_stripping, blk_paired_finger_pad_rubbing_palpation,
  blk_rubbing_palpation_rake_pad and blk_fingertip_rubbing_layer_count_exploratory_procedure.
  New content is quantitative outcome data (15 weaves, 96.67 percent separation, 87.00
  percent slide detection) plus the control argument that rubbing allows layer count
  to be adjusted after grasping, which a one-shot pinch cannot. Liu 2023 is cited
  because its four-step sequence (press to raise an arch, wipe deformation, grasp,
  separate) is the same wipe-pinch mechanism on an industrial bionic soft finger,
  and is the closest evidence in this seed for cleaning-task wiping. Directly relevant
  to the product brief: the rubbing stroke is the wipe stroke, so a rake-textured
  rubbing pad doubles as a wiping brick. Only abstracts were available for these three
  sources. Printed brick: TPU pads with a printed rake, driven by a short oscillation
  stage; bio_scale_mm is the human fingertip, not a source measurement.'
provenance:
  query: microspine gripper fabric textile grasping
  seed: o008
  source: s2
  worker: o008
  batch: 2
---

# Rubbing fingertips raising a fabric cusp

Organism: Homo sapiens (paired-fingertip rubbing and wipe-pinch pick-up of cloth).

Structure. Two opposed compliant fingertip pads that press and run a short back-and-forth rubbing stroke across the fabric surface, with a magnetic sensing system watching the contact so the sliding surface is visible to the controller.

Function. Separates one fabric layer from a stack reliably and, unlike a one-shot crease grasp, lets the layer count be corrected after the first attempt by rubbing more or less.

Mechanism. Repeated rubbing accumulates a local wrinkle through differential friction between pad and cloth, and the raised cusp becomes something the pads can pinch - the same trick a person uses to lift a cloth off a table. Sliding-surface detection tells the controller when exactly one layer is moving, at 87.00 percent accuracy, and the routine reaches 96.67 percent separation success over 15 fabrics of differing weave. Adhesive end-effectors fail across incompatible or contaminated materials, and purely passive crease grasps are unreliable, which is what makes an active rubbing stroke worth the extra actuator.

Scale: organism 12 to 20 mm; proposed brick 30 to 70 mm.

References:
- A Tactile Rubbing Gripper for Reliable Fabric Separation (2026), doi:10.1109/icra57385.2026.11696008
- A systematic automated grasping approach for automatic manipulation of fabric with soft robot grippers (2023), doi:10.1108/ir-07-2022-0173
- Vision-Tactile Sensor Fusion System for Fabric Sorting and Robotic Grasping in Textile Recycling (2026), doi:10.1109/jsen.2026.3656234

Notes. Overlap: strong with blk_fingertip_rubbing_granular_stripping, blk_paired_finger_pad_rubbing_palpation, blk_rubbing_palpation_rake_pad and blk_fingertip_rubbing_layer_count_exploratory_procedure. New content is quantitative outcome data (15 weaves, 96.67 percent separation, 87.00 percent slide detection) plus the control argument that rubbing allows layer count to be adjusted after grasping, which a one-shot pinch cannot. Liu 2023 is cited because its four-step sequence (press to raise an arch, wipe deformation, grasp, separate) is the same wipe-pinch mechanism on an industrial bionic soft finger, and is the closest evidence in this seed for cleaning-task wiping. Directly relevant to the product brief: the rubbing stroke is the wipe stroke, so a rake-textured rubbing pad doubles as a wiping brick. Only abstracts were available for these three sources. Printed brick: TPU pads with a printed rake, driven by a short oscillation stage; bio_scale_mm is the human fingertip, not a source measurement.
