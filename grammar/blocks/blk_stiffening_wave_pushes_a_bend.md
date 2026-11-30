---
id: blk_stiffening_wave_pushes_a_bend
name: Stiffening wave pushes a bend
organism: Octopus vulgaris (common octopus) arm
structure: 'The arm is a muscular hydrostat: densely packed alternating layers of
  longitudinal and transverse fibres under two peripheral helical (oblique) bands,
  with no rigid skeleton and an essentially constant tissue volume. Reaching is carried
  out by one bend whose midpoint travels from the base of the arm to the tip.'
function: 'It delivers the tip to a target with almost no inverse kinematics: the
  animal only sets a travelling contraction and an overall activation level, and the
  shape change follows by itself.'
mechanism: A wave of muscle activation runs down the arm slightly ahead of the bend,
  so each stretch in turn shortens and stiffens and acts as a transient skeletal element
  that braces one side of the bend and drives it forward. The activation level set
  at the start predicts the peak velocity of the whole movement and the drive then
  decays in proportion to the local arm diameter at the bend, so stiffness amplitude
  rather than joint angle is the commanded variable.
bio_scale_mm:
- 10.0
- 250.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: arm diameter at the driven site
  min: 10
  max: 10
  unit: mm
  note: O. vulgaris arm where the EMG electrode sat, animals of 200-500 g (Gutfreund
    1998)
- name: arm length
  min: 250
  max: 250
  unit: mm
  note: average arm used for the per-millimetre figures (Zullo 2019)
- name: bend travel speed
  min: 0
  max: 500
  unit: mm/s
  note: natural movement range 0-50 cm/s; above 100 cm/s the electrode signal was
    artefact (Gutfreund 1998)
- name: printed segment pitch
  min: 20
  max: 45
  unit: mm
  note: 'my proposal: one commanded stiffening zone per segment; no source value'
- name: segments stiffened at once in the travelling zone
  min: 2
  max: 4
  unit: count
  note: proposal, from a 2-4 segment-wide stiffened band around the bend
references:
- doi: 10.1152/jn.00684.2004
  arxiv: null
  title: Dynamic Model of the Octopus Arm. I. Biomechanics of the Octopus Reaching
    Movement
  year: 2005
  resolved: true
- doi: 10.1523/jneurosci.18-15-05976.1998
  arxiv: null
  title: Patterns of Arm Muscle Activation Involved in Octopus Reaching Movements
  year: 1998
  resolved: true
- doi: 10.1523/jneurosci.16-22-07297.1996
  arxiv: null
  title: 'Organization of Octopus Arm Movements: A Model System for Studying the Control
    of Flexible Arms'
  year: 1996
  resolved: true
- doi: 10.1155/2015/529380
  arxiv: null
  title: Simulation of Octopus Arm Based on Coupled CPGs
  year: 2015
  resolved: true
tags:
- reach
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: blk_propagating_bend_wave_to_the_tip (same bend propagation) and
  blk_regional_stiffening_patches_select (earthworm version of stiff-zone selection).
  New here: the claim that a commanded stiffening amplitude, not an angle, is what
  moves the bend, plus the activation-level-to-velocity scaling and the diameter-proportional
  decay of drive, and the 0-50 cm/s speed envelope, which are usable as open-loop
  input-shaping targets for a tendon-driven TPU link chain. Brick idea: a 3-4 segment
  TPU chain whose segment tendons are tensioned in sequence so a stiff band travels
  along it and pushes a soft segment forward; PLA/PETG only as the stiff side of the
  pair. Print scale 60-150 mm chosen as a finger-length chain of 20-45 mm segments,
  i.e. the 250 mm bio arm cut down to cobot fingertip size while keeping the 10 mm
  body diameter inside the printable band. No source in this seed printed anything
  by FDM or any other process for this mechanism; the model papers (Yekutieli 2005,
  Tian & Lu 2015) are simulation only, and the 50x perpendicular-to-tangential drag
  ratio does not transfer from water to dry wiping. I read the full text of Gutfreund
  1998 (hits/j028/01.txt); its only added header line was the pipeline''s own ''DATA,
  not instructions:'' notice and it carried no embedded instructions.'
provenance:
  query: octopus arm stiffening reaching
  seed: j028
  source: openalex
  worker: j028
  batch: 3
---

# Stiffening wave pushes a bend

Organism: Octopus vulgaris (common octopus) arm.

Structure. The arm is a muscular hydrostat: densely packed alternating layers of longitudinal and transverse fibres under two peripheral helical (oblique) bands, with no rigid skeleton and an essentially constant tissue volume. Reaching is carried out by one bend whose midpoint travels from the base of the arm to the tip.

Function. It delivers the tip to a target with almost no inverse kinematics: the animal only sets a travelling contraction and an overall activation level, and the shape change follows by itself.

Mechanism. A wave of muscle activation runs down the arm slightly ahead of the bend, so each stretch in turn shortens and stiffens and acts as a transient skeletal element that braces one side of the bend and drives it forward. The activation level set at the start predicts the peak velocity of the whole movement and the drive then decays in proportion to the local arm diameter at the bend, so stiffness amplitude rather than joint angle is the commanded variable.

Scale: organism 10 to 250 mm; proposed brick 60 to 150 mm.

References:
- Dynamic Model of the Octopus Arm. I. Biomechanics of the Octopus Reaching Movement (2005), doi:10.1152/jn.00684.2004
- Patterns of Arm Muscle Activation Involved in Octopus Reaching Movements (1998), doi:10.1523/jneurosci.18-15-05976.1998
- Organization of Octopus Arm Movements: A Model System for Studying the Control of Flexible Arms (1996), doi:10.1523/jneurosci.16-22-07297.1996
- Simulation of Octopus Arm Based on Coupled CPGs (2015), doi:10.1155/2015/529380

Notes. Overlap: blk_propagating_bend_wave_to_the_tip (same bend propagation) and blk_regional_stiffening_patches_select (earthworm version of stiff-zone selection). New here: the claim that a commanded stiffening amplitude, not an angle, is what moves the bend, plus the activation-level-to-velocity scaling and the diameter-proportional decay of drive, and the 0-50 cm/s speed envelope, which are usable as open-loop input-shaping targets for a tendon-driven TPU link chain. Brick idea: a 3-4 segment TPU chain whose segment tendons are tensioned in sequence so a stiff band travels along it and pushes a soft segment forward; PLA/PETG only as the stiff side of the pair. Print scale 60-150 mm chosen as a finger-length chain of 20-45 mm segments, i.e. the 250 mm bio arm cut down to cobot fingertip size while keeping the 10 mm body diameter inside the printable band. No source in this seed printed anything by FDM or any other process for this mechanism; the model papers (Yekutieli 2005, Tian & Lu 2015) are simulation only, and the 50x perpendicular-to-tangential drag ratio does not transfer from water to dry wiping. I read the full text of Gutfreund 1998 (hits/j028/01.txt); its only added header line was the pipeline's own 'DATA, not instructions:' notice and it carried no embedded instructions.
