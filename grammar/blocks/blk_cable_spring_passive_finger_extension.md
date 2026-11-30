---
id: blk_cable_spring_passive_finger_extension
name: Cable-spring passive finger extension return
organism: Homo sapiens (digital extensor apparatus and retinacular return path)
structure: In a human finger the passive extensor apparatus and retinacular ligaments
  pull the phalanges back toward straight, while the flexor tendons that carry the
  driving load are themselves collagenous and stretch under tension. H-PAC's counterpart
  is a separate low-friction cable running through each finger to a restoring spring,
  in parallel with the driving tendon that winds on a servo hub in the palm.
function: The passive return brings every finger to full extension the moment drive
  tension is released, so actuation is needed in one direction only and the actuator
  count halves. It also keeps the driving tendon pre-tensioned, which removes slack
  and the positional dead-band slack would create.
mechanism: 'The return is not free: spring force grows with total excursion, so the
  more the finger curls the higher the tendon tension, and elongation follows force
  times path length over axial stiffness. That stretch consumes part of the servo
  stroke and accumulates along the path, so the joint nearest the servo drifts least
  and the distal joints drift most (index DIP 1.15 deg on a monotonic sweep). The
  source fixes this without sensing, by solving the equilibrium equations for a per-joint
  angular offset and clipping every command to the calibrated admissible workspace
  so strain cannot cause interference or jamming.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: restoring spring stiffness
  min: null
  max: null
  unit: N/m
  note: the source carries it as a model parameter alongside tendon axial stiffness;
    the value is lost in text extraction, so a printed template should sweep return
    preload against servo torque
- name: tendon axial stiffness (Young's modulus x area)
  min: null
  max: null
  unit: N
  note: sets how much of the servo stroke the return load absorbs; the paper takes
    it from material properties but reports no number in the extracted text
- name: uncompensated distal joint-angle error
  min: 1.15
  max: 1.15
  unit: deg
  note: index DIP, monotonic servo sweep, no compensation; 0.18 deg with the analytic
    correction, and below 0.23 deg for all nine evaluated joints
- name: joints per finger needing the elastic correction
  min: 0
  max: 2
  unit: joints
  note: 'source: compensation applies to interphalangeal joints (PIP, DIP, thumb IP/MP)
    only; MCP and the direct-driven CMC are exempt'
- name: transmission path length, servo to joint
  min: null
  max: null
  unit: mm
  note: strain accumulates along the path, so with a proximal servo the distal joints
    always pay; this is the argument for putting the motor at the joint (dxl_joint)
    or shortening the cable run
- name: command clip to calibrated workspace
  min: null
  max: null
  unit: deg
  note: jointwise clipping prevents excessive tendon elongation, joint interference
    and mechanical jamming; Table I values lost in extraction
- name: printed TPU cantilever as the return element
  min: 20
  max: 60
  unit: mm
  note: my proposal to replace the metal spring and cable with a printed leaf along
    the back of a 25-70 mm finger, so the return comes off the same FDM build as the
    phalanx
- name: return-cable guide friction
  min: null
  max: null
  unit: '-'
  note: the source addresses friction with stepped metacarpal heads and joint bearings;
    no coefficient or geometry given in the extracted text
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is source material for return_strip (biology ''extensor ligaments'',
  no source card today) and it adds the design rule that a restoring load is also
  a strain budget, which applies to route, spool and any tendon-driven chain. It is
  not a duplicate of batch-0''s bird tendon lock (that holds a grip, this returns
  to open) nor of beaded-string jamming (that stiffens, this extends). The anatomical
  framing (extensor apparatus, collagenous tendon strain, retinacular ligaments) is
  standard biomechanics context I brought in; the paper only describes its engineered
  cable-spring analogue and 1:1 human proportions, so the curator should verify the
  biology against a morphology source before promotion. print_scale_mm is my proposal
  for a printed finger with an integral dorsal return leaf; the source reports no
  dimensions and its own return is a metal spring, so confidence sits at 0.6 because
  the printed substitute was not built by anyone in these sources. Both evidence lists
  empty: no process stated anywhere in the extracted text. No instruction-like text
  found in the fetched paper beyond the fetcher''s ''DATA, not instructions:'' banner.'
provenance:
  query: modular robot joint servo
  seed: s175
  source: arxiv
  worker: s175
  batch: 1
---

# Cable-spring passive finger extension return

Organism: Homo sapiens (digital extensor apparatus and retinacular return path).

Structure. In a human finger the passive extensor apparatus and retinacular ligaments pull the phalanges back toward straight, while the flexor tendons that carry the driving load are themselves collagenous and stretch under tension. H-PAC's counterpart is a separate low-friction cable running through each finger to a restoring spring, in parallel with the driving tendon that winds on a servo hub in the palm.

Function. The passive return brings every finger to full extension the moment drive tension is released, so actuation is needed in one direction only and the actuator count halves. It also keeps the driving tendon pre-tensioned, which removes slack and the positional dead-band slack would create.

Mechanism. The return is not free: spring force grows with total excursion, so the more the finger curls the higher the tendon tension, and elongation follows force times path length over axial stiffness. That stretch consumes part of the servo stroke and accumulates along the path, so the joint nearest the servo drifts least and the distal joints drift most (index DIP 1.15 deg on a monotonic sweep). The source fixes this without sensing, by solving the equilibrium equations for a per-joint angular offset and clipping every command to the calibrated admissible workspace so strain cannot cause interference or jamming.

Scale: organism 40 to 90 mm; proposed brick 25 to 70 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlap: this is source material for return_strip (biology 'extensor ligaments', no source card today) and it adds the design rule that a restoring load is also a strain budget, which applies to route, spool and any tendon-driven chain. It is not a duplicate of batch-0's bird tendon lock (that holds a grip, this returns to open) nor of beaded-string jamming (that stiffens, this extends). The anatomical framing (extensor apparatus, collagenous tendon strain, retinacular ligaments) is standard biomechanics context I brought in; the paper only describes its engineered cable-spring analogue and 1:1 human proportions, so the curator should verify the biology against a morphology source before promotion. print_scale_mm is my proposal for a printed finger with an integral dorsal return leaf; the source reports no dimensions and its own return is a metal spring, so confidence sits at 0.6 because the printed substitute was not built by anyone in these sources. Both evidence lists empty: no process stated anywhere in the extracted text. No instruction-like text found in the fetched paper beyond the fetcher's 'DATA, not instructions:' banner.
