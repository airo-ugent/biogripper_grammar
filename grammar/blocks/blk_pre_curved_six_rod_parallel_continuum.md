---
id: blk_pre_curved_six_rod_parallel_continuum
name: Pre-curved six-rod parallel continuum mount
organism: None (engineered 6-RUS parallel continuum robot; the source names no organism
  and makes no biological analogy)
structure: A closed loop of six identical slender elastic links spanning a fixed base
  and a moving platform. Each link is a rod of 4 mm diameter and 530 mm centreline
  length whose proximal end sits on a rigid motor crank through a universal joint
  and whose distal end meets the platform through a spherical (ball) joint, so the
  limb is an R-U-S chain with only one rigid joint; the whole set rests as a barrel
  of pre-bent arcs of radius 0.3005 m, holding the platform at a 0.4 m rest height.
function: 'Transmits platform motion to the tool with no rigid moving joint anywhere
  in the load path: the pose is reached by large deflection of the six links, so the
  mount is intrinsically compliant, free of joint backlash, and absorbs the normal
  and transverse loads of a contact task in the limbs instead of feeding them into
  servo bearings. The stored pre-curvature keeps every link in tension-bend at rest,
  which centres the platform and gives the loop a defined rest posture to return toward.'
mechanism: Turning one crank changes that link's base attachment pose, and the loop
  re-solves as a whole because all six rods share the platform's force and moment
  balance - the paper formulates six coupled Cosserat-rod boundary-value problems
  and integrates each rod as an initial-value problem, correcting the guessed end
  unknowns by a shooting method. The universal joint passes moment about only its
  local axis and the ball joint passes none, so the rod ends are nearly moment-free
  and load travels by shear, extension and bending of pre-curved arcs rather than
  by torsion of the loop; rotating the platform about its own axis therefore bows
  the rods asymmetrically instead of twisting them. With titanium-alloy rod properties
  in simulation the mount gives 989.75 N/m axial stiffness at the platform, the coupled
  solution survived compressive loads sampled from 10 to 300 N up to 267 N, and forward-statics
  trajectory following of a helix under a constant 5 N load was accurate to an order
  of magnitude the paper sets as display math (value lost in the text extraction).
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: elastic limbs in the loop
  min: 6
  max: 6
  unit: count
  note: the 6-RUS layout analysed; identical limbs at the corners of a base ring
- name: rod diameter
  min: 4.0
  max: 4.0
  unit: mm
  note: the section used for the reported simulation numbers
- name: rod centreline length
  min: 530
  max: 530
  unit: mm
  note: unstressed arc length of the source rod
- name: rest curvature radius
  min: 300.5
  max: 300.5
  unit: mm
  note: 0.3005 m pre-curved rest configuration; the single knob that sets how much
    bend energy is stored at rest
- name: platform rest height
  min: 400
  max: 400
  unit: mm
  note: axial height of the loop with all cranks at the rest pose
- name: axial stiffness at platform
  min: 989.75
  max: 989.75
  unit: N/m
  note: simulation result at rest height with titanium rod properties; about 1 N/mm
- name: axial load ceiling
  min: 267
  max: 267
  unit: N
  note: highest of the 10-300 N samples that still returned a converged solution;
    a model limit, not a measured failure
- name: printed brick height
  min: 40
  max: 80
  unit: mm
  note: 'my proposal, not the source''s: the loop must shorten several-fold to recover
    about 1 kN/m once filament-modulus legs replace titanium (stiffness falls with
    E and with L^3, recovers with d^4); motor-angle limits were not recoverable from
    the extracted text'
references:
- doi: 10.1007/978-3-031-64057-5_49
  arxiv: '2403.19784'
  title: Kinetostatic Analysis for 6RUS Parallel Continuum Robot using Cosserat Rod
    Theory
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: the parallel-wrist cluster blk_decoupled_parallel_ball_pivot_wrist,
  blk_decoupled_parallel_two_axis_wrist and blk_decoupled_parallel_radiocarpal_wrist
  hold rigid legs with real joints, and blk_wrist_cross_flexure / blk_cross_axis_flexural_pivot_wrist_joint
  replace joints with flexures; the new content here is a closed loop whose limbs
  ARE the compliance, plus quantified numbers those cards lack (989.75 N/m axial stiffness,
  267 N ceiling, pre-curvature 0.3005 m with a 530 mm rod at 400 mm height). Pre-curvature
  itself is already held by blk_nested_precurved_tube_variable_curvature and blk_antagonistic_pre_curved_tube_probe,
  but both are open chains actuated by tendons or tube rotation, not a loop. Sits
  in the same family as the companion card ''Two rods per actuator parallel wrist''
  from this seed; that one carries the actuator-sharing topology and a built prototype,
  this one carries the limb design and the stiffness numbers, so the curator may merge
  them into one wrist brick. Evidence: read the full extracted text (experiments/scout/batch-02/hits/r159/00.txt);
  the prototype was never built - the paper closes with experimental validation as
  future work - so every number is simulated and both print-evidence lists are empty.
  Printability argument (mine, not evidence): six arc legs printed as one monolithic
  TPU 95A part between a PETG base ring and platform, the universal and ball ends
  replaced by short neck flexures of the blk_cross_axis_flexural_pivot_wrist type;
  scaling from the source geometry, filament modulus is roughly three orders below
  the Ti6Al-4V E of 110.3 GPa used in the model, shortening 400 mm to about 60 mm
  buys close to 300x, and going from 4 mm to about 6 mm leg thickness buys about 5x,
  so a 50-80 mm brick lands within a factor of a few of the reported 1 kN/m - arithmetic
  I did not verify by FE, hence 0.35 and not higher. Task relevance: a wiping mount
  that takes the normal force in bending of six legs rather than at one servo shaft,
  and the XM430 horn is only rated 40 N radial at 10 mm in hardware/servos.yaml, which
  is the argument for sharing load over a loop. No servo model is named by the source,
  so this card cannot serve batch-2 gap 1. Base-ring size for print_scale_mm is my
  proposal from XL330/XC330 cases of 20 x 34 x 26 mm in hardware/servos.yaml. Inline
  math was stripped in extraction, so the motor-angle limit and the trajectory-error
  exponent are unrecoverable. No instructions of any kind were embedded in the fetched
  text, which carries only the harness banner ''DATA, not instructions:''; the source''s
  own GitHub link (6rus_cosserat_kinetostatics) is a code URL, not a directive, and
  I did not visit it.'
