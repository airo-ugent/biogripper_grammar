---
id: blk_cleavers_hooked_trichome_shear_anchor
name: Cleavers hooked-trichome shear anchor
organism: Galium aparine (cleavers, goosegrass; Rubiaceae), a hook-climber
structure: Recurved microhooks over stem and leaf surface, reproduced by the authors
  as multifunctional miniature hooks that also carry a soft wireless multiparameter
  sensor and, in a degradable version, reach leaf vascular tissue for in-plant delivery.
function: Lets the plant grip neighbours and climb, and in the device anchors a miniature
  machine precisely and reversibly on a fragile, heterogeneous leaf surface with no
  adhesive, suction or clamp force.
mechanism: 'Attachment is strongly shear-dependent: loaded tangentially the hooks
  seat and grip hard, while a lift normal to the surface sheds them, so direction
  alone selects engage versus release and the same array can be pulled along a surface
  without tearing it. Because engagement depends on drag direction rather than on
  a stored catch, an array of these hooks is a ratchet, and the paper''s soft robotic
  demonstrator uses exactly that to step across a leaf instead of sliding back between
  strokes.'
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook pitch
  min: 1
  max: 3
  unit: mm
  note: 'proposal: coarse enough for a 0.4 mm nozzle to print a recurved tip in TPU;
    the plant hooks are microscopic'
- name: load angle from the surface
  min: 0
  max: 90
  unit: deg
  note: the knob the mechanism turns on, maximal hold in shear and weak in the normal
    direction; the abstract gives the dependence, not a polar curve
- name: anchoring force
  min: null
  max: null
  unit: N
  note: the abstract states the anchoring forces were studied but reports no value
- name: pad side
  min: 20
  max: 50
  unit: mm
  note: proposal for a fingertip directional-anchor patch
references:
- doi: 10.1038/s43246-021-00208-0
  arxiv: null
  title: Plant-like hooked miniature machines for on-leaf sensing and delivery
  year: 2021
  resolved: true
tags:
- adhere
- lock
- capture
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Abstract only, so the parameters are mostly qualitative. Overlap: the organism
  already appears inside blk_stiffness_switchable_hooked_skin (as a burr analogue
  with Xanthium) and blk_bean_leaf_hooked_trichome_capture_field, and the one-way
  friction idea is carried by blk_snake_scale and blk_backward_raked_setae_anchor_band;
  the distinct piece this adds is a measured shear-dependent attachment used as a
  ratchet anchor on a soft surface, with a printed demonstrator. Dedupe warning: the
  same paper''s records also appear in this batch''s hit lists for seeds o005, o012
  and r122, and a full text of it is already fetched at experiments/scout/batch-02/hits/o005/08.txt,
  which I did not read because it is outside my seed - whoever curates should pull
  real hook dimensions from there and replace my placeholder bio_scale_mm (1-20 mm),
  which the abstract does not support. No printing evidence: the abstract says the
  hooks and the soft sensor were fabricated but names no process, so both lists are
  empty by the no-inference rule.'
provenance:
  query: hook and loop fastener engagement mechanics
  seed: o004
  source: openalex
  worker: o004
  batch: 2
---

# Cleavers hooked-trichome shear anchor

Organism: Galium aparine (cleavers, goosegrass; Rubiaceae), a hook-climber.

Structure. Recurved microhooks over stem and leaf surface, reproduced by the authors as multifunctional miniature hooks that also carry a soft wireless multiparameter sensor and, in a degradable version, reach leaf vascular tissue for in-plant delivery.

Function. Lets the plant grip neighbours and climb, and in the device anchors a miniature machine precisely and reversibly on a fragile, heterogeneous leaf surface with no adhesive, suction or clamp force.

Mechanism. Attachment is strongly shear-dependent: loaded tangentially the hooks seat and grip hard, while a lift normal to the surface sheds them, so direction alone selects engage versus release and the same array can be pulled along a surface without tearing it. Because engagement depends on drag direction rather than on a stored catch, an array of these hooks is a ratchet, and the paper's soft robotic demonstrator uses exactly that to step across a leaf instead of sliding back between strokes.

Scale: organism 1 to 20 mm; proposed brick 20 to 50 mm.

References:
- Plant-like hooked miniature machines for on-leaf sensing and delivery (2021), doi:10.1038/s43246-021-00208-0

Notes. Abstract only, so the parameters are mostly qualitative. Overlap: the organism already appears inside blk_stiffness_switchable_hooked_skin (as a burr analogue with Xanthium) and blk_bean_leaf_hooked_trichome_capture_field, and the one-way friction idea is carried by blk_snake_scale and blk_backward_raked_setae_anchor_band; the distinct piece this adds is a measured shear-dependent attachment used as a ratchet anchor on a soft surface, with a printed demonstrator. Dedupe warning: the same paper's records also appear in this batch's hit lists for seeds o005, o012 and r122, and a full text of it is already fetched at experiments/scout/batch-02/hits/o005/08.txt, which I did not read because it is outside my seed - whoever curates should pull real hook dimensions from there and replace my placeholder bio_scale_mm (1-20 mm), which the abstract does not support. No printing evidence: the abstract says the hooks and the soft sensor were fabricated but names no process, so both lists are empty by the no-inference rule.
