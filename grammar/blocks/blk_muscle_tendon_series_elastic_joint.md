---
id: blk_muscle_tendon_series_elastic_joint
name: Muscle-tendon series elastic joint
organism: Vertebrata limb muscle-tendon unit (e.g. Homo sapiens finger flexors)
structure: 'A vertebrate motor unit is not bolted straight to bone: the contractile
  fibres end in a collagenous tendon and elastic aponeurosis stretched in series with
  the fibres before the load is reached. The printed analogue is a monolithic spiral
  torsional spring, 70 mm outside diameter by 25 mm inside, sitting between a Dynamixel
  MX-28 output horn and the rigid link of the joint.'
function: 'The series tendon is the limb''s shock absorber and its force gauge: it
  lengthens under load so a joint can yield to an unexpected push, and the strain
  it carries reports muscle force to proprioceptors without a separate sensor. In
  the printed joint the same element gives hardware-level compliance for safe contact
  and returns a linear torque estimate from its own angular deformation.'
mechanism: 'Rotation Hooke''s law: torque equals spring stiffness times angular deflection,
  so a deliberately low stiffness (target 0.064 Nm/degree, measured 0.066, FEA 0.0656)
  keeps transmitted torque under the servo''s experimentally determined maximum of
  0.64 Nm (peak torque times a 0.7 safety factor) while capping deflection at 10 degrees.
  Motor angle plus spring angle equals true arm angle, and spring deflection read
  on a 0.3-degree-resolution encoder is the torque signal, so the controller drops
  from position tracking into torque compensation once a threshold is crossed. The
  TPU''s own viscoelasticity (Young''s modulus 26 MPa, Poisson 0.48, 1220 kg/m3) is
  a passive low-pass filter that stops that mode switch from ringing.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence:
- Torsional series elastic spring for a Dynamixel MX-28 based arm joint, TPU, FDM
  on an Ender 3 V2 with 0.4 mm nozzle, 0.2 mm layers, 3 wall lines, 50% grid infill,
  230 C nozzle / 25 C bed, Hidalgo Pisco et al. 2026
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: spring_external_diameter
  min: 70
  max: 70
  unit: mm
  note: value as built; scales down with the Dynamixel flange
- name: spring_inner_diameter
  min: 25
  max: 25
  unit: mm
  note: bore for the output shaft/horn stack
- name: number_of_spires
  min: 6
  max: 10
  unit: count
  note: design sweep, step 1; Model 2 beat Model 1 on stress concentration at the
    coil roots
- name: coil_thickness
  min: 2
  max: 4
  unit: mm
  note: design sweep, step 0.4 mm
- name: torsional_stiffness
  min: 0.064
  max: 0.066
  unit: Nm/degree
  note: target to measured; FEA matched experiment within 3%, gap attributed to FDM
    anisotropy
- name: max_angular_deflection
  min: 10
  max: 10
  unit: degree
  note: operational limit at maximum output torque; response linear (R2 > 0.99) across
    it
- name: layer_height
  min: 0.2
  max: 0.2
  unit: mm
  note: 0.4 mm nozzle, 3 walls, 50% grid infill
- name: tpu_youngs_modulus
  min: 26
  max: 26
  unit: MPa
  note: manufacturer value used in FEA; Poisson 0.48
references:
- doi: null
  arxiv: '2609.19367'
  title: Design and Experimental Validation of a 3D Printed Torsional Series Elastic
    Actuator for Safe Human Robot Interaction
  year: 2026
  resolved: true