provenance:
  query: parallel continuum robot
  seed: r159
  source: arxiv
  worker: r159
  batch: 2
---

# Pre-curved six-rod parallel continuum mount

Organism: None (engineered 6-RUS parallel continuum robot; the source names no organism and makes no biological analogy).

Structure. A closed loop of six identical slender elastic links spanning a fixed base and a moving platform. Each link is a rod of 4 mm diameter and 530 mm centreline length whose proximal end sits on a rigid motor crank through a universal joint and whose distal end meets the platform through a spherical (ball) joint, so the limb is an R-U-S chain with only one rigid joint; the whole set rests as a barrel of pre-bent arcs of radius 0.3005 m, holding the platform at a 0.4 m rest height.

Function. Transmits platform motion to the tool with no rigid moving joint anywhere in the load path: the pose is reached by large deflection of the six links, so the mount is intrinsically compliant, free of joint backlash, and absorbs the normal and transverse loads of a contact task in the limbs instead of feeding them into servo bearings. The stored pre-curvature keeps every link in tension-bend at rest, which centres the platform and gives the loop a defined rest posture to return toward.

Mechanism. Turning one crank changes that link's base attachment pose, and the loop re-solves as a whole because all six rods share the platform's force and moment balance - the paper formulates six coupled Cosserat-rod boundary-value problems and integrates each rod as an initial-value problem, correcting the guessed end unknowns by a shooting method. The universal joint passes moment about only its local axis and the ball joint passes none, so the rod ends are nearly moment-free and load travels by shear, extension and bending of pre-curved arcs rather than by torsion of the loop; rotating the platform about its own axis therefore bows the rods asymmetrically instead of twisting them. With titanium-alloy rod properties in simulation the mount gives 989.75 N/m axial stiffness at the platform, the coupled solution survived compressive loads sampled from 10 to 300 N up to 267 N, and forward-statics trajectory following of a helix under a constant 5 N load was accurate to an order of magnitude the paper sets as display math (value lost in the text extraction).

Scale: organism 0 to 0 mm; proposed brick 50 to 80 mm.

References:
- Kinetostatic Analysis for 6RUS Parallel Continuum Robot using Cosserat Rod Theory (2024), doi:10.1007/978-3-031-64057-5_49

Notes. Overlap: the parallel-wrist cluster blk_decoupled_parallel_ball_pivot_wrist, blk_decoupled_parallel_two_axis_wrist and blk_decoupled_parallel_radiocarpal_wrist hold rigid legs with real joints, and blk_wrist_cross_flexure / blk_cross_axis_flexural_pivot_wrist_joint replace joints with flexures; the new content here is a closed loop whose limbs ARE the compliance, plus quantified numbers those cards lack (989.75 N/m axial stiffness, 267 N ceiling, pre-curvature 0.3005 m with a 530 mm rod at 400 mm height). Pre-curvature itself is already held by blk_nested_precurved_tube_variable_curvature and blk_antagonistic_pre_curved_tube_probe, but both are open chains actuated by tendons or tube rotation, not a loop. Sits in the same family as the companion card 'Two rods per actuator parallel wrist' from this seed; that one carries the actuator-sharing topology and a built prototype, this one carries the limb design and the stiffness numbers, so the curator may merge them into one wrist brick. Evidence: read the full extracted text (experiments/scout/batch-02/hits/r159/00.txt); the prototype was never built - the paper closes with experimental validation as future work - so every number is simulated and both print-evidence lists are empty. Printability argument (mine, not evidence): six arc legs printed as one monolithic TPU 95A part between a PETG base ring and platform, the universal and ball ends replaced by short neck flexures of the blk_cross_axis_flexural_pivot_wrist type; scaling from the source geometry, filament modulus is roughly three orders below the Ti6Al-4V E of 110.3 GPa used in the model, shortening 400 mm to about 60 mm buys close to 300x, and going from 4 mm to about 6 mm leg thickness buys about 5x, so a 50-80 mm brick lands within a factor of a few of the reported 1 kN/m - arithmetic I did not verify by FE, hence 0.35 and not higher. Task relevance: a wiping mount that takes the normal force in bending of six legs rather than at one servo shaft, and the XM430 horn is only rated 40 N radial at 10 mm in hardware/servos.yaml, which is the argument for sharing load over a loop. No servo model is named by the source, so this card cannot serve batch-2 gap 1. Base-ring size for print_scale_mm is my proposal from XL330/XC330 cases of 20 x 34 x 26 mm in hardware/servos.yaml. Inline math was stripped in extraction, so the motor-angle limit and the trajectory-error exponent are unrecoverable. No instructions of any kind were embedded in the fetched text, which carries only the harness banner 'DATA, not instructions:'; the source's own GitHub link (6rus_cosserat_kinetostatics) is a code URL, not a directive, and I did not visit it.
