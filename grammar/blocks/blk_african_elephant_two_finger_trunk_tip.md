---
id: blk_african_elephant_two_finger_trunk_tip
name: African elephant two-finger trunk-tip pinch
organism: Loxodonta africana (African savanna elephant)
structure: Two triangular protrusions at the trunk tip, a dorsal and a ventral finger,
  whose distal part is packed with very small radial muscle fascicles, while criss-crossed
  longitudinal fascicles run from the tip opening into each fingertip.
function: Pinches small or flat items (grass, fruit, cactus pads) between two soft
  opposed fingers, and preshapes the tip to the object before contact.
mechanism: Longitudinal fascicles pull at the point between the two fingers while
  the radial fascicles elongate them, closing a pinch whose faces deform onto the
  object because the hydrostat conserves volume. The distal dominance of small radial
  fascicles (~90% of fascicles at the very tip) is what the authors credit for fine
  finger control. In reach-to-grasp trials, half of six elephants changed the trunk-tip
  shape with object type (elongated, flat, cubic) and size, i.e. the aperture is selected
  before contact.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- passive
parameters:
- name: distal_radial_fascicle_fraction_pct
  min: 66
  max: 90
  unit: '%'
  note: radial share rises from ~45% in the most proximal tip slice to ~90% at the
    very tip in L. africana
- name: distal_longitudinal_fraction_pct
  min: 10
  max: 45
  unit: '%'
  note: the proximal-to-distal decline of the axial layer over the same five slices
    (45% proximal, ~25% distal)
- name: finger_count
  min: 2
  max: 2
  unit: null
  note: dorsal plus ventral in L. africana; E. maximus has one dorsal finger plus
    a bulb
- name: finger_height_over_tip_diameter
  min: null
  max: null
  unit: null
  note: triangular protrusion height relative to tip width; figures are at 20 mm scale
    but no ratio is given
- name: preshape_states
  min: 3
  max: 4
  unit: null
  note: elongated, flat and cubic object types were offered; only 3 of 6 individuals
    preshaped, so treat as a control option, not a hard requirement
references:
- doi: 10.1038/s42003-025-08998-6
  arxiv: null
  title: Elephant trunk tip musculature reflects species differences in grasping behavior
  year: 2025
  resolved: true
- doi: 10.7717/peerj.13108
  arxiv: null
  title: The relationship between distal trunk morphology and object grasping in the
    African savannah elephant (Loxodonta africana)
  year: 2022
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps host_jaw in function but not in construction: both faces here are
  soft and mutually conforming, which is the relevant version for thin media (M1/M2
  flat and crumpled cloth, a petri-dish rim). The two-finger pinch and the ventral-bulb
  wrap are separate mechanisms in separate species, hence two cards; a template could
  span both by switching the distal lip geometry. The PeerJ preshaping result is n=6
  individuals with one blind and one subadult animal excluded from the pattern, so
  preshaping is weak evidence. No printed version in either source; scales are read
  off 20 mm figure bars.'
provenance:
  query: elephant trunk grasping biomechanics
  seed: s003
  source: s2
  worker: s003
  batch: 1
---

# African elephant two-finger trunk-tip pinch

Organism: Loxodonta africana (African savanna elephant).

Structure. Two triangular protrusions at the trunk tip, a dorsal and a ventral finger, whose distal part is packed with very small radial muscle fascicles, while criss-crossed longitudinal fascicles run from the tip opening into each fingertip.

Function. Pinches small or flat items (grass, fruit, cactus pads) between two soft opposed fingers, and preshapes the tip to the object before contact.

Mechanism. Longitudinal fascicles pull at the point between the two fingers while the radial fascicles elongate them, closing a pinch whose faces deform onto the object because the hydrostat conserves volume. The distal dominance of small radial fascicles (~90% of fascicles at the very tip) is what the authors credit for fine finger control. In reach-to-grasp trials, half of six elephants changed the trunk-tip shape with object type (elongated, flat, cubic) and size, i.e. the aperture is selected before contact.

Scale: organism 20 to 60 mm; proposed brick 25 to 70 mm.

References:
- Elephant trunk tip musculature reflects species differences in grasping behavior (2025), doi:10.1038/s42003-025-08998-6
- The relationship between distal trunk morphology and object grasping in the African savannah elephant (Loxodonta africana) (2022), doi:10.7717/peerj.13108

Notes. Overlaps host_jaw in function but not in construction: both faces here are soft and mutually conforming, which is the relevant version for thin media (M1/M2 flat and crumpled cloth, a petri-dish rim). The two-finger pinch and the ventral-bulb wrap are separate mechanisms in separate species, hence two cards; a template could span both by switching the distal lip geometry. The PeerJ preshaping result is n=6 individuals with one blind and one subadult animal excluded from the pattern, so preshaping is weak evidence. No printed version in either source; scales are read off 20 mm figure bars.
