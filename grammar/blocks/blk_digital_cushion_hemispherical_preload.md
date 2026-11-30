---
id: blk_digital_cushion_hemispherical_preload
name: Digital cushion hemispherical preload pad
organism: Equus caballus (horse) digital cushion and foot-pad
structure: Behind the hoof pad sits a wedge of collagen-and-elastic-fibre tissue whose
  load-bearing faces are rounded rather than flat, sandwiched between the pedal bone
  and the ground pad. The engineered counterpart is a soft hemispherical contact surface
  put in one side of a stiffening-cable line, with its pretension set by a lead screw
  instead of a controller.
function: The animal lands softly - a small rounded contact that sinks in and spreads
  - yet the same tissue carries body weight, because its resistance rises steeply
  the deeper it is compressed.
mechanism: 'Hertzian contact: as load rises the contact patch grows, so the tangent
  stiffness of the element rises with its own deformation, with no active control
  at all. Put that element in series with a pretensioned cable and cable stiffness
  becomes continuously adjustable by turning the screw; on a tendon-driven continuum
  it gave 6x to 11x the actuation-cables-only stiffness on the fundamental mode and
  1.5x to 2.2x on a higher mode, and separate stiffening cables let stiffness be set
  at chosen points along the length.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: stiffness_ratio_fundamental
  min: 6.0
  max: 11.0
  unit: null
  note: x the stiffness with actuation cables only, first mode
- name: stiffness_ratio_higher_mode
  min: 1.5
  max: 2.2
  unit: null
  note: the effect decays at higher-order modes - do not expect a stiff tip as well
    as a stiff root
- name: contact_hemisphere_mm
  min: null
  max: null
  unit: mm
  note: not reported; propose 3-12 mm printed hemispherical bumps, i.e. fingertip-pad
    feature size
- name: pretension_stroke_mm
  min: null
  max: null
  unit: mm
  note: lead-screw travel sets the compliance; not given in the abstract
- name: stiffening_cable_count
  min: 2.0
  max: 2.0
  unit: null
  note: decoupled from the actuation cables, and placed to set stiffness at chosen
    locations
references:
- doi: 10.1115/detc2024-143916
  arxiv: null
  title: A Continuously Variable Stiffness Mechanism for Tendon-Driven Robots Using
    Decoupled Stiffening Cables and Hertzian Contact Mechanics
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- wipe
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Both evidence lists are empty on purpose: the only record for this seed is
  an abstract, and it claims no print at all, so this is a design rule rather than
  a reproduced brick. Abstraction warning: Molaei et al. 2024 invoke Hertzian contact
  theory, not biology; the digital-cushion mapping and every proposed size are mine.
  Value for us: stiffness is set once by a screw and then holds with no power and
  no control loop, and it is decoupled from the actuation tendons - which suits a
  pad that must stay compliant at touchdown and carry load mid-stroke. Overlaps: pad_plain
  (would gain a tunable backing), jamming_string and ratchet (also tendon-pretension,
  different physics). DOIs: the ASME paper has no OA text, so parameters beyond the
  two ratios are unavailable.'
provenance:
  query: variable stiffness mechanism tendon-driven soft robot
  seed: s043
  source: s2
  worker: s043
  batch: 1
---

# Digital cushion hemispherical preload pad

Organism: Equus caballus (horse) digital cushion and foot-pad.

Structure. Behind the hoof pad sits a wedge of collagen-and-elastic-fibre tissue whose load-bearing faces are rounded rather than flat, sandwiched between the pedal bone and the ground pad. The engineered counterpart is a soft hemispherical contact surface put in one side of a stiffening-cable line, with its pretension set by a lead screw instead of a controller.

Function. The animal lands softly - a small rounded contact that sinks in and spreads - yet the same tissue carries body weight, because its resistance rises steeply the deeper it is compressed.

Mechanism. Hertzian contact: as load rises the contact patch grows, so the tangent stiffness of the element rises with its own deformation, with no active control at all. Put that element in series with a pretensioned cable and cable stiffness becomes continuously adjustable by turning the screw; on a tendon-driven continuum it gave 6x to 11x the actuation-cables-only stiffness on the fundamental mode and 1.5x to 2.2x on a higher mode, and separate stiffening cables let stiffness be set at chosen points along the length.

Scale: organism 15 to 60 mm; proposed brick 10 to 40 mm.

References:
- A Continuously Variable Stiffness Mechanism for Tendon-Driven Robots Using Decoupled Stiffening Cables and Hertzian Contact Mechanics (2024), doi:10.1115/detc2024-143916

Notes. Both evidence lists are empty on purpose: the only record for this seed is an abstract, and it claims no print at all, so this is a design rule rather than a reproduced brick. Abstraction warning: Molaei et al. 2024 invoke Hertzian contact theory, not biology; the digital-cushion mapping and every proposed size are mine. Value for us: stiffness is set once by a screw and then holds with no power and no control loop, and it is decoupled from the actuation tendons - which suits a pad that must stay compliant at touchdown and carry load mid-stroke. Overlaps: pad_plain (would gain a tunable backing), jamming_string and ratchet (also tendon-pretension, different physics). DOIs: the ASME paper has no OA text, so parameters beyond the two ratios are unavailable.
