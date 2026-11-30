---
id: blk_substrate_matched_sacrificial_attachment
name: Substrate-matched sacrificial attachment failure
organism: Hedera helix (English ivy) - attachment root clusters against plaster, stone
  and host bark
structure: One cluster type meeting very different countersurfaces - smooth wall,
  rough stone, and tree bark with its own weak outer layers - so the joint is always
  two materials, ivy tissue against substrate tissue, over a shared bonded footprint.
function: 'Holds hard for decades, yet when it does let go the surface usually survives:
  the break moves to whichever side is locally weaker, and on co-occurring host trees
  it lands about evenly between the climber''s attachment system and the bark.'
mechanism: The observed failure mode of a cluster changes with which substrate it
  grew on, and the paper reads the roughly balanced split on host bark as a co-evolved
  match of strengths. Because each root is soft and highly extensible, peak stress
  is not locked into a single interface point but shared across the cluster, so the
  weakest link - a bark layer rather than the living stem - chooses where the break
  happens and caps the force returned to the surface.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tether modulus set by the biology
  min: 109.2
  max: 109.2
  unit: MPa
  note: soft enough to share load across the cluster
- name: core strength to substrate strength ratio
  min: null
  max: null
  unit: '-'
  note: the paper's balanced-failure finding implies a ratio near one on host bark;
    no number given
- name: failure-mode partition vs substrate type
  min: null
  max: null
  unit: '-'
  note: categorical in the source (interface failure, root failure, substrate bark
    failure) at different frequencies per substrate; percentages not in the abstract
- name: sacrificial liner tensile modulus target
  min: 100
  max: 250
  unit: MPa
  note: my proposal, matched to the ivy root so the pad, not the wall, is the weak
    side
- name: sacrificial liner thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: my proposal for a replaceable wiping skin over a printed finger
- name: tethers per cluster
  min: 6
  max: 30
  unit: count
  note: my proposal; load scales with count, so a torn liner loses grip gradually
- name: peel-release tab width
  min: 3
  max: 10
  unit: mm
  note: my proposal to set where the break starts, borrowing the gecko self-peel idea
references:
- doi: 10.1093/jxb/err260
  arxiv: null
  title: Structure, attachment properties, and ecological importance of the attachment
    system of English ivy (Hedera helix)
  year: 2011
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Distinct from the tether-property card although both cite Melzer et al.: there
  the payload is the material numbers, here it is the failure-site selection, which
  is what decides whether a wiping gripper marks a painted wall or leaves residue
  on it. Directly relevant to the adhesion-without-vacuum and cloth-holding classes:
  a cheap replaceable TPU liner that is always the weaker side, tuned per substrate
  (glass, tile, painted plaster, stone). Overlaps blk_gecko_toe_pad_self_peeling_release
  (release by geometry), blk_printed_foam_tpu_pad_with_taped_friction_face and blk_replaceable_nail_lip_for_thin_card_scoop
  (replaceable skins). Only the abstract was available, so several parameters are
  deliberately null rather than invented, and the printed values are labelled as my
  proposals. No print evidence at all in this seed.'
provenance:
  query: ivy adventitious root attachment
  seed: b024
  source: s2
  worker: b024
  batch: 3
---

# Substrate-matched sacrificial attachment failure

Organism: Hedera helix (English ivy) - attachment root clusters against plaster, stone and host bark.

Structure. One cluster type meeting very different countersurfaces - smooth wall, rough stone, and tree bark with its own weak outer layers - so the joint is always two materials, ivy tissue against substrate tissue, over a shared bonded footprint.

Function. Holds hard for decades, yet when it does let go the surface usually survives: the break moves to whichever side is locally weaker, and on co-occurring host trees it lands about evenly between the climber's attachment system and the bark.

Mechanism. The observed failure mode of a cluster changes with which substrate it grew on, and the paper reads the roughly balanced split on host bark as a co-evolved match of strengths. Because each root is soft and highly extensible, peak stress is not locked into a single interface point but shared across the cluster, so the weakest link - a bark layer rather than the living stem - chooses where the break happens and caps the force returned to the surface.

Scale: organism 1 to 10 mm; proposed brick 40 to 120 mm.

References:
- Structure, attachment properties, and ecological importance of the attachment system of English ivy (Hedera helix) (2011), doi:10.1093/jxb/err260

Notes. Distinct from the tether-property card although both cite Melzer et al.: there the payload is the material numbers, here it is the failure-site selection, which is what decides whether a wiping gripper marks a painted wall or leaves residue on it. Directly relevant to the adhesion-without-vacuum and cloth-holding classes: a cheap replaceable TPU liner that is always the weaker side, tuned per substrate (glass, tile, painted plaster, stone). Overlaps blk_gecko_toe_pad_self_peeling_release (release by geometry), blk_printed_foam_tpu_pad_with_taped_friction_face and blk_replaceable_nail_lip_for_thin_card_scoop (replaceable skins). Only the abstract was available, so several parameters are deliberately null rather than invented, and the printed values are labelled as my proposals. No print evidence at all in this seed.
