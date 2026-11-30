---
id: blk_propagating_bend_wave_to_the_tip
name: Propagating bend wave to the tip
organism: Octopus vulgaris / Octopus rubescens (coleoid cephalopod arms)
structure: A boneless arm, thickest at the base and tapering uniformly to the tip,
  built of off-axis longitudinal muscle masses around a central nerve cord with transverse
  sheets between them. Liu 2026 split the same cone into six serially connected soft
  bending segments, each carrying three chambers, one ventral and two dorsal.
function: 'It delivers the reach to a target without computing the arm''s whole shape:
  a bend made near the base travels distally until the tip arrives at the prey or
  surface. Liu''s robot used the same travelling bend to approach and retrieve floating
  objects in open water and inside confined spaces.'
mechanism: Longitudinal muscle shortening on one side becomes a local bend because
  transverse muscle resists the axial compression that would otherwise smear the strain
  along the arm. Firing dorsal and ventral groups proximal-to-distal with a fixed
  phase lag hands the bend from segment to segment, so three numbers (amplitude, phase
  lag, activation rate) steer the whole reach. Keeping only two segments bent at once
  makes each segment travel mainly along its own axis, which is why it beat a uniform
  sweep at equal energy.
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- servo
- passive
parameters:
- name: number of bending segments in the arm
  min: 6
  max: 6
  unit: count
  note: 'Liu 2026 platform: six serially connected soft bending segments; Tekinalp
    2023 model the same arm as continuous.'
- name: actuator length change amplitude over initial segment length
  min: 1.0
  max: 1.8
  unit: ratio
  note: Stated as bounded by the physical limits of the soft segments; total arm length
    grows linearly with this amplitude.
- name: proximal-to-distal actuation taper
  min: 0.47
  max: 1.0
  unit: ratio
  note: 'From A_i = (1.1058 - 0.1057 i) A, which equalises peak curvature per joint:
    1.0 at segment 1 down to 0.47 at segment 6.'
- name: segments bent simultaneously
  min: 1
  max: 2
  unit: count
  note: Liu caps it at two to keep the frontal envelope small and to prevent self-contact.
- name: within-segment phase lag between ventral and dorsal activation
  min: null
  max: null
  unit: time units (model-specific)
  note: Reported run uses strain-rate factor -48 and phase shift 8; end-effector pitch
    rises with the lag and propagation time falls with rate. No physical units given.
- name: cone taper angle of the arm
  min: 1.5
  max: 1.5
  unit: deg
  note: Liu's 1100 mm arm, 77 mm proximal to 24 mm distal diameter. Tekinalp use a
    different convention (tapering angle 87 deg) for the 200 mm biological arm.
- name: drag anisotropy, perpendicular over tangential coefficient
  min: 30.8
  max: 30.8
  unit: ratio
  note: cper 1.1085 versus ctan 0.0360, fitted by towing one segment on a rail; this
    is why axial propagation is cheap and a sweep is not.
- name: arm base diameter
  min: 24
  max: 77
  unit: mm
  note: 24 mm base for the O. rubescens model arm (Tekinalp 2023), 77 mm proximal
    diameter for Liu's robot.
references:
- doi: 10.1038/s44182-025-00066-9
  arxiv: null
  title: Underwater soft arm grasping with simplified control using octopus-inspired
    bending propagation
  year: 2026
  resolved: true
- doi: 10.1038/s41598-020-77873-7
  arxiv: null
  title: Octopus arms exhibit exceptional flexibility
  year: 2020
  resolved: true
- doi: 10.48550/arxiv.2304.08413
  arxiv: null
  title: Topology, dynamics, and control of an octopus-analog muscular hydrostat
  year: 2023
  resolved: true
- doi: 10.1109/robio.2009.4913126
  arxiv: null
  title: Octopus-inspired grasp-synergies for continuum manipulators
  year: 2009
  resolved: true
- doi: 10.13189/ujme.2014.020603
  arxiv: null
  title: 'Continuum Arm Robotic Manipulator: A Review'
  year: 2014
  resolved: true
