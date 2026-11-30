---
id: blk_mushroom_cap_probabilistic_fabric_snag
name: Mushroom-cap probabilistic fabric snag field
organism: None (mushroom-cap pileus-on-stem silhouette used as a shape analogue for
  a soft fastener)
structure: An elastomer face patterned with a dense field of soft micrometric features
  shaped like a mushroom - narrow neck flaring into an overhanging cap - produced
  as a repeatable surface pattern rather than as discrete rigid hooks.
function: Holds cloth and other looped or fibrous surfaces by many small chances of
  snagging, and releases without cutting or abrading the fibres, which rigid hook-and-loop
  does.
mechanism: 'Attachment is probabilistic interlocking: each cap either catches a fibre
  loop or does not, so array attachment force grows with feature density while the
  load is shared over the engaged features in the manner of fibre-bundle models. Total
  force and single-feature force move in opposite directions - individual features
  are stronger on a low-density surface - so the design is set by how many catches
  the duty cycle needs. Because the features are soft and overhanging, release happens
  by large elastic deformation instead of fibre rupture.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Soft surface patterned with micrometric mushroom-shaped features; fabrication process
  not stated in the abstract available ('a scalable experimental approach'), Sharma,
  Saggiomo, van der Doef & Kamperman 2021
actuation:
- passive
- host_jaw
parameters:
- name: feature_density
  min: null
  max: null
  unit: features/cm2
  note: source reports only the trend (higher density = higher array attachment, lower
    per-feature strength); no areal number in the abstract I have
- name: feature_height
  min: 1.5
  max: 4.0
  unit: mm
  note: my proposal for FDM printing in TPU; the source features are micrometric
- name: cap_to_stem_diameter_ratio
  min: 2
  max: 4
  unit: ratio
  note: proposed overhang needed to catch a fibre loop; the abstract gives the mushroom
    shape but no proportions
- name: elastomer_shore_hardness
  min: 60
  max: 95
  unit: Shore A
  note: 'proposal: soft enough to snap over a loop without cutting it, stiff enough
    to hold; source says ''soft'' only'
- name: attachment_force_with_density
  min: null
  max: null
  unit: N
  note: quantified by rheometric and video-based tests in the source; magnitudes not
    in the abstract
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
- capture
- clean
confidence: 0.68
status: verified
restricted: false
notes: 'Likely duplicates blk_mushroom_cap_soft_probabilistic_snag (that card''s name
  mirrors this paper''s ''probabilistic fastener'' wording), and sits next to blk_hook_patch_carrier_for_loop_faced_pads
  and blk_knit_loop_pitched_compliant_hook_array. Kept because it adds two things
  the library states nowhere: the density / per-feature-strength trade-off with a
  fibre-bundle load-sharing explanation, and non-destructive attachment to fabric,
  which is the exact requirement for a brick that carries a cleaning cloth over painted
  or delicate surfaces. Nearest FDM-printable reading: TPU cap pillars 1.5-4 mm on
  a 20-50 mm pad, engaged by the host jaw''s normal force and peeled off by reversing
  the stroke. Abstract-only read (no full text was fetched for this hit), so every
  geometry value is my proposal and flagged as such; bio_scale_mm is a compromise
  since the source names no organism. No FDM evidence in this source.'
provenance:
  query: hooked microstructure attachment
  seed: ro020
  source: openalex
  worker: ro020
  batch: 3
---

# Mushroom-cap probabilistic fabric snag field

Organism: None (mushroom-cap pileus-on-stem silhouette used as a shape analogue for a soft fastener).

Structure. An elastomer face patterned with a dense field of soft micrometric features shaped like a mushroom - narrow neck flaring into an overhanging cap - produced as a repeatable surface pattern rather than as discrete rigid hooks.

Function. Holds cloth and other looped or fibrous surfaces by many small chances of snagging, and releases without cutting or abrading the fibres, which rigid hook-and-loop does.

Mechanism. Attachment is probabilistic interlocking: each cap either catches a fibre loop or does not, so array attachment force grows with feature density while the load is shared over the engaged features in the manner of fibre-bundle models. Total force and single-feature force move in opposite directions - individual features are stronger on a low-density surface - so the design is set by how many catches the duty cycle needs. Because the features are soft and overhanging, release happens by large elastic deformation instead of fibre rupture.

Scale: organism 1 to 5 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Soft surface patterned with micrometric mushroom-shaped features; fabrication process not stated in the abstract available ('a scalable experimental approach'), Sharma, Saggiomo, van der Doef & Kamperman 2021

References:
- Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic fastener (2021), doi:10.1116/6.0000634

Notes. Likely duplicates blk_mushroom_cap_soft_probabilistic_snag (that card's name mirrors this paper's 'probabilistic fastener' wording), and sits next to blk_hook_patch_carrier_for_loop_faced_pads and blk_knit_loop_pitched_compliant_hook_array. Kept because it adds two things the library states nowhere: the density / per-feature-strength trade-off with a fibre-bundle load-sharing explanation, and non-destructive attachment to fabric, which is the exact requirement for a brick that carries a cleaning cloth over painted or delicate surfaces. Nearest FDM-printable reading: TPU cap pillars 1.5-4 mm on a 20-50 mm pad, engaged by the host jaw's normal force and peeled off by reversing the stroke. Abstract-only read (no full text was fetched for this hit), so every geometry value is my proposal and flagged as such; bio_scale_mm is a compromise since the source names no organism. No FDM evidence in this source.
