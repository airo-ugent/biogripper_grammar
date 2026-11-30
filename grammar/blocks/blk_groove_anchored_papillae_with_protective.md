---
id: blk_groove_anchored_papillae_with_protective
name: Groove-anchored papillae with protective walls
organism: Bos taurus (Chinese Yellow cattle)
structure: 'Each filiform papilla rises out of a socket whose shape changes with position:
  six root types were modelled from the scans, five of them ringed by a lingual groove,
  and from that groove the tissue may throw up a second smaller papilla, a reinforcing
  rib, or a low or high lingual wall alongside the bristle.'
function: It anchors a dense bristle array that is repeatedly loaded in drag, and
  keeps the root from being crushed or torn out by coarse, abrasive forage.
mechanism: The groove and the wall beside it carry the bending load into the surrounding
  mucosa instead of concentrating it at the papilla-root interface, so the bristle
  can stay thin and low-drag while its anchor is shielded; two secondary papillae
  emerging from the same groove protect the root on the caudal half of the apex, and
  a lingual rib buttresses it on the rostral body. Where papillae emerge from grooves
  on the body they form low walls that stop forage from rolling onto the root, and
  on the lateral apex the walls are higher for harsher food. Simple groove-free roots
  on the lateral body surface keep the profile clean, which the authors read as lower
  hydraulic resistance during mastication.
bio_scale_mm:
- 0.1
- 12.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: collar_wall_height_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; cattle wall height not given, low wall on the body and high wall
    on the lateral apex are the two source cases
- name: groove_width_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed from one to three nozzle passes at 0.4 mm
- name: secondary_bristle_count
  min: 1
  max: 2
  unit: count
  note: two secondary papillae from one groove on the caudal apex half (Fu 2016)
- name: root_geometry_variants
  min: 1
  max: 6
  unit: count
  note: six root structures reported, five of them grooved; a template family, not
    one part
- name: rib_included
  min: 0
  max: 1
  unit: boolean
  note: single reinforcing rib rising from the groove, as on the rostral body
- name: bristle_height_to_wall_ratio
  min: 1
  max: 5
  unit: ratio
  note: proposed; wall should stay below the free bristle tip so it does not touch
    the worked surface
references:
- doi: 10.4067/s0717-95022016000100010
  arxiv: null
  title: Morphologic Effects of Filiform Papilla Root on the Lingual Mechanical Functions
    of Chinese Yellow Cattle
  year: 2016
  resolved: true
tags:
- scrape
- brush
- wipe
- clean
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Same seed and one shared reference with the first card, but a different mechanism:
  there it is the friction of the free bristle, here the anchoring and self-protection
  geometry that sets how tall and thin a bristle can be printed before it peels out
  of the pad. This is the brick that decides whether a TPU bristle array survives
  repeated scraping, and it prints as an ordinary overhanging rib on a 0.4 mm nozzle.
  Fu 2016 gives qualitative geometry only (no micrometre values in the abstract),
  so the bounds above are proposals; the bio scale 0.1 mm lower bound is inferred
  from ruminant filiform sizes on the sibling cards of this seed and is not stated
  for cattle.'
provenance:
  query: cattle tongue papillae prehension
  seed: s072
  source: openalex
  worker: s072
  batch: 1
---

# Groove-anchored papillae with protective walls

Organism: Bos taurus (Chinese Yellow cattle).

Structure. Each filiform papilla rises out of a socket whose shape changes with position: six root types were modelled from the scans, five of them ringed by a lingual groove, and from that groove the tissue may throw up a second smaller papilla, a reinforcing rib, or a low or high lingual wall alongside the bristle.

Function. It anchors a dense bristle array that is repeatedly loaded in drag, and keeps the root from being crushed or torn out by coarse, abrasive forage.

Mechanism. The groove and the wall beside it carry the bending load into the surrounding mucosa instead of concentrating it at the papilla-root interface, so the bristle can stay thin and low-drag while its anchor is shielded; two secondary papillae emerging from the same groove protect the root on the caudal half of the apex, and a lingual rib buttresses it on the rostral body. Where papillae emerge from grooves on the body they form low walls that stop forage from rolling onto the root, and on the lateral apex the walls are higher for harsher food. Simple groove-free roots on the lateral body surface keep the profile clean, which the authors read as lower hydraulic resistance during mastication.

Scale: organism 0.1 to 12 mm; proposed brick 15 to 45 mm.

References:
- Morphologic Effects of Filiform Papilla Root on the Lingual Mechanical Functions of Chinese Yellow Cattle (2016), doi:10.4067/s0717-95022016000100010

Notes. Same seed and one shared reference with the first card, but a different mechanism: there it is the friction of the free bristle, here the anchoring and self-protection geometry that sets how tall and thin a bristle can be printed before it peels out of the pad. This is the brick that decides whether a TPU bristle array survives repeated scraping, and it prints as an ordinary overhanging rib on a 0.4 mm nozzle. Fu 2016 gives qualitative geometry only (no micrometre values in the abstract), so the bounds above are proposals; the bio scale 0.1 mm lower bound is inferred from ruminant filiform sizes on the sibling cards of this seed and is not stated for cattle.
