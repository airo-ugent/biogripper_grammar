---
id: blk_hook_and_loop_detachable_textile_sleeve
name: Hook-and-loop detachable textile sleeve
organism: none; hook-and-loop fastener carrying a functional textile module (surface-engineered
  loop field plus patterned adhesive film)
structure: A loop-based fabric module whose loop yarns are surface-engineered, backed
  underneath by a patterned adhesive film, and engaged by the hooks of a standard
  hook-and-loop fastener; a rigid circuit-board module and a single-carbon-microyarn
  sensor array are built into the same fastener assembly.
function: A 'stick-to-textile' mounting that lets a functional pad be put on, moved
  and swapped between many different fabric types and regions, instead of being woven
  or printed permanently into one place - for a gripper this is a disposable cleaning-media
  sleeve that snaps onto a printed fingertip pad and comes off for laundering.
mechanism: Retention is many small elastic hooks deflecting and snapping behind loop
  yarns, so shear and peel load is shared across whichever hooks happen to engage,
  which is why one fastener works on unrelated cloths. The patterned adhesive film
  adds a uniform background grip under the loop field so thin or open textiles are
  not stripped out by the hooks. The same engineered pile geometry also drives directional
  liquid transport by capillarity between the loops, so a hook field can move cleaning
  fluid as well as hold debris.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: patch_size_mm
  min: 25
  max: 60
  unit: mm
  note: proposed diameter/edge of a hook disc that clamps a cloth sleeve over a fingertip
    brick; the source reports no module dimensions
- name: loop_height_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed loop pile height to be caught by printed hooks; commercial-scale,
    not from the source
- name: adhesive_pattern_coverage_frac
  min: 0.3
  max: 0.7
  unit: fraction
  note: patterned (not continuous) film on the loop face per the abstract; coverage
    not quantified, proposed span
- name: peel_force_n
  min: null
  max: null
  unit: N
  note: not reported in the abstract; measure per DIN EN ISO 11339 (the rig used in
    Babu 2025) on microfibre, terry and foam coupons
references:
- doi: 10.1021/acs.analchem.5c01624
  arxiv: null
  title: A Single Carbon Microyarn-Based Integrated Wearable Sweat Sensor Built into
    a Hook-and-Loop Fastener.
  year: 2025
  resolved: true
tags:
- adhere
- lock
- clean
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only card: no print evidence at all (the module uses a commercial
  hook-and-loop fastener plus a PCB and a dip/patterned film), so both evidence lists
  are empty and this card cannot by itself decide the class; it is here for the detachability
  requirement. Overlaps pad_microspine (blk_independently_sprung_hook_cassette, blk_independently_sprung_hook_array_foot)
  in that both use hook fields, but those hooks grip a wall or substrate for anchoring
  while this one mates to a cloth counter-surface so the working face is consumable.
  No measured values in the abstract, so nothing to record under the brief''s rule.
  Confidence 0.6: a TPU hook disc at 25-60 mm is trivially printable and commercial
  loop fabric supplies the counter-face; reproducing the engineered capillary loop
  field by print is not demonstrated here. Doubt: the paper''s own purpose is sweat
  transport, so the pile-fluid behaviour is inferred from its abstract wording, not
  from a mechanical test.'
provenance:
  query: printed hooks textile attachment
  seed: h004
  source: s2
  worker: h004
  batch: 4
---

# Hook-and-loop detachable textile sleeve

Organism: none; hook-and-loop fastener carrying a functional textile module (surface-engineered loop field plus patterned adhesive film).

Structure. A loop-based fabric module whose loop yarns are surface-engineered, backed underneath by a patterned adhesive film, and engaged by the hooks of a standard hook-and-loop fastener; a rigid circuit-board module and a single-carbon-microyarn sensor array are built into the same fastener assembly.

Function. A 'stick-to-textile' mounting that lets a functional pad be put on, moved and swapped between many different fabric types and regions, instead of being woven or printed permanently into one place - for a gripper this is a disposable cleaning-media sleeve that snaps onto a printed fingertip pad and comes off for laundering.

Mechanism. Retention is many small elastic hooks deflecting and snapping behind loop yarns, so shear and peel load is shared across whichever hooks happen to engage, which is why one fastener works on unrelated cloths. The patterned adhesive film adds a uniform background grip under the loop field so thin or open textiles are not stripped out by the hooks. The same engineered pile geometry also drives directional liquid transport by capillarity between the loops, so a hook field can move cleaning fluid as well as hold debris.

Scale: organism 10 to 40 mm; proposed brick 25 to 60 mm.

References:
- A Single Carbon Microyarn-Based Integrated Wearable Sweat Sensor Built into a Hook-and-Loop Fastener. (2025), doi:10.1021/acs.analchem.5c01624

Notes. Abstract-only card: no print evidence at all (the module uses a commercial hook-and-loop fastener plus a PCB and a dip/patterned film), so both evidence lists are empty and this card cannot by itself decide the class; it is here for the detachability requirement. Overlaps pad_microspine (blk_independently_sprung_hook_cassette, blk_independently_sprung_hook_array_foot) in that both use hook fields, but those hooks grip a wall or substrate for anchoring while this one mates to a cloth counter-surface so the working face is consumable. No measured values in the abstract, so nothing to record under the brief's rule. Confidence 0.6: a TPU hook disc at 25-60 mm is trivially printable and commercial loop fabric supplies the counter-face; reproducing the engineered capillary loop field by print is not demonstrated here. Doubt: the paper's own purpose is sweat transport, so the pile-fluid behaviour is inferred from its abstract wording, not from a mechanical test.
