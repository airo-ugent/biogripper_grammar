---
id: blk_tendon_loaded_claw_spine_anchor_array
name: Tendon-loaded claw-spine anchor array
organism: Insecta pretarsal claws and tarsal spines (no species named in the source
  abstract)
structure: A multi-hook foot element whose spine tips are drawn against the surface
  by one rope, so a single line preloads every hook at once; the source builds it
  as an opposed claw-spine mechanism on a ground test platform.
function: It anchors a vehicle to a coarse, unknown surface where suction, magnetism
  and adhesives all fail, and holding force is the quantity being optimised.
mechanism: Rope tension sets the normal preload on each tip, and a tip holds only
  if it catches a microprotrusion without sinking past the surface's indentation hardness.
  Too little pull and the array slips, too much and asperities shear or the tip skates
  over them, so anchoring force lives in a band rather than rising monotonically with
  pull. Multibody simulation ranked rope tension above every geometric variable, and
  the particle-swarm-optimised parameter set reaches 38.2514 N.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: maximum anchoring force after optimisation
  min: 38.2514
  max: 38.2514
  unit: N
  note: single reported optimum for the whole device, not per hook
- name: rope (tendon) tension
  min: null
  max: null
  unit: N
  note: identified as the most influential design variable; the abstract gives no
    numeric range
- name: spine tip asperity catch
  min: null
  max: null
  unit: mm
  note: tip radius must be smaller than the protrusion it is to hook; acts as a constraint
    in the optimisation
- name: surface indentation hardness limit on penetration
  min: null
  max: null
  unit: MPa
  note: second constraint; a TPU tip deforms rather than digs into hard surfaces,
    so hook geometry has to do the work
- name: claw-spine count per array
  min: null
  max: null
  unit: '-'
  note: 'a design variable, but force does not scale with count (Zhang 2026, citing
    Xiang et al.: arrangement and loading direction govern effective interlocking)'
references:
- doi: 10.1155/ijae/3377692
  arxiv: null
  title: Simulation Analysis on Influential Factors of the Anchoring Force of Claw‐Spine
    Attachment Device
  year: 2026
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract only - no text_file for this hit, so mechanism and parameters come
  from the abstract alone. Overlaps blk_opposed_flexible_claw_spine_foot_element and
  the card above in structure; its distinct contribution is the tendon/rope preload
  as the dominant variable and the paired constraint set (catch a microprotrusion
  AND stay under indentation hardness), which maps onto a gripper brick that braces
  inside a rough bore or against a wall with one pulled line. Taxon gap: the mechanism
  class asks for a named species or family and body part, and this source names only
  a generic claw-spine insect foot, so the organism field says so explicitly. Print
  scale is my proposal for a bracing pad element spanning a fingertip to a wrist-mounted
  foot (15-60 mm); no device dimensions are reported. No print process of any kind
  is mentioned (simulation plus a ground test platform), so both evidence lists are
  empty.'
provenance:
  query: fly pulvilli claw attachment rough surface
  seed: b008
  source: s2
  worker: b008
  batch: 3
---

# Tendon-loaded claw-spine anchor array

Organism: Insecta pretarsal claws and tarsal spines (no species named in the source abstract).

Structure. A multi-hook foot element whose spine tips are drawn against the surface by one rope, so a single line preloads every hook at once; the source builds it as an opposed claw-spine mechanism on a ground test platform.

Function. It anchors a vehicle to a coarse, unknown surface where suction, magnetism and adhesives all fail, and holding force is the quantity being optimised.

Mechanism. Rope tension sets the normal preload on each tip, and a tip holds only if it catches a microprotrusion without sinking past the surface's indentation hardness. Too little pull and the array slips, too much and asperities shear or the tip skates over them, so anchoring force lives in a band rather than rising monotonically with pull. Multibody simulation ranked rope tension above every geometric variable, and the particle-swarm-optimised parameter set reaches 38.2514 N.

Scale: organism 0.5 to 4 mm; proposed brick 15 to 60 mm.

References:
- Simulation Analysis on Influential Factors of the Anchoring Force of Claw‐Spine Attachment Device (2026), doi:10.1155/ijae/3377692

Notes. Abstract only - no text_file for this hit, so mechanism and parameters come from the abstract alone. Overlaps blk_opposed_flexible_claw_spine_foot_element and the card above in structure; its distinct contribution is the tendon/rope preload as the dominant variable and the paired constraint set (catch a microprotrusion AND stay under indentation hardness), which maps onto a gripper brick that braces inside a rough bore or against a wall with one pulled line. Taxon gap: the mechanism class asks for a named species or family and body part, and this source names only a generic claw-spine insect foot, so the organism field says so explicitly. Print scale is my proposal for a bracing pad element spanning a fingertip to a wrist-mounted foot (15-60 mm); no device dimensions are reported. No print process of any kind is mentioned (simulation plus a ground test platform), so both evidence lists are empty.