tags:
- grasp
- wrap
- reach
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: shares the tapered continuum appendage with blk_log_spiral (log_spiral
  brick, octopus arm and elephant trunk via SpiRobs) and with the taper brick, which
  also cites blk_log_spiral; this card adds the propagation control law (three inputs,
  phase-lagged) and measured drag anisotropy rather than spiral geometry. Print scale:
  Liu''s arm is 1100 mm, far outside a brick, so one bending segment is sized at about
  40 mm and a three-to-four segment finger up to 150 mm, keeping the source''s segment
  slenderness and 1.5 deg cone instead of its absolute size. NO PRINT EVIDENCE: Liu''s
  platform is silicone pneumatic artificial muscles and the text never states a printing
  process, so both evidence lists are empty. McMahan 2009 (grasp-synergies on the
  9-DOF Octarm) is cited as the control-layer mapping of this wave onto a few operator
  inputs, which is what a gripper firmware needs; Singh 2014 is review-level background
  on discrete versus continuum arms. Doubt: a tendon-driven printed version of the
  wave is straightforward, a multi-chamber FDM pneumatic version is where the sealing
  risk sits, hence 0.65 and not higher.'
provenance:
  query: octopus arm bending wrapping kinematics
  seed: s002
  source: openalex
  worker: s002
  batch: 1
---

# Propagating bend wave to the tip

Organism: Octopus vulgaris / Octopus rubescens (coleoid cephalopod arms).

Structure. A boneless arm, thickest at the base and tapering uniformly to the tip, built of off-axis longitudinal muscle masses around a central nerve cord with transverse sheets between them. Liu 2026 split the same cone into six serially connected soft bending segments, each carrying three chambers, one ventral and two dorsal.

Function. It delivers the reach to a target without computing the arm's whole shape: a bend made near the base travels distally until the tip arrives at the prey or surface. Liu's robot used the same travelling bend to approach and retrieve floating objects in open water and inside confined spaces.

Mechanism. Longitudinal muscle shortening on one side becomes a local bend because transverse muscle resists the axial compression that would otherwise smear the strain along the arm. Firing dorsal and ventral groups proximal-to-distal with a fixed phase lag hands the bend from segment to segment, so three numbers (amplitude, phase lag, activation rate) steer the whole reach. Keeping only two segments bent at once makes each segment travel mainly along its own axis, which is why it beat a uniform sweep at equal energy.

Scale: organism 24 to 200 mm; proposed brick 40 to 150 mm.

References:
- Underwater soft arm grasping with simplified control using octopus-inspired bending propagation (2026), doi:10.1038/s44182-025-00066-9
- Octopus arms exhibit exceptional flexibility (2020), doi:10.1038/s41598-020-77873-7
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413
- Octopus-inspired grasp-synergies for continuum manipulators (2009), doi:10.1109/robio.2009.4913126
- Continuum Arm Robotic Manipulator: A Review (2014), doi:10.13189/ujme.2014.020603

Notes. OVERLAP: shares the tapered continuum appendage with blk_log_spiral (log_spiral brick, octopus arm and elephant trunk via SpiRobs) and with the taper brick, which also cites blk_log_spiral; this card adds the propagation control law (three inputs, phase-lagged) and measured drag anisotropy rather than spiral geometry. Print scale: Liu's arm is 1100 mm, far outside a brick, so one bending segment is sized at about 40 mm and a three-to-four segment finger up to 150 mm, keeping the source's segment slenderness and 1.5 deg cone instead of its absolute size. NO PRINT EVIDENCE: Liu's platform is silicone pneumatic artificial muscles and the text never states a printing process, so both evidence lists are empty. McMahan 2009 (grasp-synergies on the 9-DOF Octarm) is cited as the control-layer mapping of this wave onto a few operator inputs, which is what a gripper firmware needs; Singh 2014 is review-level background on discrete versus continuum arms. Doubt: a tendon-driven printed version of the wave is straightforward, a multi-chamber FDM pneumatic version is where the sealing risk sits, hence 0.65 and not higher.
