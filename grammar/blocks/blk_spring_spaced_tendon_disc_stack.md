---
id: blk_spring_spaced_tendon_disc_stack
name: Spring-spaced tendon disc stack
organism: Homo sapiens (carpal stack / intervertebral disc-stack analogue)
structure: The human wrist is a serial stack of carpal bones separated by compliant
  cartilaginous and ligamentous layers, with the long tendons crossing it on the radial
  and ulnar sides. The prosthetic version built for PRISMA HAND II is five rigid discs,
  five springs and five tendons passed through the springs.
function: Serially distributed compliance lets the joint bend, extend and also compress
  or stretch axially under tendon pull instead of hinging at one point, spreading
  strain while staying load-bearing and compact. It gives the prosthetic hand flexion-extension
  plus radial-ulnar deviation for manipulation tasks.
mechanism: 'Differences in tendon tension apply bending moments to the column, so
  it behaves as a cantilever under an end moment, modelled with Timoshenko beam theory
  - shear deformation and rotary inertia included - to convert a desired bend angle
  into tendon force. Five tendons are grouped by function: 1 and 2 for radial deviation,
  4 and 5 for ulnar deviation, 1 and 4 for extension, 2 and 5 for flexion. The spring
  spacers let the same column shorten and lengthen axially as it curves, and the assembled
  segment reaches -50 deg to +50 deg in every direction relative to the fifth disc.'
bio_scale_mm:
- 25.0
- 55.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: disc_count
  min: 5
  max: 5
  unit: count
  note: rigid elements in the built wrist
- name: inter_disc_spring_count
  min: 5
  max: 5
  unit: count
  note: one compliant spacer per joint of the stack; tendons run through them
- name: tendon_count
  min: 4
  max: 5
  unit: count
  note: five give two deviation pairs plus shared extension and flexion lines
- name: rom_per_axis_deg
  min: 50
  max: 50
  unit: deg
  note: -50 to +50 in all directions, measured about the fifth disc
- name: disc_radius_mm
  min: null
  max: null
  unit: mm
  note: given only in a figure, not in the fetched text; tendon lever arm is the same
    missing number and it sets the torque for a given force
- name: segment_length_mm
  min: null
  max: null
  unit: mm
  note: unreported; propose 5-7 cells of ~6 mm for a 30-70 mm brick
- name: axial_compliance
  min: 1
  max: 1
  unit: enabled
  note: the column compresses and extends along its axis, which is what the spring
    spacers buy
references:
- doi: null
  arxiv: '2601.07009'
  title: A Sliding Mode Controller Based on Timoshenko Beam Theory Developed for a
    Tendon-Driven Robotic Wrist
  year: 2026
  resolved: true
- doi: null
  arxiv: '2510.19068'
  title: An Adaptive Neuro-Controller Developed for a Prosthetic Hand Wrist
  year: 2025
  resolved: true
- doi: null
  arxiv: '2601.08711'
  title: A Hybrid Model-based and Data-based Approach Developed for a Prosthetic Hand
    Wrist
  year: 2026
  resolved: true
tags:
- conform
- reach
- stiffen
confidence: 0.72
status: verified
restricted: false
notes: 'Overlaps `vertebra` and `intervertebral` (brittle-star ossicle and boss-and-recess
  lock), `jamming_string` (beaded-string spine abstraction) and `taper`: it is a serial
  disc-and-compliant-spacer stack driven by circumferential tendons, so the new content
  is a parameter set (5 discs, 5 springs, 5 tendons grouped 1-2 radial / 4-5 ulnar
  / 1-4 extension / 2-5 flexion, +/-50 deg) and the Timoshenko force-to-curvature
  route for sizing tendon force. Zero print evidence: all three sources describe a
  fabricated and experimentally tested wrist with no process named, so both evidence
  lists are empty and the plain mechanical argument stands in its place - printed
  discs, a printed or off-the-shelf spring per joint, and a line through each spring.
  The papers are control papers, so the biology (carpal/intervertebral stack) is my
  framing; the mm sizes are not source-reported. Reported control error is large for
  a cleaning task (0.2 rad experimental, settling under 3 s), which is a note of caution
  about tendon elasticity in this stack rather than about the geometry.'
provenance:
  query: tendon-driven wrist
  seed: s149
  source: arxiv
  worker: s149
  batch: 1
---

# Spring-spaced tendon disc stack

Organism: Homo sapiens (carpal stack / intervertebral disc-stack analogue).

Structure. The human wrist is a serial stack of carpal bones separated by compliant cartilaginous and ligamentous layers, with the long tendons crossing it on the radial and ulnar sides. The prosthetic version built for PRISMA HAND II is five rigid discs, five springs and five tendons passed through the springs.

Function. Serially distributed compliance lets the joint bend, extend and also compress or stretch axially under tendon pull instead of hinging at one point, spreading strain while staying load-bearing and compact. It gives the prosthetic hand flexion-extension plus radial-ulnar deviation for manipulation tasks.

Mechanism. Differences in tendon tension apply bending moments to the column, so it behaves as a cantilever under an end moment, modelled with Timoshenko beam theory - shear deformation and rotary inertia included - to convert a desired bend angle into tendon force. Five tendons are grouped by function: 1 and 2 for radial deviation, 4 and 5 for ulnar deviation, 1 and 4 for extension, 2 and 5 for flexion. The spring spacers let the same column shorten and lengthen axially as it curves, and the assembled segment reaches -50 deg to +50 deg in every direction relative to the fifth disc.

Scale: organism 25 to 55 mm; proposed brick 30 to 70 mm.

References:
- A Sliding Mode Controller Based on Timoshenko Beam Theory Developed for a Tendon-Driven Robotic Wrist (2026), arXiv:2601.07009
- An Adaptive Neuro-Controller Developed for a Prosthetic Hand Wrist (2025), arXiv:2510.19068
- A Hybrid Model-based and Data-based Approach Developed for a Prosthetic Hand Wrist (2026), arXiv:2601.08711

Notes. Overlaps `vertebra` and `intervertebral` (brittle-star ossicle and boss-and-recess lock), `jamming_string` (beaded-string spine abstraction) and `taper`: it is a serial disc-and-compliant-spacer stack driven by circumferential tendons, so the new content is a parameter set (5 discs, 5 springs, 5 tendons grouped 1-2 radial / 4-5 ulnar / 1-4 extension / 2-5 flexion, +/-50 deg) and the Timoshenko force-to-curvature route for sizing tendon force. Zero print evidence: all three sources describe a fabricated and experimentally tested wrist with no process named, so both evidence lists are empty and the plain mechanical argument stands in its place - printed discs, a printed or off-the-shelf spring per joint, and a line through each spring. The papers are control papers, so the biology (carpal/intervertebral stack) is my framing; the mm sizes are not source-reported. Reported control error is large for a cleaning task (0.2 rad experimental, settling under 3 s), which is a note of caution about tendon elasticity in this stack rather than about the geometry.
