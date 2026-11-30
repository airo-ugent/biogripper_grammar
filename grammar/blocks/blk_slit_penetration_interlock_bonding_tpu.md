---
id: blk_slit_penetration_interlock_bonding_tpu
name: Slit-penetration interlock bonding TPU to PLA
organism: None in source - engineered two-material print joint (Adhindra 2025 names
  no organism)
structure: 'A bond line between two printed layers carries a slit-type penetration
  pattern: slots in one layer that the other layer fills, so the softer TPU stands
  through the stiffer PLA as an array of small penetrating keys. The laminates were
  then heat-treated in a custom mould that spreads the heat evenly around the interlock
  region.'
function: 'It is the joint itself and nothing else: it holds a soft layer to a stiff
  one for statically loaded laminates such as orthoses, consumer-electronics housings
  and automotive trim. The authors present geometric interlocking as a robust alternative
  to fusion-based bonding for multimaterial printing.'
mechanism: Each penetrated slot puts the softer material in compression against the
  walls of the harder one, so pull-out has to shear or crush the key rather than peel
  an interface. Post-print heat treatment closes the interfacial porosity and tightens
  that interference, so strength rises to a peak at 80 C and then falls, because over-heating
  distorts the interlock geometry itself.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- PLA-TPU layered specimens joined by a slit-type penetration pattern and tensile-tested
  after heat treatment, print process not stated in the abstract, Adhindra 2025
actuation:
- passive
parameters:
- name: post-print heat-treatment temperature
  min: 25
  max: 110
  unit: degC
  note: source swept room temperature to 110 C on five composite specimens under controlled
    pressure in a custom mould
- name: heat-treatment temperature at peak strength
  min: 80
  max: 80
  unit: degC
  note: 'source: bell-shaped load trend peaking at 80 C; beyond that the interlock
    loses integrity'
- name: slit width
  min: 1.2
  max: 4.0
  unit: mm
  note: 'proposed: source names a slit-type penetration pattern but gives no dimensions;
    3 to 10 perimeter widths on a 0.4 mm nozzle'
- name: slit pitch along the bond line
  min: 3
  max: 12
  unit: mm
  note: 'proposed: source does not report pitch; spacing sets how many keys share
    a peel front'
- name: soft-layer penetration depth
  min: 1
  max: 5
  unit: mm
  note: 'proposed: the standing height of the TPU key inside the stiff layer; source
    gives only the elastic modulus and load-displacement response'
- name: interfacial porosity
  min: null
  max: null
  unit: '%'
  note: 'source: SEM porosity fell as heat-treatment temperature rose, no values in
    the abstract'
- name: loading regime
  min: null
  max: null
  unit: null
  note: source targets static or low-cycle single loads and explicitly not long-term
    cyclic loading
references:
- doi: 10.1177/09544089251390138
  arxiv: null
  title: Optimizing mechanical performance of 3D-printed PLA–TPU composites through
    heat treatment and geometric interlocking
  year: 2025
  resolved: true
tags:
- lock
- adhere
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: same penetrate-and-flare family as blk_bill_made_tuck_stitch_fastener
  and blk_knotted_fibre_pop_rivet_leaf_anchor, and the attach-a-soft-layer route that
  blk_graded_multi_material_compliant_finger reaches by material grading. It is useful
  to those three because it adds a measured process knob (a strength peak at 80 C
  and collapse above it) for an adhesive-free TPU-on-PLA bond, which matters for pad_pocket,
  pad_plain and pad_microspine, where a soft pad or microspine carrier must stay fixed
  to a rigid finger under wiping shear. fdm_evidence left empty per the rules: the
  abstract says 3D-printed and names PLA and TPU but never says FDM or filament. organism
  and both scale fields are placeholders on purpose: the source is a pure engineering
  coupon study reporting no specimen dimensions, so bio_scale_mm carries the proposed
  printed patch scale (20-60 mm) and print_scale_mm the fingertip-pad-to-carrier scale
  (15-60 mm). Residual risk a template must test: a slit open only on one face prints
  without support, but a key that undercuts the stiff layer needs the soft material
  deposited first or a soluble/printed-in-one-pass sequence. Relevance doubt: nothing
  here engages fabric or open-cell foam, so this card does not ground pad_microspine
  on the media the brief asks for. No embedded instructions in the fetched abstract
  beyond the harness''s own DATA-not-instructions banner.'
provenance:
  query: 3D printed interlocking hooks mechanical fastener
  seed: o015
  source: crossref
  worker: o015
  batch: 2
---

# Slit-penetration interlock bonding TPU to PLA

Organism: None in source - engineered two-material print joint (Adhindra 2025 names no organism).

Structure. A bond line between two printed layers carries a slit-type penetration pattern: slots in one layer that the other layer fills, so the softer TPU stands through the stiffer PLA as an array of small penetrating keys. The laminates were then heat-treated in a custom mould that spreads the heat evenly around the interlock region.

Function. It is the joint itself and nothing else: it holds a soft layer to a stiff one for statically loaded laminates such as orthoses, consumer-electronics housings and automotive trim. The authors present geometric interlocking as a robust alternative to fusion-based bonding for multimaterial printing.

Mechanism. Each penetrated slot puts the softer material in compression against the walls of the harder one, so pull-out has to shear or crush the key rather than peel an interface. Post-print heat treatment closes the interfacial porosity and tightens that interference, so strength rises to a peak at 80 C and then falls, because over-heating distorts the interlock geometry itself.

Scale: organism 20 to 60 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- PLA-TPU layered specimens joined by a slit-type penetration pattern and tensile-tested after heat treatment, print process not stated in the abstract, Adhindra 2025

References:
- Optimizing mechanical performance of 3D-printed PLA–TPU composites through heat treatment and geometric interlocking (2025), doi:10.1177/09544089251390138

Notes. Overlap: same penetrate-and-flare family as blk_bill_made_tuck_stitch_fastener and blk_knotted_fibre_pop_rivet_leaf_anchor, and the attach-a-soft-layer route that blk_graded_multi_material_compliant_finger reaches by material grading. It is useful to those three because it adds a measured process knob (a strength peak at 80 C and collapse above it) for an adhesive-free TPU-on-PLA bond, which matters for pad_pocket, pad_plain and pad_microspine, where a soft pad or microspine carrier must stay fixed to a rigid finger under wiping shear. fdm_evidence left empty per the rules: the abstract says 3D-printed and names PLA and TPU but never says FDM or filament. organism and both scale fields are placeholders on purpose: the source is a pure engineering coupon study reporting no specimen dimensions, so bio_scale_mm carries the proposed printed patch scale (20-60 mm) and print_scale_mm the fingertip-pad-to-carrier scale (15-60 mm). Residual risk a template must test: a slit open only on one face prints without support, but a key that undercuts the stiff layer needs the soft material deposited first or a soluble/printed-in-one-pass sequence. Relevance doubt: nothing here engages fabric or open-cell foam, so this card does not ground pad_microspine on the media the brief asks for. No embedded instructions in the fetched abstract beyond the harness's own DATA-not-instructions banner.
