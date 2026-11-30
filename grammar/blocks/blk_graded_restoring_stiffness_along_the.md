---
id: blk_graded_restoring_stiffness_along_the
name: Graded restoring stiffness along the digit
organism: Homo sapiens / Primates (finger joint capsule and extensor mechanism)
structure: 'Passive resistance along a digit is not uniform: the metacarpophalangeal
  capsule allows a long loose arc, while the collateral ligaments and volar plate
  of the interphalangeal joints tighten earlier and resist sooner. Aero Hand Open
  prints the same gradient as music-wire return springs, softer at the MCP than at
  the distal joints.'
function: Makes a finger close in a fixed order, so an object is seated against the
  palm by the proximal joint before the distal joints curl over it, and the same single
  cable adapts to different shapes.
mechanism: 'With one powered line and a spring on every joint, whichever joint needs
  the least torque moves first; the distal joints only follow once the proximal one
  has reached its limit, so the sequence is set by the stiffness ratio rather than
  by control. The gradient doubles as the open-state return, so the resting posture
  is the fully open hand. The known penalty is compliance: tension in those springs
  stretches the tendon, and H-PAC shows the error growing toward the distal joints
  because their path is longer.'
bio_scale_mm:
- 75.0
- 100.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- Aero Hand Open phalanges, palm and servo frames printed in PLA on a Bambu Lab X1C
  (FDM), with graded music-wire return springs and a few grams of filament as the
  printed consumable, Wang 2026 (the springs themselves are steel, not printed)
other_print_evidence:
- Aero Hand Open fingertip and intermediate-phalanx contact pads cast from soft silicone
  in printed two-part moulds released with the parts, Wang 2026
- UTRF-RoboHand fingers printed in a resin-based material with PA6-CF palm and back
  of hand, Yuan 2025 (stiffness here comes from structure and steel tendons rather
  than printed elastomer)
actuation:
- passive
- tendon
- servo
parameters:
- name: MCP spring stiffness relative to distal joints
  min: null
  max: null
  unit: ratio
  note: Aero states the MCP spring is deliberately softer, sets the order in which
    joints close, and reports the MCP limit as a rad value; the numbers render blank
    in our scrape, so scan the PDF for them
- name: tip load
  min: 0.5
  max: 3
  unit: kg
  note: UTRF static loading sweep on one graded finger
- name: tip deflection under load
  min: 0
  max: 24.4
  unit: mm
  note: UTRF at 3 kg with 1 mm steel tendons
- name: finger structural stiffness
  min: 1200
  max: 1200
  unit: N/m
  note: UTRF measured, 1.2e3 N/m
- name: cable excursion from open to fist
  min: null
  max: null
  unit: mm
  note: Aero reports one travel for the finger channels and a larger one for the thumb
    channels at a single spool radius; values blank in our scrape
- name: joint travel before the stop engages
  min: null
  max: null
  unit: deg
  note: H-PAC calibrates an admissible workspace per joint (its Table I) and clips
    commands to it to avoid over-elongating the tendon and jamming
- name: distal-joint angle error from tendon stretch
  min: 0.18
  max: 1.15
  unit: deg
  note: H-PAC index DIP before and after mechanics-based compensation; the same error
    is unavoidable in an open-loop printed version
- name: endurance before cable failure
  min: null
  max: null
  unit: cycles
  note: Aero reports more than a stated number of full-actuation cycles with no cable
    failure or loss of range; count blank in our scrape
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2512.10349'
  title: Design and Validation of an Under-actuated Robotic Finger with Synchronous
    Tendon Routing
  year: 2025
  resolved: true
- doi: null
  arxiv: '2609.36241'
  title: Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic
    Hand with Bidirectional Operation
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wrap
- lock
confidence: 0.85
status: merged
restricted: false
notes: 'Direct extension of the ''return_strip'' antagonist brick (biology currently
  only ''extensor ligaments''): this card adds a printed reference and, more importantly,
  a parameter the library does not have, a stiffness graded along the finger rather
  than uniform. The biological gradient across MCP versus IP joints is general anatomy
  and is asserted by analogy to Aero''s engineering rationale, which is fully quoted;
  a curator should check it against a hand-biomechanics source. The opposite choice
  is also evidenced: Lee 2026 drives flexion and extension actively at every joint
  with no passive return springs, which buys bidirectional (palmar or dorsal) grasp
  closure at the cost of twice the cables. For wiping loads the printed version of
  this gradient is a TPU strip of varying thickness, not a steel spring.'
provenance:
  query: tendon routing hand
  seed: s200
  source: arxiv
  worker: s200
  batch: 1
---

# Graded restoring stiffness along the digit

Organism: Homo sapiens / Primates (finger joint capsule and extensor mechanism).

Structure. Passive resistance along a digit is not uniform: the metacarpophalangeal capsule allows a long loose arc, while the collateral ligaments and volar plate of the interphalangeal joints tighten earlier and resist sooner. Aero Hand Open prints the same gradient as music-wire return springs, softer at the MCP than at the distal joints.

Function. Makes a finger close in a fixed order, so an object is seated against the palm by the proximal joint before the distal joints curl over it, and the same single cable adapts to different shapes.

Mechanism. With one powered line and a spring on every joint, whichever joint needs the least torque moves first; the distal joints only follow once the proximal one has reached its limit, so the sequence is set by the stiffness ratio rather than by control. The gradient doubles as the open-state return, so the resting posture is the fully open hand. The known penalty is compliance: tension in those springs stretches the tendon, and H-PAC shows the error growing toward the distal joints because their path is longer.

Scale: organism 75 to 100 mm; proposed brick 60 to 120 mm.

FDM evidence:
- Aero Hand Open phalanges, palm and servo frames printed in PLA on a Bambu Lab X1C (FDM), with graded music-wire return springs and a few grams of filament as the printed consumable, Wang 2026 (the springs themselves are steel, not printed)

Other print evidence (not FDM):
- Aero Hand Open fingertip and intermediate-phalanx contact pads cast from soft silicone in printed two-part moulds released with the parts, Wang 2026
- UTRF-RoboHand fingers printed in a resin-based material with PA6-CF palm and back of hand, Yuan 2025 (stiffness here comes from structure and steel tendons rather than printed elastomer)

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712
- Design and Validation of an Under-actuated Robotic Finger with Synchronous Tendon Routing (2025), arXiv:2512.10349
- Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic Hand with Bidirectional Operation (2026), arXiv:2609.36241

Notes. Direct extension of the 'return_strip' antagonist brick (biology currently only 'extensor ligaments'): this card adds a printed reference and, more importantly, a parameter the library does not have, a stiffness graded along the finger rather than uniform. The biological gradient across MCP versus IP joints is general anatomy and is asserted by analogy to Aero's engineering rationale, which is fully quoted; a curator should check it against a hand-biomechanics source. The opposite choice is also evidenced: Lee 2026 drives flexion and extension actively at every joint with no passive return springs, which buys bidirectional (palmar or dorsal) grasp closure at the cost of twice the cables. For wiping loads the printed version of this gradient is a TPU strip of varying thickness, not a steel spring.
