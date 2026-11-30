---
id: blk_reciprocating_segmented_insertion_probe
name: Reciprocating segmented insertion probe
organism: Parasitic wasps (Hymenoptera), mimicked by a multi-part robotic probe
structure: Several slender parts forming one probe, each able to slide axially against
  the others, with at least one part carrying a cutting edge, instead of a single
  monolithic needle.
function: It enters soft viscoelastic material, host tissue for the wasp and a gel
  substrate in the robot, while dragging as little of it along as possible.
mechanism: 'Insertion is split into alternating cutting and advancing phases: during
  the cutting phase one part engages and cuts while the rest are held, so the load
  falls on a small area and the surrounding substrate relaxes rather than being stretched.
  Against a continuous push at the same overall velocity of 1 mm/s this gave about
  19 percent lower peak force and about 20 percent lower average substrate displacement.
  For a gripper this is the cheap version of reach: a probe that parts its own way
  into a seam instead of forcing its way in.'
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 8.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: probe parts sliding axially
  min: 2
  max: 4
  unit: count
  note: the source says multi-part without a count; three matches the valve number
    and the three-group prototypes
- name: overall insertion velocity
  min: 1
  max: 1
  unit: mm/s
  note: the reported test velocity at which the 19 and 20 percent reductions were
    measured
- name: peak insertion force reduction
  min: 15
  max: 25
  unit: percent
  note: about 19 percent versus direct insertion; a coupon test target more than a
    geometry
- name: substrate displacement reduction
  min: 15
  max: 25
  unit: percent
  note: about 20 percent less average soft-substrate displacement than direct insertion
- name: reciprocation amplitude
  min: null
  max: null
  unit: null
  note: not in the abstract; no stroke value available for this hit
- name: cutting-edge geometry
  min: null
  max: null
  unit: null
  note: a cutting phase implies an edged part but no angle or radius is reported
references:
- doi: null
  arxiv: '2502.04609'
  title: Force interaction, modeling and soft tissue deformation during reciprocating
    insertion of multi-part probe
  year: 2025
  resolved: true
tags:
- reach
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Thin card, one reference, abstract only: this hit carried no text_file and
  I cannot fetch pages, so nothing beyond its abstract is verified. It stays because
  it is the only source in the seed that quantifies reciprocation against soft tissue
  rather than inside an open tube, which is the regime a cleaning gripper meets when
  it pushes cloth or a brush into a seam, and because no library brick covers a probe
  whose parts stroke relative to each other to open their own path. Related but distinct
  from blk_log_spiral and taper, which reach by tapered bending chains, and from card
  1, which uses the same reciprocation for thrust rather than to spare the material.
  Doubt: the benefit is only about a fifth at one velocity on a model substrate, and
  no printed version of this mechanism exists in this source.'
provenance:
  query: ovipositor
  seed: s132
  source: arxiv
  worker: s132
  batch: 1
---

# Reciprocating segmented insertion probe

Organism: Parasitic wasps (Hymenoptera), mimicked by a multi-part robotic probe.

Structure. Several slender parts forming one probe, each able to slide axially against the others, with at least one part carrying a cutting edge, instead of a single monolithic needle.

Function. It enters soft viscoelastic material, host tissue for the wasp and a gel substrate in the robot, while dragging as little of it along as possible.

Mechanism. Insertion is split into alternating cutting and advancing phases: during the cutting phase one part engages and cuts while the rest are held, so the load falls on a small area and the surrounding substrate relaxes rather than being stretched. Against a continuous push at the same overall velocity of 1 mm/s this gave about 19 percent lower peak force and about 20 percent lower average substrate displacement. For a gripper this is the cheap version of reach: a probe that parts its own way into a seam instead of forcing its way in.

Scale: organism 1 to 30 mm; proposed brick 8 to 150 mm.

References:
- Force interaction, modeling and soft tissue deformation during reciprocating insertion of multi-part probe (2025), arXiv:2502.04609

Notes. Thin card, one reference, abstract only: this hit carried no text_file and I cannot fetch pages, so nothing beyond its abstract is verified. It stays because it is the only source in the seed that quantifies reciprocation against soft tissue rather than inside an open tube, which is the regime a cleaning gripper meets when it pushes cloth or a brush into a seam, and because no library brick covers a probe whose parts stroke relative to each other to open their own path. Related but distinct from blk_log_spiral and taper, which reach by tapered bending chains, and from card 1, which uses the same reciprocation for thrust rather than to spare the material. Doubt: the benefit is only about a fifth at one velocity on a model substrate, and no printed version of this mechanism exists in this source.
