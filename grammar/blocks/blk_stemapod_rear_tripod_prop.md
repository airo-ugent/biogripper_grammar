---
id: blk_stemapod_rear_tripod_prop
name: Stemapod rear tripod prop
organism: Notodontidae larvae (prominent moths; fossil Electronotodonta jimmilleri
  and its Neotropical relative Phaeochlaena)
structure: The anal prolegs are drawn out into long struts, 0.66 mm each in the 3
  mm fossil larva, and each strut ends in three downward-pointing setae of about 0.23
  mm set out like a tripod.
function: The authors conclude the tripod reads the space behind the animal rather
  than producing grip, and that touching from behind may trigger a passive defence
  reaction such as dropping. As a brick it is a rear-facing prop that rests on a surface
  without needing to be levelled.
mechanism: 'Three struts meeting at the apex form a statically determinate tripod,
  so a load at the apex resolves into axial force in the legs and the contact point
  is well defined and small. My analysis, not the source''s: the thin setae bend easily
  in any direction, so the apex stays compliant and follows the surface it rests against
  while the strut lengths keep the pose fixed. For a printed brick this gives a splayed,
  self-aligning feeler and brace that can stand behind a fingertip inside a hole or
  tube.'
bio_scale_mm:
- 0.66
- 0.9
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
parameters:
- name: strut length
  min: 8
  max: 25
  unit: mm
  note: proposed; biological strut is 0.66 mm on a 3 mm larva
- name: base spread of tripod
  min: 6
  max: 20
  unit: mm
  note: proposed
- name: strut diameter
  min: 1
  max: 3
  unit: mm
  note: proposed at the FDM minimum for a self-supporting strut
- name: included angle between struts
  min: 20
  max: 60
  unit: deg
  note: proposed; source gives only that the setae are tripod-like and point downwards
- name: struts per prop
  min: 3
  max: 3
  unit: count
  note: 'from the source: three long setae per stemapod'
- name: props per brick
  min: 1
  max: 2
  unit: count
  note: proposed; the animal has a pair of stemapods
- name: tip contact diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed floor set by extrusion width, against 0.23 mm biological setae
references:
- doi: 10.26879/1591
  arxiv: null
  title: The winding trail of a prominent moth (Notodontidae) caterpillar from Miocene
    amber
  year: 2026
  resolved: true
tags:
- reach
- conform
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Lowest-value card in the set and kept mainly to record the counter-evidence:
  the source explicitly argues that stemapods did NOT adhere, because the setae would
  not touch the substrate directly and would have to be fully bent to do so, and because
  no glands are visible on the specimen. Some relatives use prolonged anal prolegs
  as visual or secretion-based defence organs, so the biological function is unsettled.
  Its plausible brick role is a rear brace or feeler for cleaning inside a tube (reach
  class), overlapping pad_bristle in using setae-like struts but as a statically determinate
  tripod rather than a comb. All numbers come from one 3 mm amber inclusion, so bio_scale_mm
  is a single-specimen measurement, and hydraulic actuation refers to hydrostatic
  eversion of such appendages in related larvae, which a printed version would imitate
  with pneumatic bellows. Not recommended for promotion without a second reference.'
provenance:
  query: caterpillar proleg grasping
  seed: s015
  source: s2
  worker: s015
  batch: 1
---

# Stemapod rear tripod prop

Organism: Notodontidae larvae (prominent moths; fossil Electronotodonta jimmilleri and its Neotropical relative Phaeochlaena).

Structure. The anal prolegs are drawn out into long struts, 0.66 mm each in the 3 mm fossil larva, and each strut ends in three downward-pointing setae of about 0.23 mm set out like a tripod.

Function. The authors conclude the tripod reads the space behind the animal rather than producing grip, and that touching from behind may trigger a passive defence reaction such as dropping. As a brick it is a rear-facing prop that rests on a surface without needing to be levelled.

Mechanism. Three struts meeting at the apex form a statically determinate tripod, so a load at the apex resolves into axial force in the legs and the contact point is well defined and small. My analysis, not the source's: the thin setae bend easily in any direction, so the apex stays compliant and follows the surface it rests against while the strut lengths keep the pose fixed. For a printed brick this gives a splayed, self-aligning feeler and brace that can stand behind a fingertip inside a hole or tube.

Scale: organism 0.66 to 0.9 mm; proposed brick 25 to 60 mm.

References:
- The winding trail of a prominent moth (Notodontidae) caterpillar from Miocene amber (2026), doi:10.26879/1591

Notes. Lowest-value card in the set and kept mainly to record the counter-evidence: the source explicitly argues that stemapods did NOT adhere, because the setae would not touch the substrate directly and would have to be fully bent to do so, and because no glands are visible on the specimen. Some relatives use prolonged anal prolegs as visual or secretion-based defence organs, so the biological function is unsettled. Its plausible brick role is a rear brace or feeler for cleaning inside a tube (reach class), overlapping pad_bristle in using setae-like struts but as a statically determinate tripod rather than a comb. All numbers come from one 3 mm amber inclusion, so bio_scale_mm is a single-specimen measurement, and hydraulic actuation refers to hydrostatic eversion of such appendages in related larvae, which a printed version would imitate with pneumatic bellows. Not recommended for promotion without a second reference.
