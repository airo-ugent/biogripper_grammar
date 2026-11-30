---
id: blk_mutable_collagenous_tube_foot_stem
name: Mutable collagenous tube-foot stem
organism: Paracentrotus lividus (sea urchin) and Marthasterias glacialis (sea star)
structure: 'The stem wall of a podium, in four layers: outer epidermis with a basiepidermal
  nerve plexus, a connective-tissue layer whose outer sheath is longitudinally oriented
  collagen fibres over an inner sheath of helicoidal fibres, and an inner myomesothelium
  around the water-vascular lumen. Juxtaligamental-like cells packed with electron-dense
  granules sit inside the outer collagen sheath.'
function: It lets the animal set the passive stiffness of its own feet, so a grip
  or a posture can be held for a long time at almost no muscular cost. In the soft
  state the tissue assists protraction, bending and retraction; in the stiff state
  it resists hydrodynamic load during strong attachment.
mechanism: Nerve-driven secretion from the juxtaligamental cells changes reversible
  interactions between collagen fibrils, switching the tissue between compliant and
  stiff states on a physiological timescale. Removing calcium reversibly plasticizes
  the stem, and disrupting cell membranes in calcium-free medium raises strength,
  stiffness and toughness, which is the experimental signature of a mutable collagenous
  tissue. The tensile response is J-shaped, a low-resistance initial stiffness as
  fibres reorient and slide then a much higher final stiffness before failure, with
  load carried mainly by connective tissue - 39% of stem wall area in urchins against
  only 8.4% in sea stars.
bio_scale_mm:
- 0.31
- 8.23
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: stem diameter
  min: 0.309
  max: 1.016
  unit: mm
  note: urchin vs sea star (Santos 2005, Table 1)
- name: stem relaxed length
  min: 5.8
  max: 8.23
  unit: mm
  note: urchin vs sea star; pulled to failure at 25 mm/min
- name: connective tissue share of stem wall
  min: 8.4
  max: 39.1
  unit: '%'
  note: sea star vs sea urchin; the load-bearing fraction of the wall
- name: stem wall share of stem cross-section
  min: 63.4
  max: 77.4
  unit: '%'
  note: the remainder is water-vascular lumen, i.e. how much fluid volume a printed
    sac can hold
- name: outer/inner collagen sheath thickness ratio
  min: 1
  max: 20
  unit: ratio
  note: 'about 20:1 in sea urchins, near 1:1 in sea stars: a two-layer fibre lay-up
    knob'
- name: collagen fibril diameter
  min: 0.113
  max: 0.232
  unit: µm
  note: 113±32 nm urchin, 232±28 nm sea star; not printable, it sets the scale of
    fibril sliding
- name: fibril spacing
  min: 0.01
  max: 0.04
  unit: µm
  note: gap matrix whose ion-dependent bridging is what gets switched
- name: fibre lay-up
  min: null
  max: null
  unit: null
  note: longitudinal outer sheath over helicoidal inner sheath; printable as two printed
    fibre directions in one sleeve
references:
- doi: 10.1242/jeb.01641
  arxiv: null
  title: The tube feet of sea urchins and sea stars contain functionally different
    mutable collagenous tissues
  year: 2005
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Chemically mediated stiffness switching is out of reach for FDM, so confidence
  is low; the transferable content is a geometry with the same two jobs - a J-shaped
  toe-then-hold curve, and a joint that locks without holding motor current. Overlap:
  same functional niche as jamming_string / blk_beaded_string (stiffness switching)
  and ratchet (lock and hold), but this is a sleeve or wrist brick rather than a beaded
  chain, and the longitudinal-over-helicoidal two-sheath lay-up with a tunable thickness
  ratio is a new parameter axis for the library. Sea urchin and sea star stems differ
  in how the tissue responds to cell disruption in calcium, i.e. two distinct design
  points, not one. Print scale chosen as a finger segment or wrist sleeve a DXL headroom
  can drive; no printed version reported.'
provenance:
  query: starfish tube feet attachment
  seed: s061
  source: openalex
  worker: s061
  batch: 1
---

# Mutable collagenous tube-foot stem

Organism: Paracentrotus lividus (sea urchin) and Marthasterias glacialis (sea star).

Structure. The stem wall of a podium, in four layers: outer epidermis with a basiepidermal nerve plexus, a connective-tissue layer whose outer sheath is longitudinally oriented collagen fibres over an inner sheath of helicoidal fibres, and an inner myomesothelium around the water-vascular lumen. Juxtaligamental-like cells packed with electron-dense granules sit inside the outer collagen sheath.

Function. It lets the animal set the passive stiffness of its own feet, so a grip or a posture can be held for a long time at almost no muscular cost. In the soft state the tissue assists protraction, bending and retraction; in the stiff state it resists hydrodynamic load during strong attachment.

Mechanism. Nerve-driven secretion from the juxtaligamental cells changes reversible interactions between collagen fibrils, switching the tissue between compliant and stiff states on a physiological timescale. Removing calcium reversibly plasticizes the stem, and disrupting cell membranes in calcium-free medium raises strength, stiffness and toughness, which is the experimental signature of a mutable collagenous tissue. The tensile response is J-shaped, a low-resistance initial stiffness as fibres reorient and slide then a much higher final stiffness before failure, with load carried mainly by connective tissue - 39% of stem wall area in urchins against only 8.4% in sea stars.

Scale: organism 0.31 to 8.23 mm; proposed brick 20 to 60 mm.

References:
- The tube feet of sea urchins and sea stars contain functionally different mutable collagenous tissues (2005), doi:10.1242/jeb.01641

Notes. Chemically mediated stiffness switching is out of reach for FDM, so confidence is low; the transferable content is a geometry with the same two jobs - a J-shaped toe-then-hold curve, and a joint that locks without holding motor current. Overlap: same functional niche as jamming_string / blk_beaded_string (stiffness switching) and ratchet (lock and hold), but this is a sleeve or wrist brick rather than a beaded chain, and the longitudinal-over-helicoidal two-sheath lay-up with a tunable thickness ratio is a new parameter axis for the library. Sea urchin and sea star stems differ in how the tissue responds to cell disruption in calcium, i.e. two distinct design points, not one. Print scale chosen as a finger segment or wrist sleeve a DXL headroom can drive; no printed version reported.
