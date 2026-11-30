---
id: blk_gecko_setal_fibrillar_array
name: Gecko setal fibrillar array
organism: Gekkonidae (wall geckos), e.g. Gekko gecko
structure: Toe pads are stacks of keratinised lamellae carrying a dense carpet of
  branched setae that split into fine spatulate tips, all borne on a soft shear-compliant
  epidermal substrate.
function: Dry, reversible adhesion on rock, glass and vertical surfaces, with friction
  that is high under pull and low under forward push, so the toe sticks and releases
  on demand without glue or suction.
mechanism: Light preload plus the compliant substrate lets the tips conform to surface
  roughness until real contact area approaches apparent contact area. The hierarchical
  branching keeps each tip loaded independently, so roughness and contamination remove
  only a few contacts instead of the whole patch. Detachment requires peeling against
  the tip's tilt direction, which is what makes the adhesion directional.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tip element diameter
  min: 1
  max: 4
  unit: mm
  note: coarse FDM proxy for the setal tip scale; no source printed setae
- name: pad footprint width
  min: 40
  max: 180
  unit: mm
  note: 180 mm from Nagaoka's unit, 40 mm my fingertip suggestion
- name: preload per element
  min: 0
  max: 5
  unit: N
  note: modelled per-pin normal force (Nagaoka)
- name: engaged elements
  min: 10
  max: 100
  unit: '%'
  note: only a minority of elements touch an irregular surface (Nagaoka fit)
- name: apparent friction coefficient
  min: 1
  max: 3
  unit: '-'
  note: Nagaoka's mu-star bound; Kato's model shows it diverges as asperity angle
    approaches zero
references:
- doi: 10.1109/robio55434.2022.10011858
  arxiv: '2601.08143'
  title: A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave
    Terrain Profiles
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.16543'
  title: A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky
    Terrain
  year: 2026
  resolved: true
tags:
- adhere
- conform
confidence: 0.25
status: verified
restricted: false
notes: 'Weakest card in this seed, kept only because the seed''s friction model points
  straight at it: both papers model holding force with an apparent friction coefficient
  that depends on asperity inclination (citing Asbeck et al.), which is the mechanics
  a setal pad exploits. No source here printed or even mentioned a gecko pad, so both
  evidence lists are empty, and bio_scale_mm (lamellar pad field) is my estimate -
  individual setae are around 0.1 mm, two orders below FDM resolution, which is why
  confidence is low. Recommend a dedicated adhesion-without-vacuum seed before promoting;
  overlaps pad_scales (directional friction) and would conflict with pad_plain if
  both were fitted to one finger.'
provenance:
  query: pin array gripper
  seed: s062
  source: arxiv
  worker: s062
  batch: 1
---

# Gecko setal fibrillar array

Organism: Gekkonidae (wall geckos), e.g. Gekko gecko.

Structure. Toe pads are stacks of keratinised lamellae carrying a dense carpet of branched setae that split into fine spatulate tips, all borne on a soft shear-compliant epidermal substrate.

Function. Dry, reversible adhesion on rock, glass and vertical surfaces, with friction that is high under pull and low under forward push, so the toe sticks and releases on demand without glue or suction.

Mechanism. Light preload plus the compliant substrate lets the tips conform to surface roughness until real contact area approaches apparent contact area. The hierarchical branching keeps each tip loaded independently, so roughness and contamination remove only a few contacts instead of the whole patch. Detachment requires peeling against the tip's tilt direction, which is what makes the adhesion directional.

Scale: organism 10 to 30 mm; proposed brick 40 to 80 mm.

References:
- A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave Terrain Profiles (2026), doi:10.1109/robio55434.2022.10011858
- A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky Terrain (2026), arXiv:2603.16543

Notes. Weakest card in this seed, kept only because the seed's friction model points straight at it: both papers model holding force with an apparent friction coefficient that depends on asperity inclination (citing Asbeck et al.), which is the mechanics a setal pad exploits. No source here printed or even mentioned a gecko pad, so both evidence lists are empty, and bio_scale_mm (lamellar pad field) is my estimate - individual setae are around 0.1 mm, two orders below FDM resolution, which is why confidence is low. Recommend a dedicated adhesion-without-vacuum seed before promoting; overlaps pad_scales (directional friction) and would conflict with pad_plain if both were fitted to one finger.
