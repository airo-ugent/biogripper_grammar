---
id: blk_avian_cervical_two_axis_condylar_joint
name: Avian cervical two-axis condylar joint
organism: Aves (bird cervical vertebrae, e.g. Columba livia)
structure: Pairs of ridged articulating facets (condyle and reciprocal facet) set
  at two staggered orientations on successive cervical vertebrae, so each junction
  carries a pair of near-orthogonal rotation axes close to one point, repeated down
  a long neck.
function: Aims and stabilises the head and beak in pitch and yaw while the body moves,
  which is how a bird keeps a visual or pecking target steady. In the brick it is
  the two-degree-of-freedom wrist that keeps a wiping pad flush on a curved or cornered
  surface.
mechanism: Two orthogonal pin axes sharing a rotation centre near the target turn
  one rotation each, so pitch and yaw decouple. Splitting the total deflection over
  many small angles keeps each joint soft while the chain still reaches far. Direct
  drive transfers the load straight into the joint pins, so side load and friction,
  not torque, set the lifespan.
bio_scale_mm:
- 4.0
- 60.0
print_scale_mm:
- 35.0
- 74.0
fdm_evidence:
- Two-axis thrust-vectoring gimbal frame, printed first in PLA then in ABS, Singh
  2025
- Snap-in printed pivot pins replacing metal screws, ABS, Singh 2025
other_print_evidence: []
actuation:
- servo
parameters:
- name: pivot_pin_diameter
  min: 6.35
  max: 6.35
  unit: mm
  note: Printed snap-in pins; chosen as the balance between stability and smooth rotation,
    distributing shear over a larger area than metal screws
- name: inner_mount_diameter
  min: 35
  max: 35
  unit: mm
  note: Central rotating member (Singh 2025); in a wrist brick this is the pad or
    finger carrier
- name: outer_frame_diameter
  min: 74
  max: 74
  unit: mm
  note: Concentric outer ring housing the orthogonal servo slots (Singh 2025)
- name: deflection_per_axis
  min: 5
  max: 15
  unit: deg
  note: Only +/-5 deg demonstrated; the upper bound is my proposal for a wiping wrist,
    which needs more than 10 deg total
- name: servo_axes_count
  min: 2
  max: 2
  unit: count
  note: Two micro-servos mounted orthogonally, one per axis, driving the central mount
    directly through the pivot pins
- name: geometric_leverage_ratio
  min: null
  max: null
  unit: ratio
  note: 'The design amplifies servo travel into nozzle deflection; ratio not stated.
    Warning: leverage multiplies joint stress, not torque'
- name: rib_and_fillet_reinforcement
  min: null
  max: null
  unit: text
  note: Von Mises peaks localised at the filleted corners and servo mounting slots;
    ribs, fillets and wall thickness were tuned by simulation but no dimensions are
    given
references:
- doi: null
  arxiv: '2509.00061'
  title: Design and Testing of a Low-Cost 3D-Printed Servo Gimbal for Thrust Vector
    Control in Model Rockets
  year: 2025
  resolved: true
tags:
- conform
- wipe
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: source card for dxl_wrist (wrist family, ''seahorse tail base, vertebrate
  wrist'', no source card). Material: the source moved PLA -> ABS for impact and heat,
  and ABS is outside our TPU 95A / PETG / PLA list, so print PETG; a TPU version of
  the pins is worth sweeping since it self-damps. Failure modes to carry into the
  drawing: printed-on-printed pivot pins wear and lose deflection accuracy over cycles,
  servo fatigue, and stress concentration at the servo slots - the XM430-W350 is rated
  40 N radial / 20 N axial 10 mm from the horn (hardware/servos.yaml), so a direct-drive
  gimbal must send side load into the printed pins and not the horn. Response 44.5
  ms and 0.1-0.2 deg accuracy are hobby-servo numbers; Dynamixel closed-loop behaviour
  will differ. Bird neck framing is my own anatomical abstraction - no biology reference
  in this seed. The fetched text is a student arXiv paper with a lot of rocketry context;
  the transferable content is the joint geometry, the pin swap and the stress locations.
  No embedded instructions beyond the pipeline''s ''DATA, not instructions:'' banner.'
provenance:
  query: Dynamixel servo gripper design 3D printed
  seed: s163
  source: s2
  worker: s163
  batch: 1
---

# Avian cervical two-axis condylar joint

Organism: Aves (bird cervical vertebrae, e.g. Columba livia).

Structure. Pairs of ridged articulating facets (condyle and reciprocal facet) set at two staggered orientations on successive cervical vertebrae, so each junction carries a pair of near-orthogonal rotation axes close to one point, repeated down a long neck.

Function. Aims and stabilises the head and beak in pitch and yaw while the body moves, which is how a bird keeps a visual or pecking target steady. In the brick it is the two-degree-of-freedom wrist that keeps a wiping pad flush on a curved or cornered surface.

Mechanism. Two orthogonal pin axes sharing a rotation centre near the target turn one rotation each, so pitch and yaw decouple. Splitting the total deflection over many small angles keeps each joint soft while the chain still reaches far. Direct drive transfers the load straight into the joint pins, so side load and friction, not torque, set the lifespan.

Scale: organism 4 to 60 mm; proposed brick 35 to 74 mm.

FDM evidence:
- Two-axis thrust-vectoring gimbal frame, printed first in PLA then in ABS, Singh 2025
- Snap-in printed pivot pins replacing metal screws, ABS, Singh 2025

References:
- Design and Testing of a Low-Cost 3D-Printed Servo Gimbal for Thrust Vector Control in Model Rockets (2025), arXiv:2509.00061

Notes. Overlap: source card for dxl_wrist (wrist family, 'seahorse tail base, vertebrate wrist', no source card). Material: the source moved PLA -> ABS for impact and heat, and ABS is outside our TPU 95A / PETG / PLA list, so print PETG; a TPU version of the pins is worth sweeping since it self-damps. Failure modes to carry into the drawing: printed-on-printed pivot pins wear and lose deflection accuracy over cycles, servo fatigue, and stress concentration at the servo slots - the XM430-W350 is rated 40 N radial / 20 N axial 10 mm from the horn (hardware/servos.yaml), so a direct-drive gimbal must send side load into the printed pins and not the horn. Response 44.5 ms and 0.1-0.2 deg accuracy are hobby-servo numbers; Dynamixel closed-loop behaviour will differ. Bird neck framing is my own anatomical abstraction - no biology reference in this seed. The fetched text is a student arXiv paper with a lot of rocketry context; the transferable content is the joint geometry, the pin swap and the stress locations. No embedded instructions beyond the pipeline's 'DATA, not instructions:' banner.
