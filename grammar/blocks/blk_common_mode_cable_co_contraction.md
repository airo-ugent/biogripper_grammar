---
id: blk_common_mode_cable_co_contraction
name: Common-mode cable co-contraction stiffening
organism: Octopoda (octopus arm; the source's OctRobot-I platform imitates a tentacle's
  structure and motion), with elephant-trunk-inspired robots inside the same model
  class
structure: One planar continuum section approximated as a serial chain of rigid links
  on rotational joints, with a lumped mass at the middle of every link and two cables
  routed down opposite sides of the backbone so each spine segment is driven by an
  antagonistic pair.
function: Lets an underactuated arm hold a chosen curve while a second, redundant
  input channel sets how hard it resists being pushed, which is the conformance needed
  to wrap a curved surface and the rigidity needed to press and scrape on it.
mechanism: Equal tensions on the two sides cancel as net torque but squeeze the body
  so its reaction counteracts the cables, which means any common-mode level is an
  equilibrium and stiffness rises with it; at zero common tension the arm is slack
  and its stiffness is only the material and structure. Position is carried by the
  differential tension. The stiffening channel exists only because the cable lever
  arms change with configuration, making the input matrix state-dependent, and because
  both cables must stay in non-negative tension, which bounds the set of assignable
  position-and-stiffness pairs.
bio_scale_mm:
- 100.0
- 400.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: common-mode tension (u1 = u2)
  min: 0
  max: null
  unit: N
  note: any level holds the same equilibrium; 0 is the slack conforming state and
    higher is stiffer; ceiling is the compressive reaction the printed body can take
- name: differential tension (position command)
  min: 0
  max: null
  unit: N
  note: difference of the two cable tensions; must stay below the common mode or one
    cable goes slack and the model leaves its feasible set
- name: links per section
  min: null
  max: null
  unit: count
  note: not stated in the extract; the model assumes equal lumped masses and mirror-symmetric
    link lengths
- name: cable offset from the neutral axis (lever arm)
  min: null
  max: null
  unit: mm
  note: the state-dependent input matrix is what makes open-loop stiffening possible,
    so the offset must vary with curvature; no value in the extract
- name: curvature sign per section
  min: 1
  max: 2
  unit: arcs
  note: analysis is restricted to constant-curvature arcs of unchanging sign; the
    S-shaped second configuration needs near-exact symmetry of both design and wire
    routing
references:
- doi: null
  arxiv: '2306.03865'
  title: Simultaneous Position-and-Stiffness Control of Underactuated Antagonistic
    Tendon-Driven Continuum Robots
  year: 2023
  resolved: true
tags:
- stiffen
- wrap
- conform
- grasp
- reach
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the mechanism is the control-side twin of blk_antagonistic_tendon_co_contraction
  (elephant trunk), blk_antagonist_muscle_co_contraction and blk_balanced_two_tendon_stiffness_control,
  and the chain is blk_log_spiral. It adds two design rules usable as template constraints
  that the library has not recorded: a tendon pair can only hold a stiffness while
  the differential stays below the common mode (tension-only inputs), and the stiffening
  vanishes unless the cable path sits off the neutral axis so the lever arm changes
  with curvature. It also documents the slack state as a useful mode rather than a
  fault, since zero common-mode tension gives a purely passive conforming arm. BOTH
  SCALES UNVERIFIED: the extract (capped at ~20k characters, ends in section III)
  gives no link lengths, cable spacing, mass or material for OctRobot-I, so bio_scale_mm
  [100, 400] mm is my own order-of-magnitude for an octopus arm and print_scale_mm
  60-150 mm is one printed spine section of a wrist-mounted continuum finger; both
  need checking against the full text. No print evidence in this paper for either
  array.'
provenance:
  query: antagonistic stiffness tendon
  seed: j005
  source: arxiv
  worker: j005
  batch: 3
---

# Common-mode cable co-contraction stiffening

Organism: Octopoda (octopus arm; the source's OctRobot-I platform imitates a tentacle's structure and motion), with elephant-trunk-inspired robots inside the same model class.

Structure. One planar continuum section approximated as a serial chain of rigid links on rotational joints, with a lumped mass at the middle of every link and two cables routed down opposite sides of the backbone so each spine segment is driven by an antagonistic pair.

Function. Lets an underactuated arm hold a chosen curve while a second, redundant input channel sets how hard it resists being pushed, which is the conformance needed to wrap a curved surface and the rigidity needed to press and scrape on it.

Mechanism. Equal tensions on the two sides cancel as net torque but squeeze the body so its reaction counteracts the cables, which means any common-mode level is an equilibrium and stiffness rises with it; at zero common tension the arm is slack and its stiffness is only the material and structure. Position is carried by the differential tension. The stiffening channel exists only because the cable lever arms change with configuration, making the input matrix state-dependent, and because both cables must stay in non-negative tension, which bounds the set of assignable position-and-stiffness pairs.

Scale: organism 100 to 400 mm; proposed brick 60 to 150 mm.

References:
- Simultaneous Position-and-Stiffness Control of Underactuated Antagonistic Tendon-Driven Continuum Robots (2023), arXiv:2306.03865

Notes. OVERLAP: the mechanism is the control-side twin of blk_antagonistic_tendon_co_contraction (elephant trunk), blk_antagonist_muscle_co_contraction and blk_balanced_two_tendon_stiffness_control, and the chain is blk_log_spiral. It adds two design rules usable as template constraints that the library has not recorded: a tendon pair can only hold a stiffness while the differential stays below the common mode (tension-only inputs), and the stiffening vanishes unless the cable path sits off the neutral axis so the lever arm changes with curvature. It also documents the slack state as a useful mode rather than a fault, since zero common-mode tension gives a purely passive conforming arm. BOTH SCALES UNVERIFIED: the extract (capped at ~20k characters, ends in section III) gives no link lengths, cable spacing, mass or material for OctRobot-I, so bio_scale_mm [100, 400] mm is my own order-of-magnitude for an octopus arm and print_scale_mm 60-150 mm is one printed spine section of a wrist-mounted continuum finger; both need checking against the full text. No print evidence in this paper for either array.
