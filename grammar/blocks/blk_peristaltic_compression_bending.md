---
id: blk_peristaltic_compression_bending
name: Peristaltic compression-bending caterpillar finger
organism: Bombyx mori (silkworm) and other large caterpillars, body segments that
  peristaltically compress/extend and bend
structure: A soft columnar finger that shortens and thickens when compressed and curves
  when loaded, with no discrete joints; two of them oppose as a hand.
function: Adds axial compression and radial bulging to bending so a held object can
  be rotated and transported without re-grasping; the source reports a two-finger
  hand doing that and finds a time gap between the fingers is needed for stable in-hand
  manipulation.
mechanism: In the animal, body-wall muscle squeezes incompressible hemolymph so a
  segment shortens and swells, or shortens on one side and bends. The same two deformations
  in a soft finger change contact-patch size and shear direction, and alternating
  compress-bend states between opposing fingers roll the object along the grip. Deformation
  is distributed over the whole finger, so object shape and pose errors are absorbed
  by compliance.
bio_scale_mm:
- 4.0
- 8.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- tendon
parameters:
- name: finger_length_mm
  min: 40
  max: 70
  unit: mm
  note: mine
- name: convolute_pitch_mm
  min: 2
  max: 8
  unit: mm
  note: mine; bellows fold spacing that lets the column shorten and swell
- name: wall_mm
  min: 0.6
  max: 2
  unit: mm
  note: mine; below ~0.6 mm FDM folds do not print
- name: axial_compression_pct
  min: 10
  max: 40
  unit: '%'
  note: mine
- name: radial_bulge_pct
  min: 5
  max: 30
  unit: '%'
  note: mine; needs a near-incompressible core or fluid fill
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a only; PETG walls fatigue at these strains
references:
- doi: 10.1109/iros47612.2022.9982281
  arxiv: null
  title: In-hand Manipulation Exploiting Bending and Compression Deformations of Caterpillar-Locomotion-Inspired
    Fingers
  year: 2022
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract-only source (no text_file), so both evidence lists are empty and
  the actuation list is MY proposal, not the paper''s: the abstract never says how
  the fingers are driven. Overlap: pad_core (spring-lamella and buckling-post cores
  give the compress-and-bulge response) and the vertebra / log_spiral segment chains;
  new content is compression, not only bending, as a manipulation DOF for re-posing
  a cloth or instrument in hand. The same group''s 2018 stick crawler contracts its
  body with an SMA coil, so SMA/tendon variants are plausible. No dimension, force
  or pressure in the abstract; bio 4-8 mm is my estimate for a Bombyx mori abdominal
  segment (larva roughly 5 mm wide, 50 mm long, not from the source).'
provenance:
  query: caterpillar inspired gripper
  seed: c027
  source: openalex
  worker: c027
  batch: 4
---

# Peristaltic compression-bending caterpillar finger

Organism: Bombyx mori (silkworm) and other large caterpillars, body segments that peristaltically compress/extend and bend.

Structure. A soft columnar finger that shortens and thickens when compressed and curves when loaded, with no discrete joints; two of them oppose as a hand.

Function. Adds axial compression and radial bulging to bending so a held object can be rotated and transported without re-grasping; the source reports a two-finger hand doing that and finds a time gap between the fingers is needed for stable in-hand manipulation.

Mechanism. In the animal, body-wall muscle squeezes incompressible hemolymph so a segment shortens and swells, or shortens on one side and bends. The same two deformations in a soft finger change contact-patch size and shear direction, and alternating compress-bend states between opposing fingers roll the object along the grip. Deformation is distributed over the whole finger, so object shape and pose errors are absorbed by compliance.

Scale: organism 4 to 8 mm; proposed brick 40 to 70 mm.

References:
- In-hand Manipulation Exploiting Bending and Compression Deformations of Caterpillar-Locomotion-Inspired Fingers (2022), doi:10.1109/iros47612.2022.9982281

Notes. Abstract-only source (no text_file), so both evidence lists are empty and the actuation list is MY proposal, not the paper's: the abstract never says how the fingers are driven. Overlap: pad_core (spring-lamella and buckling-post cores give the compress-and-bulge response) and the vertebra / log_spiral segment chains; new content is compression, not only bending, as a manipulation DOF for re-posing a cloth or instrument in hand. The same group's 2018 stick crawler contracts its body with an SMA coil, so SMA/tendon variants are plausible. No dimension, force or pressure in the abstract; bio 4-8 mm is my estimate for a Bombyx mori abdominal segment (larva roughly 5 mm wide, 50 mm long, not from the source).
