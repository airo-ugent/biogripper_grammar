---
id: blk_swappable_printed_thumb_angle_insert
name: Swappable printed thumb-angle insert
organism: Primates including Homo sapiens (first carpometacarpal saddle joint and
  its opposition axis); the source reports only a printed adapter
structure: The thumb does not bolt straight to the palm; it rides on a printed insert
  fitted into a palm socket, and that insert can be swapped to change the thumb's
  base angle. A dedicated motor behind it adds a thumb rotation DoF on top of the
  thumb's three flexion DoF.
function: A primate thumb hangs off a mobile saddle joint whose orientation lets the
  pad be set against different finger pairs, which is what makes precision pinch possible.
  The printed version re-sets that same opposition angle at build time and then rotates
  the thumb in use, so the hand can pluck small objects, spread wide, or cup.
mechanism: 'Making the thumb base an insert rather than a fixed boss turns the opposition
  angle into a print-time parameter: the same finger links and the same palm segments
  serve several morphologies, so the geometry that sets pinch type is the cheap part.
  The rotation servo then brings the thumb pad into the plane of the fingers, and
  the paper''s third pinch test, which added thumb rotation on top of the middle finger
  and palm, held 5.5 N against 3.5 N for thumb and index flexion alone.'
bio_scale_mm:
- 25.0
- 75.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- ISyHand thumb adapter insert plus thumb links and body, CPE HG100 with the parts'
  stated PLA, PLA+, PCTG, Onyx and flexible TPU options - Richardson 2025
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: thumb rotation DoF
  min: 1
  max: 1
  unit: joint
  note: one XC330-M288-T
- name: thumb flexion DoF
  min: 3
  max: 3
  unit: joint
  note: three XL330-M288-T, as in each finger
- name: insert opposition angle
  min: null
  max: null
  unit: deg
  note: the source states the insert can be customised to change thumb angle but never
    gives a value; span it as a template parameter, plausibly 0-90 deg
- name: insert socket footprint
  min: 20
  max: 45
  unit: mm
  note: my proposal; not dimensioned in the source
- name: pinch force with rotation used
  min: 5.5
  max: 5.5
  unit: N
  note: vs 3.5 N without palm or rotation
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- capture
- conform
confidence: 0.88
status: merged
restricted: false
notes: 'OVERLAP: brick ''finger_root'' (blk_thumb_saddle_cmc_opposition_joint), blk_coaxial_direct_driven_thumb_cmc,
  blk_saddle_thumb_with_cable_crossed, brick ''tip_nail_scoop'' for the pinch use.
  New angle: the printable contribution is the SWAPPABLE interface - one palm socket
  accepting interchangeable printed thumb inserts, so thumb angle becomes a parameter
  of a template family instead of a redesign. That is a grammar-level claim (root-hub
  interface) and the source supports the socket exists but not its dimensions. ORGANISM
  IS MY ATTRIBUTION; the paper never measures a primate CMC joint.'
provenance:
  query: Dynamixel hand
  seed: v002
  source: arxiv
  worker: v002
  batch: 2
---

# Swappable printed thumb-angle insert

Organism: Primates including Homo sapiens (first carpometacarpal saddle joint and its opposition axis); the source reports only a printed adapter.

Structure. The thumb does not bolt straight to the palm; it rides on a printed insert fitted into a palm socket, and that insert can be swapped to change the thumb's base angle. A dedicated motor behind it adds a thumb rotation DoF on top of the thumb's three flexion DoF.

Function. A primate thumb hangs off a mobile saddle joint whose orientation lets the pad be set against different finger pairs, which is what makes precision pinch possible. The printed version re-sets that same opposition angle at build time and then rotates the thumb in use, so the hand can pluck small objects, spread wide, or cup.

Mechanism. Making the thumb base an insert rather than a fixed boss turns the opposition angle into a print-time parameter: the same finger links and the same palm segments serve several morphologies, so the geometry that sets pinch type is the cheap part. The rotation servo then brings the thumb pad into the plane of the fingers, and the paper's third pinch test, which added thumb rotation on top of the middle finger and palm, held 5.5 N against 3.5 N for thumb and index flexion alone.

Scale: organism 25 to 75 mm; proposed brick 30 to 60 mm.

FDM evidence:
- ISyHand thumb adapter insert plus thumb links and body, CPE HG100 with the parts' stated PLA, PLA+, PCTG, Onyx and flexible TPU options - Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: brick 'finger_root' (blk_thumb_saddle_cmc_opposition_joint), blk_coaxial_direct_driven_thumb_cmc, blk_saddle_thumb_with_cable_crossed, brick 'tip_nail_scoop' for the pinch use. New angle: the printable contribution is the SWAPPABLE interface - one palm socket accepting interchangeable printed thumb inserts, so thumb angle becomes a parameter of a template family instead of a redesign. That is a grammar-level claim (root-hub interface) and the source supports the socket exists but not its dimensions. ORGANISM IS MY ATTRIBUTION; the paper never measures a primate CMC joint.
