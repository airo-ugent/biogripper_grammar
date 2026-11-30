---
id: blk_tpu_load_spreading_pad_over_force_cells
name: TPU load-spreading pad over force cells
organism: None surveyed - the source names no organism (it is an industrial adaptive
  gripper); the load-spreading role is analogous to mammalian digital pulp under a
  fingertip, which is this scout's analogy only
structure: A three-fingered gripper whose rigid mechanical components (links, finger
  bodies, arm mount) are printed in PLA filament, with flexible membranes printed
  in TPU filament stretched over resistive force sensors on the contact faces.
function: The TPU membranes distribute contact pressure across the sensing face so
  a servo-driven finger can grip a soda can or a pencil without point-loading and
  damaging it, while still giving the PID controller a force signal to close on. The
  stated aim is a low-cost, repairable gripper whose spare parts are available locally.
mechanism: 'The elastomer sheet deforms locally under the object and spreads the load
  over a wider area of the resistive element beneath it, so peak pressure falls and
  the sensed force represents a distributed rather than a single contact point. Stiffness
  is separated by material rather than by geometry: PLA carries the linkage loads,
  TPU stays conforming at the contact face.'
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 14.0
- 30.0
fdm_evidence:
- 'Three-fingered adaptive gripper: rigid mechanical components printed in PLA filament
  and flexible pressure-distributing membranes over the resistive force sensors printed
  in TPU filament, Yumbla, Quinones Yumbla, Mendoza and Lara 2025 (both named as filament,
  i.e. fused-filament printing)'
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: fingers per gripper
  min: 3
  max: 3
  unit: count
  note: three-fingered adaptive design per the abstract
- name: membrane contact pad span
  min: 12
  max: 30
  unit: mm
  note: not reported; my band for a fingertip pad on a cobot finger - flagged as a
    proposal
- name: grasped object diameter range
  min: 8
  max: 70
  unit: mm
  note: from the two named test objects (a pencil and a soda can); the can diameter
    is my estimate of a common can, not a source measurement
- name: membrane thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract - needs the full text; this is the parameter that sets
    how much the pad spreads load before the sensor saturates
- name: rigid material / flexer material pairing
  min: null
  max: null
  unit: null
  note: PLA rigid, TPU flexible (materials, not dimensions); stress analysis was used
    to refine the design but values are not in the abstract
references:
- doi: 10.3390/biomimetics10010026
  arxiv: null
  title: An Open-Source 3D Printed Three-Fingered Robotic Gripper for Adaptable and
    Effective Grasping
  year: 2025
  resolved: true
- doi: 10.3390/act12080332
  arxiv: null
  title: 'Control Methodologies for Robotic Grippers: A Review'
  year: 2023
  resolved: true
tags:
- grasp
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Class: TPU and PETG compliant elements, and servo-integrated hands. This is
  the one hit in the seed that gives clean FDM evidence (filament named for both a
  rigid and a flexible printed part), which is why it is carded despite having no
  organism. Overlaps blk_mammalian_fingertip_digital_pulp and the pad_plain brick
  (load spreading over receptors), and complements pad_pocket (the library''s Hall-taxel
  pocket) - the new information is a printed elastomer skin that spreads pressure
  onto the sensing element in a working dual-material FDM gripper, i.e. exactly how
  our sensor pockets should be capped. Abstract only, no text_file provided for this
  hit, so pad geometry and membrane thickness are unknown. Secondary reference 10.3390/act12080332
  (review, full text read only in its first 20,000 characters, control-focused) supports
  the sensing/force-control framing: it states that current sensors on electric grippers
  are used because motor current directly relates to applied torque, and that resistive
  force elements incorporated into a deformable membrane have closed a PI force loop
  on a gripper.'
provenance:
  query: open hardware robotic gripper servo
  seed: v044
  source: openalex
  worker: v044
  batch: 2
---

# TPU load-spreading pad over force cells

Organism: None surveyed - the source names no organism (it is an industrial adaptive gripper); the load-spreading role is analogous to mammalian digital pulp under a fingertip, which is this scout's analogy only.

Structure. A three-fingered gripper whose rigid mechanical components (links, finger bodies, arm mount) are printed in PLA filament, with flexible membranes printed in TPU filament stretched over resistive force sensors on the contact faces.

Function. The TPU membranes distribute contact pressure across the sensing face so a servo-driven finger can grip a soda can or a pencil without point-loading and damaging it, while still giving the PID controller a force signal to close on. The stated aim is a low-cost, repairable gripper whose spare parts are available locally.

Mechanism. The elastomer sheet deforms locally under the object and spreads the load over a wider area of the resistive element beneath it, so peak pressure falls and the sensed force represents a distributed rather than a single contact point. Stiffness is separated by material rather than by geometry: PLA carries the linkage loads, TPU stays conforming at the contact face.

Scale: organism 12 to 25 mm; proposed brick 14 to 30 mm.

FDM evidence:
- Three-fingered adaptive gripper: rigid mechanical components printed in PLA filament and flexible pressure-distributing membranes over the resistive force sensors printed in TPU filament, Yumbla, Quinones Yumbla, Mendoza and Lara 2025 (both named as filament, i.e. fused-filament printing)

References:
- An Open-Source 3D Printed Three-Fingered Robotic Gripper for Adaptable and Effective Grasping (2025), doi:10.3390/biomimetics10010026
- Control Methodologies for Robotic Grippers: A Review (2023), doi:10.3390/act12080332

Notes. Class: TPU and PETG compliant elements, and servo-integrated hands. This is the one hit in the seed that gives clean FDM evidence (filament named for both a rigid and a flexible printed part), which is why it is carded despite having no organism. Overlaps blk_mammalian_fingertip_digital_pulp and the pad_plain brick (load spreading over receptors), and complements pad_pocket (the library's Hall-taxel pocket) - the new information is a printed elastomer skin that spreads pressure onto the sensing element in a working dual-material FDM gripper, i.e. exactly how our sensor pockets should be capped. Abstract only, no text_file provided for this hit, so pad geometry and membrane thickness are unknown. Secondary reference 10.3390/act12080332 (review, full text read only in its first 20,000 characters, control-focused) supports the sensing/force-control framing: it states that current sensors on electric grippers are used because motor current directly relates to applied torque, and that resistive force elements incorporated into a deformable membrane have closed a PI force loop on a gripper.
