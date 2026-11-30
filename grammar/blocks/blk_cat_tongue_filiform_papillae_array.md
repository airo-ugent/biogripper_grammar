---
id: blk_cat_tongue_filiform_papillae_array
name: Cat tongue filiform papillae array
organism: Felis catus (domestic cat)
structure: 'The dorsum of a cat tongue is covered with dense rows of keratinised,
  backward-curved conical spines (filiform papillae) standing out of a soft mucosal
  substrate. Wang 2025 translated this into a soft robotic fingertip skin they call
  FTFM: an array of tapered compliant pins laid out either along arcs or in a cross-shaped
  grid.'
function: In the animal the papillae comb fluid and debris off the skull during grooming
  and grip slippery prey while lapping. In the robot the same pin field increases
  the number of effective contact points and local deformation, so a soft hand holds
  smooth objects more securely under dry contact.
mechanism: Each pin bends and stores elastic energy under load, so the array conforms
  locally to the object instead of bridging it, raising both friction and conformity.
  The caudal tilt of the pins makes the contact directional, resisting pull-out while
  still allowing the surface to slide on. Abaqus finite-element comparison showed
  the arc layout stores 20-25% more elastic strain energy with a more uniform stress
  field than the cross layout, and grasping force rose 20-35% over a smooth-surfaced
  soft hand, the gain growing as object roughness decreased.
bio_scale_mm:
- 40.0
- 70.0
print_scale_mm:
- 15.0
- 55.0
fdm_evidence: []
other_print_evidence:
- FTFM-enhanced soft robotic fingertips with arc-shaped and cross-shaped filiform
  pin arrays, fabrication process unstated in the abstract, Wang 2025
actuation:
- passive
- host_jaw
parameters:
- name: pin (papilla) height
  min: 1.0
  max: 4.0
  unit: mm
  note: not in source; coarse printable stand-in for roughly millimetre-scale filiform
    papillae, lower bound set by a 0.4 mm FDM nozzle
- name: pin pitch (centre-to-centre)
  min: 2.0
  max: 6.0
  unit: mm
  note: not in source; source only reports 'high density' papillae
- name: array patch diameter on fingertip
  min: 15.0
  max: 55.0
  unit: mm
  note: not in source; chosen to cover a replaceable gripper fingertip face
- name: pin caudal tilt
  min: 30.0
  max: 75.0
  unit: deg
  note: not in source; reproduces the backward curvature that makes friction directional
- name: layout strategy
  min: 1.0
  max: 2.0
  unit: code
  note: 'from source: 1 = cross-shaped array, 2 = arc-shaped array'
- name: elastic strain-energy gain of arc over cross
  min: 20.0
  max: 25.0
  unit: '%'
  note: from source (finite-element simulation)
- name: grasping force gain over smooth fingertip
  min: 20.0
  max: 35.0
  unit: '%'
  note: from source; dry contact, larger gain on smoother objects
references:
- doi: 10.1177/21695172251401339
  arxiv: null
  title: Feline Tongue-Inspired Filiform Microstructure Improving Grasp Performance
    of Soft Robotic Hands
  year: 2025
  resolved: true
tags:
- scrape
- brush
- wipe
- grasp
- clean
confidence: 0.7
status: verified
restricted: false
notes: Overlaps pad_bristle (insect grooming setae/combs, registry gap with no source
  card) as a bristle-array tip skin, and partly pad_scales for directionality; it
  differs in that the bristles are conical backward-barbed pins on a soft fingertip
  rather than a comb, and this card supplies quantitative layout evidence (arc vs
  cross, strain-energy and grasp-force gains). Candidate source card for pad_bristle.
  Abstract only - no open-access full text was available in this seed, so no geometry
  is source-reported and every dimension in parameters except the three gains and
  the two layouts is my proposal, labelled as such. Fingertip pin heights below about
  1 mm in TPU are beyond reliable FDM, hence confidence 0.7 rather than higher. bio_scale_mm
  [40, 70] mm is the whole tongue as the functional unit and is general knowledge,
  not a source figure; print_scale_mm is the pin-array patch that bonds to a fingertip.
  No instruction text was found in the fetched material.
provenance:
  query: tongue inspired soft robot surface cleaning
  seed: s077
  source: s2
  worker: s077
  batch: 1
---

# Cat tongue filiform papillae array

Organism: Felis catus (domestic cat).

Structure. The dorsum of a cat tongue is covered with dense rows of keratinised, backward-curved conical spines (filiform papillae) standing out of a soft mucosal substrate. Wang 2025 translated this into a soft robotic fingertip skin they call FTFM: an array of tapered compliant pins laid out either along arcs or in a cross-shaped grid.

Function. In the animal the papillae comb fluid and debris off the skull during grooming and grip slippery prey while lapping. In the robot the same pin field increases the number of effective contact points and local deformation, so a soft hand holds smooth objects more securely under dry contact.

Mechanism. Each pin bends and stores elastic energy under load, so the array conforms locally to the object instead of bridging it, raising both friction and conformity. The caudal tilt of the pins makes the contact directional, resisting pull-out while still allowing the surface to slide on. Abaqus finite-element comparison showed the arc layout stores 20-25% more elastic strain energy with a more uniform stress field than the cross layout, and grasping force rose 20-35% over a smooth-surfaced soft hand, the gain growing as object roughness decreased.

Scale: organism 40 to 70 mm; proposed brick 15 to 55 mm.

Other print evidence (not FDM):
- FTFM-enhanced soft robotic fingertips with arc-shaped and cross-shaped filiform pin arrays, fabrication process unstated in the abstract, Wang 2025

References:
- Feline Tongue-Inspired Filiform Microstructure Improving Grasp Performance of Soft Robotic Hands (2025), doi:10.1177/21695172251401339

Notes. Overlaps pad_bristle (insect grooming setae/combs, registry gap with no source card) as a bristle-array tip skin, and partly pad_scales for directionality; it differs in that the bristles are conical backward-barbed pins on a soft fingertip rather than a comb, and this card supplies quantitative layout evidence (arc vs cross, strain-energy and grasp-force gains). Candidate source card for pad_bristle. Abstract only - no open-access full text was available in this seed, so no geometry is source-reported and every dimension in parameters except the three gains and the two layouts is my proposal, labelled as such. Fingertip pin heights below about 1 mm in TPU are beyond reliable FDM, hence confidence 0.7 rather than higher. bio_scale_mm [40, 70] mm is the whole tongue as the functional unit and is general knowledge, not a source figure; print_scale_mm is the pin-array patch that bonds to a fingertip. No instruction text was found in the fetched material.
