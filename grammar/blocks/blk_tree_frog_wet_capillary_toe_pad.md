---
id: blk_tree_frog_wet_capillary_toe_pad
name: Tree-frog wet capillary toe pad
organism: Rhacophoridae/Hylidae (tree frogs) and Dytiscidae (predaceous diving beetles),
  as grouped with octopus, leech, snail and gecko pads in the source
structure: A soft pad whose surface is a field of closely packed, flat-topped pillars
  separated by channels, flooded with a thin secretion, so the contacting fluid sits
  between pillar tips and the substrate instead of being squeezed out of a flat face.
  The pad body is much softer than the substrate it climbs.
function: Attaches firmly to wet, microscopically rough vertical surfaces underwater
  or in high humidity, where dry van der Waals adhesion fails, and releases by peeling
  rather than pulling; the source's use is a reusable patch that sticks to wet or
  wounded skin without glue.
mechanism: A small normal preload flattens the pillar field so the fluid wets the
  surface and forms many disconnected menisci; each meniscus resists pull-off through
  its curvature and the viscosity of the liquid being drawn out, while the channels
  let the fluid drain sideways so the film stays thin and does not hydraulic-lock
  the pad. Conforming to surface asperities is what makes the effect work on a rough
  wet wall, and it explains why a soft printed pad gains more from wetting than a
  hard one.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Stereo-lithography (SLA) printed bio-inspired adhesive/attachable sensor patches
  with multiscale attachment architectures, El-Atab and Alsharif 2024 (process stated
  as primarily SLA; the taxa mimicry is listed together, not one pad per animal)
actuation:
- passive
- host_jaw
parameters:
- name: pad_diameter
  min: 20
  max: 50
  unit: mm
  note: proposed for a single fingertip wet-adhesion face
- name: pillar_top_diameter
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed FDM analogue of the frog pillar field; coarse enough to print, fine
    enough to let fluid pool between tips
- name: pillar_height
  min: 0.5
  max: 2.5
  unit: mm
  note: proposed; needs to exceed nozzle layer height to stay flexible
- name: pillar_pitch
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed; spacing sets the drainage channels
- name: fluid_film_thickness
  min: null
  max: null
  unit: um
  note: the mucus analogue; no value in any seed hit, and in practice a damp surface
    supplies it
- name: normal_preload
  min: null
  max: null
  unit: kPa
  note: unsourced; meniscus adhesion needs the pad pressed on, so this is a jaw-force
    knob rather than a geometry knob
- name: release_peel_angle
  min: 30
  max: 90
  unit: deg
  note: proposed; peel release borrowed from the gecko studies, applied here to a
    wetted pad
references:
- doi: 10.1149/ma2024-01331640mtgabs
  arxiv: null
  title: (Invited) 3D-Printed Bio-Inspired Electrophysiological Sensors
  year: 2024
  resolved: true
tags:
- adhere
- conform
- grasp
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Worth having because the gripper''s working surfaces are wet and curved, and
  dry gecko adhesion degrades exactly there. EVIDENCE QUALITY IS THE WEAKEST OF THIS
  BATCH and I have marked it so: the only seed hit behind it is an ECS meeting abstract,
  whose own framing splits attachment into pressure-driven (suction) and glue-like
  secretion, and it lists tree frogs, beetles, octopus, leech, snail and gecko together
  under ''suction-based adhesives''. Suction is vacuum and therefore out of class,
  so the capillary/conforming reading above is my interpretation of the non-suction
  half of that list and is general biology rather than something the abstract states;
  no dimension, force or taxon-specific structure comes from the source. If the pipeline
  wants a load-bearing wet-adhesion brick, this card needs a better source before
  promotion. FDM reasoning for 0.45: a soft TPU pad printed with a coarse dimpled
  or pillar face does stick to wet glass or tile by meniscus action at printable scales,
  so the effect is reproducible even though the biology is only roughly copied. No
  existing brick covers wet adhesion; nearest is pad_pocket (sensing) and pad_plain.'
provenance:
  query: gecko adhesive 3D printed mould
  seed: s118
  source: s2
  worker: s118
  batch: 1
---

# Tree-frog wet capillary toe pad

Organism: Rhacophoridae/Hylidae (tree frogs) and Dytiscidae (predaceous diving beetles), as grouped with octopus, leech, snail and gecko pads in the source.

Structure. A soft pad whose surface is a field of closely packed, flat-topped pillars separated by channels, flooded with a thin secretion, so the contacting fluid sits between pillar tips and the substrate instead of being squeezed out of a flat face. The pad body is much softer than the substrate it climbs.

Function. Attaches firmly to wet, microscopically rough vertical surfaces underwater or in high humidity, where dry van der Waals adhesion fails, and releases by peeling rather than pulling; the source's use is a reusable patch that sticks to wet or wounded skin without glue.

Mechanism. A small normal preload flattens the pillar field so the fluid wets the surface and forms many disconnected menisci; each meniscus resists pull-off through its curvature and the viscosity of the liquid being drawn out, while the channels let the fluid drain sideways so the film stays thin and does not hydraulic-lock the pad. Conforming to surface asperities is what makes the effect work on a rough wet wall, and it explains why a soft printed pad gains more from wetting than a hard one.

Scale: organism 3 to 15 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Stereo-lithography (SLA) printed bio-inspired adhesive/attachable sensor patches with multiscale attachment architectures, El-Atab and Alsharif 2024 (process stated as primarily SLA; the taxa mimicry is listed together, not one pad per animal)

References:
- (Invited) 3D-Printed Bio-Inspired Electrophysiological Sensors (2024), doi:10.1149/ma2024-01331640mtgabs

Notes. Worth having because the gripper's working surfaces are wet and curved, and dry gecko adhesion degrades exactly there. EVIDENCE QUALITY IS THE WEAKEST OF THIS BATCH and I have marked it so: the only seed hit behind it is an ECS meeting abstract, whose own framing splits attachment into pressure-driven (suction) and glue-like secretion, and it lists tree frogs, beetles, octopus, leech, snail and gecko together under 'suction-based adhesives'. Suction is vacuum and therefore out of class, so the capillary/conforming reading above is my interpretation of the non-suction half of that list and is general biology rather than something the abstract states; no dimension, force or taxon-specific structure comes from the source. If the pipeline wants a load-bearing wet-adhesion brick, this card needs a better source before promotion. FDM reasoning for 0.45: a soft TPU pad printed with a coarse dimpled or pillar face does stick to wet glass or tile by meniscus action at printable scales, so the effect is reproducible even though the biology is only roughly copied. No existing brick covers wet adhesion; nearest is pad_pocket (sensing) and pad_plain.
