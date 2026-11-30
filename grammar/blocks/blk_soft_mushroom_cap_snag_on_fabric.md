---
id: blk_soft_mushroom_cap_snag_on_fabric
name: Soft mushroom-cap snag on fabric
organism: Fungal mushroom-cap profile as the feature shape; probabilistic burr-type
  interlock as the device family
structure: A soft surface patterned with microscopic stalks that end in widened mushroom
  caps, at variable areal density, pressing directly against woven fabric rather than
  against a matching hook face.
function: Grips textiles by non-destructive mechanical snagging - it holds a cloth
  without tearing or abrading it, which is exactly what hook-and-loop does to fabrics.
  Attaching force is a design variable set by patterning density.
mechanism: 'Each cap catches on yarns and slips off them by stalk bending and cap
  lift-off, so attachment is probabilistic: only the features that land on a yarn
  contribute. Total force grows with feature density, but per-feature strength is
  higher where the density is low, because a sparse array shares load better - the
  same load-sharing logic as a fiber-bundle model, so there is an optimum density
  rather than a maximum one. Quantification is by rheometric pull and video tracking,
  which gives force per unit area and the statistics of which features fail.'
bio_scale_mm:
- 0.001
- 0.01
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: feature size
  min: null
  max: null
  unit: mm
  note: abstract says micrometric caps; no number given, and it is below FDM resolution
- name: feature areal density
  min: null
  max: null
  unit: features/cm2
  note: 'the main tuning knob: higher density -> higher total attachment force'
- name: individual feature strength
  min: null
  max: null
  unit: null
  note: inversely related to density because of load sharing in the bundle
- name: attachment force per area
  min: null
  max: null
  unit: N/cm2
  note: measured rheometrically and by video analysis; values are in figures I could
    not open
- name: counter-surface
  min: null
  max: null
  unit: null
  note: fabrics, non-destructive; no specific counter-face needed, unlike Velcro
- name: cap profile
  min: null
  max: null
  unit: null
  note: mushroom (overhanging cap on a narrower neck) is what makes the snag compliant
    in shear and strong in pull-off
references:
- doi: 10.1116/6.0000634
  arxiv: null
  title: 'Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic
    fastener'
  year: 2021
  resolved: true
tags:
- adhere
- lock
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: Overlaps blk_mushroom_cap_soft_probabilistic_snag and neighbours blk_beetle_mushroom_shaped_fibrillar_pad
  and blk_low_friction_shearing_mushroom_array; the distinctive content is the density
  trade-off (more features give more force but weaker individual features) and the
  explicit non-destructive-on-fabric claim, which is the gap this seed exists for
  - a wiping pad that holds cloth without wrecking the cloth. Only the abstract was
  available for this hit, so all parameter values are null and the fabrication route
  is unknown to me (the abstract says a scalable preparation approach without naming
  a process), therefore both evidence lists are empty. bio_scale_mm [0.001, 0.01]
  is the micrometric feature size from the abstract, flagged as such since the functional
  unit here is a patterned patch, not one cap; I could not report the patch size honestly
  as a biological scale. Print_scale_mm 25-80 mm fingertip pad; FDM cannot make 10
  um caps, so the printable version has to move to ~1 mm stalks with overhanging heads
  and rely on the same snag principle that commercial mm-scale mushroom-stem tape
  does - that scale-up is the main doubt and the reason confidence sits at 0.5.
provenance:
  query: hook and loop fastener mechanics
  seed: ro007
  source: openalex
  worker: ro007
  batch: 3
---

# Soft mushroom-cap snag on fabric

Organism: Fungal mushroom-cap profile as the feature shape; probabilistic burr-type interlock as the device family.

Structure. A soft surface patterned with microscopic stalks that end in widened mushroom caps, at variable areal density, pressing directly against woven fabric rather than against a matching hook face.

Function. Grips textiles by non-destructive mechanical snagging - it holds a cloth without tearing or abrading it, which is exactly what hook-and-loop does to fabrics. Attaching force is a design variable set by patterning density.

Mechanism. Each cap catches on yarns and slips off them by stalk bending and cap lift-off, so attachment is probabilistic: only the features that land on a yarn contribute. Total force grows with feature density, but per-feature strength is higher where the density is low, because a sparse array shares load better - the same load-sharing logic as a fiber-bundle model, so there is an optimum density rather than a maximum one. Quantification is by rheometric pull and video tracking, which gives force per unit area and the statistics of which features fail.

Scale: organism 0.001 to 0.01 mm; proposed brick 25 to 80 mm.

References:
- Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic fastener (2021), doi:10.1116/6.0000634

Notes. Overlaps blk_mushroom_cap_soft_probabilistic_snag and neighbours blk_beetle_mushroom_shaped_fibrillar_pad and blk_low_friction_shearing_mushroom_array; the distinctive content is the density trade-off (more features give more force but weaker individual features) and the explicit non-destructive-on-fabric claim, which is the gap this seed exists for - a wiping pad that holds cloth without wrecking the cloth. Only the abstract was available for this hit, so all parameter values are null and the fabrication route is unknown to me (the abstract says a scalable preparation approach without naming a process), therefore both evidence lists are empty. bio_scale_mm [0.001, 0.01] is the micrometric feature size from the abstract, flagged as such since the functional unit here is a patterned patch, not one cap; I could not report the patch size honestly as a biological scale. Print_scale_mm 25-80 mm fingertip pad; FDM cannot make 10 um caps, so the printable version has to move to ~1 mm stalks with overhanging heads and rely on the same snag principle that commercial mm-scale mushroom-stem tape does - that scale-up is the main doubt and the reason confidence sits at 0.5.
