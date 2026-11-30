---
id: blk_opposed_corbicula_dishes_as_pellet_mould
name: Opposed corbicula dishes as pellet mould
organism: corbiculate bees (Apis, Bombus, Meliponini)
structure: A basket on each hind tibia, so the animal owns a matched pair of shallow
  concave faces that meet across whatever it is collecting. Each face is smooth and
  rimmed with hairs, and the pair is pressed together and rolled to shape the load.
function: 'The pair works as mould and carrier in one part: grains gathered from the
  body are compacted between the two faces into a symmetric pellet, and each half
  of the pellet then stays in its own dish on the way home.'
mechanism: Opposed concave faces close on the mass and constrain it sideways while
  the pressing force goes in along the axis, so the debris densifies instead of squeezing
  out to the sides, and the hairs on the two rims interleave to define a parting line.
  Because at least one half is compliant, the faces stop closing once the plug firms
  up, which self-limits the density. On a gripper the two halves are simply the two
  fingertip faces, so the jaws that already exist do the moulding and no extra part
  is needed.
bio_scale_mm:
- 2.5
- 10.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: mould face radius
  min: 12
  max: 35
  unit: mm
  note: curvature radius of each concave half
- name: closed gap between faces
  min: 2
  max: 20
  unit: mm
  note: sets the plug size and the smallest object the pair can mould
- name: face deflection
  min: 0.5
  max: 3
  unit: mm
  note: TPU squash that closes the seam and defines the parting line
- name: rim land width
  min: 1
  max: 5
  unit: mm
  note: flat band around the dish that squares off the plug
- name: dish draft angle
  min: 5
  max: 25
  unit: deg
  note: so the moulded plug releases
- name: retention normal force
  min: 2
  max: 10
  unit: N
  note: jaw squeeze that holds a plug against a 5 N drag
- name: shear rib count
  min: 0
  max: 8
  unit: count
  note: shallow ribs in the face so the plug does not spin when carried
- name: particle size
  min: 0.05
  max: 8
  unit: mm
  note: range the mould should form; bee case is 2.5 to 250 um grains
references:
- doi: 10.1007/0-306-48380-7_1016
  arxiv: null
  title: Corbicula
  year: 2006
  resolved: true
- doi: 10.36547/ae.2019.1.4.41-47
  arxiv: null
  title: Bee Pollen – Nutritional and Toxicological Aspects
  year: 2019
  resolved: true
- doi: 10.6084/m9.figshare.32873851
  arxiv: null
  title: Pollen composition in the corbicula reflects the foraging activity of sympatric
    honey bees and stingless bees in Indonesia
  year: 2026
  resolved: true
tags:
- capture
- conform
- lock
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'The useful claim is a mounting rule rather than a new shape: a capture tip
  should be specified as a mirrored left/right pair, so the same brick doubles as
  a tamper and mould when the jaws close, which is what makes it differ from the single-dish
  card above. Overlaps pad_plain and pad_scales in that it changes the jaw face, and
  would share a template with them. Grounding limits: the 2006 abstract gives the
  concave face and the 2019 full text gives loads formed with secretions on the third
  pair of legs; that the two faces actually meet and mould the mass against each other
  is standard bee behaviour but is not stated in anything I read this session, so
  it is inference. The 2026 record shows the same apparatus in Apis cerana and two
  stingless bee genera, so the design is not tied to one species. Sources give no
  leg or pellet geometry beyond the 1.5 to 2.5 mm load. No print evidence.'
provenance:
  query: bee pollen basket corbicula
  seed: s100
  source: openalex
  worker: s100
  batch: 1
---

# Opposed corbicula dishes as pellet mould

Organism: corbiculate bees (Apis, Bombus, Meliponini).

Structure. A basket on each hind tibia, so the animal owns a matched pair of shallow concave faces that meet across whatever it is collecting. Each face is smooth and rimmed with hairs, and the pair is pressed together and rolled to shape the load.

Function. The pair works as mould and carrier in one part: grains gathered from the body are compacted between the two faces into a symmetric pellet, and each half of the pellet then stays in its own dish on the way home.

Mechanism. Opposed concave faces close on the mass and constrain it sideways while the pressing force goes in along the axis, so the debris densifies instead of squeezing out to the sides, and the hairs on the two rims interleave to define a parting line. Because at least one half is compliant, the faces stop closing once the plug firms up, which self-limits the density. On a gripper the two halves are simply the two fingertip faces, so the jaws that already exist do the moulding and no extra part is needed.

Scale: organism 2.5 to 10 mm; proposed brick 25 to 60 mm.

References:
- Corbicula (2006), doi:10.1007/0-306-48380-7_1016
- Bee Pollen – Nutritional and Toxicological Aspects (2019), doi:10.36547/ae.2019.1.4.41-47
- Pollen composition in the corbicula reflects the foraging activity of sympatric honey bees and stingless bees in Indonesia (2026), doi:10.6084/m9.figshare.32873851

Notes. The useful claim is a mounting rule rather than a new shape: a capture tip should be specified as a mirrored left/right pair, so the same brick doubles as a tamper and mould when the jaws close, which is what makes it differ from the single-dish card above. Overlaps pad_plain and pad_scales in that it changes the jaw face, and would share a template with them. Grounding limits: the 2006 abstract gives the concave face and the 2019 full text gives loads formed with secretions on the third pair of legs; that the two faces actually meet and mould the mass against each other is standard bee behaviour but is not stated in anything I read this session, so it is inference. The 2026 record shows the same apparatus in Apis cerana and two stingless bee genera, so the design is not tied to one species. Sources give no leg or pellet geometry beyond the 1.5 to 2.5 mm load. No print evidence.
