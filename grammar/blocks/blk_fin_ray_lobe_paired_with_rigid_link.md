---
id: blk_fin_ray_lobe_paired_with_rigid_link
name: Fin-Ray lobe paired with rigid link
organism: Actinopterygii (ray-finned fish fins) as the stated source of the Fin-Ray
  compliant structure; Homo sapiens hands are the task context (human-environment
  daily tasks)
structure: A gripper finger that carries a flexible Fin-Ray lobe - a rigid base element
  with tapering flexible rays - alongside rigid linkages, driven by low-inertia, highly
  back-drivable actuators, and built by combining rigid and flexible materials in
  the same finger.
function: It lets one finger envelop irregular objects compliantly and still pinch
  precisely, and it survives unexpected collisions with the environment during trial-and-error
  robot learning. The stated purpose is versatility plus collision robustness, tested
  against a rigid hand and against a pure Fin-Ray soft gripper.
mechanism: The rigid links transmit actuator motion as a determinate pinch, while
  the Fin-Ray lobe deflects under contact and gives way instead of pushing back, so
  impact energy goes into ray bending rather than into the transmission. Because the
  actuators are low-inertia and back-drivable, an unintended contact does not stall
  into a high force, so the finger can be pushed aside without damage.
bio_scale_mm:
- 20.0
- 90.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: rigid-to-flexible material split in one finger
  min: null
  max: null
  unit: null
  note: abstract states both rigid and flexible materials are combined, without geometry
    or ratios; needs the full text (PDF at arxiv.org/pdf/2312.05323) before a template
    can be parameterised
- name: Fin-Ray lobe taper (base width to tip width)
  min: null
  max: null
  unit: ratio
  note: not given in the abstract
- name: finger compliance / deflection under specified collision load
  min: null
  max: null
  unit: mm
  note: the paper reports characterisation tests for compliance and durability but
    the abstract carries no numbers
- name: number of fingers
  min: null
  max: null
  unit: count
  note: not stated in the abstract
references:
- doi: 10.1109/iros58592.2024.10802024
  arxiv: null
  title: 'BaRiFlex: A Robotic Gripper with Versatility and Collision Robustness for
    Robot Learning'
  year: 2024
  resolved: true
- doi: 10.54097/948twa81
  arxiv: null
  title: Localization Based Grasping for Robotic Grippers
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Class: servo-integrated hands and grippers. Strong overlap with blk_fin_ray
  and ''Fish fin ray crossbeam conforming finger'': this card''s only new content
  is the HYBRID - a Fin-Ray lobe in the same finger as rigid links, plus back-drivable
  low-inertia actuators, so compliant enveloping and precise pinching share one servo-driven
  finger, and the collision-robustness argument for a gripper used in robot learning.
  Abstract only (no text_file was provided for this hit and I could not fetch it),
  so there are NO parameters, NO material and NO print-process claims here; both evidence
  lists are empty and confidence is capped at 0.55 until the full text is read. bio_scale_mm
  [20, 90] and print_scale_mm [30, 80] are placeholder finger-scale bands proposed
  by me, not values from the source - do not carry them into a template. Flag for
  the full-text follow-ups class: print materials and Fin-Ray lobe geometry. Secondary
  reference 10.54097/948twa81 only supports the framing that soft grippers achieve
  enveloping grasps of irregular objects through compliant structures and underactuation,
  while rigid industrial grippers give stiffness and precision.'
provenance:
  query: open hardware robotic gripper servo
  seed: v044
  source: openalex
  worker: v044
  batch: 2
---

# Fin-Ray lobe paired with rigid link

Organism: Actinopterygii (ray-finned fish fins) as the stated source of the Fin-Ray compliant structure; Homo sapiens hands are the task context (human-environment daily tasks).

Structure. A gripper finger that carries a flexible Fin-Ray lobe - a rigid base element with tapering flexible rays - alongside rigid linkages, driven by low-inertia, highly back-drivable actuators, and built by combining rigid and flexible materials in the same finger.

Function. It lets one finger envelop irregular objects compliantly and still pinch precisely, and it survives unexpected collisions with the environment during trial-and-error robot learning. The stated purpose is versatility plus collision robustness, tested against a rigid hand and against a pure Fin-Ray soft gripper.

Mechanism. The rigid links transmit actuator motion as a determinate pinch, while the Fin-Ray lobe deflects under contact and gives way instead of pushing back, so impact energy goes into ray bending rather than into the transmission. Because the actuators are low-inertia and back-drivable, an unintended contact does not stall into a high force, so the finger can be pushed aside without damage.

Scale: organism 20 to 90 mm; proposed brick 30 to 80 mm.

References:
- BaRiFlex: A Robotic Gripper with Versatility and Collision Robustness for Robot Learning (2024), doi:10.1109/iros58592.2024.10802024
- Localization Based Grasping for Robotic Grippers (2026), doi:10.54097/948twa81

Notes. Class: servo-integrated hands and grippers. Strong overlap with blk_fin_ray and 'Fish fin ray crossbeam conforming finger': this card's only new content is the HYBRID - a Fin-Ray lobe in the same finger as rigid links, plus back-drivable low-inertia actuators, so compliant enveloping and precise pinching share one servo-driven finger, and the collision-robustness argument for a gripper used in robot learning. Abstract only (no text_file was provided for this hit and I could not fetch it), so there are NO parameters, NO material and NO print-process claims here; both evidence lists are empty and confidence is capped at 0.55 until the full text is read. bio_scale_mm [20, 90] and print_scale_mm [30, 80] are placeholder finger-scale bands proposed by me, not values from the source - do not carry them into a template. Flag for the full-text follow-ups class: print materials and Fin-Ray lobe geometry. Secondary reference 10.54097/948twa81 only supports the framing that soft grippers achieve enveloping grasps of irregular objects through compliant structures and underactuation, while rigid industrial grippers give stiffness and precision.