- doi: null
  arxiv: '2011.00523'
  title: Bruce -- Design and Development of a Dynamic Hexapod Robot
  year: 2020
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.9
status: merged
restricted: false
notes: 'Overlap: repeats the mechanism of dxl_joint and dxl_wrist (both status pending_drawing
  with empty sources) but is the first card in this seed that supplies FDM evidence
  and a full parameter set for a Dynamixel-scale compliant joint; also adjacent to
  flexure (a monolithic hinge vs. this spiral spring, which buys measurable deflection
  for torque estimation). It is a stiffness-switching-adjacent element but is not
  variable, so it does not duplicate jamming_string. print_scale_mm is taken directly
  from the source''s printed part (70 mm OD, 25 mm bore), not scaled by me; for a
  fingertip joint the OD would need to shrink and the spire count/thickness ranges
  are the levers. Caveat: both sources are robotics papers that report no anatomical
  measurement, so bio_scale_mm [15, 60] mm is my own estimate for the tendon-plus-aponeurosis
  unit crossing one human finger joint, and the biological framing is my abstraction,
  not a claim from the cited texts.'
provenance:
  query: series elastic actuator printed
  seed: s167
  source: arxiv
  worker: s167
  batch: 1
---

# Muscle-tendon series elastic joint

Organism: Vertebrata limb muscle-tendon unit (e.g. Homo sapiens finger flexors).

Structure. A vertebrate motor unit is not bolted straight to bone: the contractile fibres end in a collagenous tendon and elastic aponeurosis stretched in series with the fibres before the load is reached. The printed analogue is a monolithic spiral torsional spring, 70 mm outside diameter by 25 mm inside, sitting between a Dynamixel MX-28 output horn and the rigid link of the joint.

Function. The series tendon is the limb's shock absorber and its force gauge: it lengthens under load so a joint can yield to an unexpected push, and the strain it carries reports muscle force to proprioceptors without a separate sensor. In the printed joint the same element gives hardware-level compliance for safe contact and returns a linear torque estimate from its own angular deformation.

Mechanism. Rotation Hooke's law: torque equals spring stiffness times angular deflection, so a deliberately low stiffness (target 0.064 Nm/degree, measured 0.066, FEA 0.0656) keeps transmitted torque under the servo's experimentally determined maximum of 0.64 Nm (peak torque times a 0.7 safety factor) while capping deflection at 10 degrees. Motor angle plus spring angle equals true arm angle, and spring deflection read on a 0.3-degree-resolution encoder is the torque signal, so the controller drops from position tracking into torque compensation once a threshold is crossed. The TPU's own viscoelasticity (Young's modulus 26 MPa, Poisson 0.48, 1220 kg/m3) is a passive low-pass filter that stops that mode switch from ringing.

Scale: organism 15 to 60 mm; proposed brick 25 to 70 mm.

FDM evidence:
- Torsional series elastic spring for a Dynamixel MX-28 based arm joint, TPU, FDM on an Ender 3 V2 with 0.4 mm nozzle, 0.2 mm layers, 3 wall lines, 50% grid infill, 230 C nozzle / 25 C bed, Hidalgo Pisco et al. 2026

References:
- Design and Experimental Validation of a 3D Printed Torsional Series Elastic Actuator for Safe Human Robot Interaction (2026), arXiv:2609.19367
- Bruce -- Design and Development of a Dynamic Hexapod Robot (2020), arXiv:2011.00523

Notes. Overlap: repeats the mechanism of dxl_joint and dxl_wrist (both status pending_drawing with empty sources) but is the first card in this seed that supplies FDM evidence and a full parameter set for a Dynamixel-scale compliant joint; also adjacent to flexure (a monolithic hinge vs. this spiral spring, which buys measurable deflection for torque estimation). It is a stiffness-switching-adjacent element but is not variable, so it does not duplicate jamming_string. print_scale_mm is taken directly from the source's printed part (70 mm OD, 25 mm bore), not scaled by me; for a fingertip joint the OD would need to shrink and the spire count/thickness ranges are the levers. Caveat: both sources are robotics papers that report no anatomical measurement, so bio_scale_mm [15, 60] mm is my own estimate for the tendon-plus-aponeurosis unit crossing one human finger joint, and the biological framing is my abstraction, not a claim from the cited texts.
