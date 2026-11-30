---
id: blk_fibre_jamming_collar_for_shape_holding
name: Fibre-jamming collar for shape holding
organism: No organism named (snake-like follow-the-leader robot); the crossed helical
  fibre sleeve of an earthworm body wall (Annelida) is our library's analogue for
  the same wedging physics
structure: A short sleeve packed with aligned flexible fibres, slipped around a tendon-driven
  backbone at one or more stations along a snake-like arm. Each sleeve is addressable
  on its own, with its own clamping line, and the modules can be inserted and slid
  independently of the tendons that bend the arm.
function: Lets the arm advance tip-first through a confined space while the length
  it already laid keeps its shape without leaning on the surroundings, and lets it
  press once it is in place. For a cleaning gripper this is how a slender finger reaches
  a concave spot, holds the curve, and still pushes.
mechanism: Released, the fibres slide past one another and the sleeve is soft, so
  the backbone bends freely there. Compressing or clamping the bundle makes the fibres
  wedge and lock, freezing that section. Qian et al. drive the tendon displacement
  and the fibre-jamming-module insertion as two independent commands, so the tip's
  shape is held behind it as it propagates; in comparative tests against a conventional
  tendon-driven robot their design relies significantly less on contact with the surroundings
  to hold shape.
bio_scale_mm:
- 50.0
- 300.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- servo
parameters:
- name: jamming modules per arm
  min: 1
  max: 4
  unit: '-'
  note: source says modules plural without a count; 1-4 is a printable sweep for one
    finger
- name: collar length
  min: 20
  max: 60
  unit: mm
  note: my estimate for a printed collar, not from the source
- name: collar bore (over backbone)
  min: 10
  max: 25
  unit: mm
  note: my estimate, set by the finger diameter the gripper can carry
- name: fibre packing fraction
  min: null
  max: null
  unit: '-'
  note: the wedging threshold that decides lock quality; not reported in the abstract
- name: clamping level
  min: null
  max: null
  unit: kPa
  note: abstract names fibre jamming modules but not how they are charged; a tendon-pulled
    clamp end-fitting is my proposed print-friendly substitute for vacuum
- name: control channels
  min: 2
  max: 2
  unit: '-'
  note: tendon motion and module insertion are controlled independently in their algorithm
- name: shape held without wall contact
  min: null
  max: null
  unit: '-'
  note: demonstrated relative to a traditional tendon-driven robot in configuration
    studies; no number in the abstract
references:
- doi: 10.1109/tmech.2025.3568801
  arxiv: '2501.02410'
  title: 'JammingSnake: A follow-the-leader continuum robot with variable stiffness
    based on fiber jamming'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2608.03677'
  title: Active Stiffness Control of a Supportive Continuum Robot
  year: 2026
  resolved: true
tags:
- reach
- lock
- stiffen
- conform
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only: this hit carries no text_file, so every dimension is mine and
  the lock geometry is unknown. Overlaps blk_particle_fibre_jamming_self_lock (particle
  plus fibre) and blk_crossed_helical_fibre_expansion_sleeve; the new element is an
  addressable collar that is inserted and slid along the backbone, so lock state and
  lock position are two separate controls, which is what a follow-the-leader finger
  needs and what our jamming_string family lacks. Second reference is only the classification
  sentence in its introduction naming fibre jamming as a structural stiffness mechanism,
  which is the context for putting it in this class. Worth a print test because a
  fibre bundle in a printed sleeve with a tendon-pulled end cap needs no vacuum and
  no pump.'
provenance:
  query: variable stiffness continuum
  seed: j009
  source: arxiv
  worker: j009
  batch: 3
---

# Fibre-jamming collar for shape holding

Organism: No organism named (snake-like follow-the-leader robot); the crossed helical fibre sleeve of an earthworm body wall (Annelida) is our library's analogue for the same wedging physics.

Structure. A short sleeve packed with aligned flexible fibres, slipped around a tendon-driven backbone at one or more stations along a snake-like arm. Each sleeve is addressable on its own, with its own clamping line, and the modules can be inserted and slid independently of the tendons that bend the arm.

Function. Lets the arm advance tip-first through a confined space while the length it already laid keeps its shape without leaning on the surroundings, and lets it press once it is in place. For a cleaning gripper this is how a slender finger reaches a concave spot, holds the curve, and still pushes.

Mechanism. Released, the fibres slide past one another and the sleeve is soft, so the backbone bends freely there. Compressing or clamping the bundle makes the fibres wedge and lock, freezing that section. Qian et al. drive the tendon displacement and the fibre-jamming-module insertion as two independent commands, so the tip's shape is held behind it as it propagates; in comparative tests against a conventional tendon-driven robot their design relies significantly less on contact with the surroundings to hold shape.

Scale: organism 50 to 300 mm; proposed brick 25 to 90 mm.

References:
- JammingSnake: A follow-the-leader continuum robot with variable stiffness based on fiber jamming (2025), doi:10.1109/tmech.2025.3568801
- Active Stiffness Control of a Supportive Continuum Robot (2026), arXiv:2608.03677

Notes. Abstract-only: this hit carries no text_file, so every dimension is mine and the lock geometry is unknown. Overlaps blk_particle_fibre_jamming_self_lock (particle plus fibre) and blk_crossed_helical_fibre_expansion_sleeve; the new element is an addressable collar that is inserted and slid along the backbone, so lock state and lock position are two separate controls, which is what a follow-the-leader finger needs and what our jamming_string family lacks. Second reference is only the classification sentence in its introduction naming fibre jamming as a structural stiffness mechanism, which is the context for putting it in this class. Worth a print test because a fibre bundle in a printed sleeve with a tendon-pulled end cap needs no vacuum and no pump.
