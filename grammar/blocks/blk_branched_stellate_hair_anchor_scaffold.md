---
id: blk_branched_stellate_hair_anchor_scaffold
name: Branched stellate hair anchor scaffold
organism: Solanum melongena (eggplant) and Solanum sisymbriifolium stellate trichomes;
  Cucumis sativus cone-shaped hairs; Aquilegia vulgaris, Robinia pseudoacacia, Trifolium
  montanum wax-plus-hair surfaces
structure: Star-shaped multicellular hairs with a vertical arm standing off the surface
  and accumbent side arms lying nearly parallel to it, so the leaf is held under a
  branched three-dimensional scaffold instead of a sheet; dense on eggplant and other
  solanaceous hosts, sometimes over a wax bloom.
function: 'For insects it is the anchorage network that makes an otherwise ungraspable
  waxy leaf walkable: the stink bug Nezara pulled harder on the stellate hairs of
  eggplant than on smooth glass, and Serangium japonicum attached very well to dense
  stellate hairs and still well on cone-shaped cucumber hairs. For the plant the same
  cover is a barrier that slows young larvae and deters other visitors.'
mechanism: A claw tip lands on a side arm and its groove fits that arm's width, so
  pulling load goes into bending the arm against the claw rather than sliding off,
  which is why the arm cross-section and spacing matter more than the leaf underneath.
  Because the arms are soft, unbranched or stellate hairs of the right compliance,
  they behave as many small form-closure anchors that a rigid smooth pad cannot contact.
  Where wax and hairs coexist, the raised scaffold supplies grip even where the pad
  is defeated by the anti-adhesive bloom.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: arm layout
  min: null
  max: null
  unit: 'null'
  note: one vertical arm plus accumbent side arms lying along the surface; the side
    arms are the gripping members
- name: side arm width to claw groove width
  min: null
  max: null
  unit: ratio
  note: the fit of claw groove to abundant side-arm width is the proposed reason for
    high attachment (Yao et al. 2021, summarised in Salerno 2022); no dimensions given
- name: scaffold coverage
  min: null
  max: null
  unit: '%'
  note: described as dense stellate cover; high density both aids claws and slows
    larvae
- name: arm stiffness
  min: null
  max: null
  unit: N/m
  note: attachment enhancement scales with hair stiffness, so arms must bend into
    the hook but not collapse
- name: underlying surface wettability
  min: 51
  max: 108
  unit: deg water contact angle
  note: hydrophilic glass 51.7 deg versus resin leaf replica 107.8 deg in Salerno
    2022, the anti-adhesive background a hair scaffold has to beat
references:
- doi: 10.1007/s00359-022-01554-1
  arxiv: null
  title: Coleoptera claws and trichome interlocking
  year: 2022
  resolved: true
- doi: 10.1007/s00359-024-01698-2
  arxiv: null
  title: 'Mechanoecology: biomechanical aspects of insect-plant interactions'
  year: 2024
  resolved: true
- doi: 10.1139/cjb-2019-0144
  arxiv: null
  title: Plant trichomes and the biomechanics of defense in various systems, with
    Solanaceae as a model
  year: 2019
  resolved: true
tags:
- grasp
- lock
- conform
- adhere
confidence: 0.42
status: verified
restricted: false
notes: 'This is the counterpart brick to the hook cards: a branched pile tile that
  makes a smooth surface grippable, so a printed sleeve or a hook-and-pile pair on
  the two jaws of a cleaning gripper, and the printed analogue of the loop side of
  a fabric. No existing brick covers a branched scaffold; loosest overlap is pad_bristle,
  blk_tapered_rooted_hair_bristle_array and blk_dense_bristle_field_transmitting_sustained_shear,
  all of which are simple rooted bristles rather than multi-arm stars. Sources are
  biological measurements only, no one printed or robotised a stellate hair, so both
  print-evidence lists are empty and print_scale_mm (a 20-50 mm tile standing in for
  a leaf patch) is my own engineering guess. bio_scale_mm is the stellate canopy over
  a leaf patch, flagged as not numerically reported. Confidence 0.42 is a fabrication
  penalty, not a mechanism doubt: overhanging side arms in soft TPU need support structure
  and the removal of support from a compliant branched array is the likely failure
  mode; a two-stage printed assembly or a cast branch on a printed root is the practical
  route. Note also the conflicting selectivity: the same cover that helps claws of
  some insects deters larvae of others, so the arm height and stiffness must be sized
  for the intended counterpart hook.'
provenance:
  query: plant trichome hooks insect attachment
  seed: o012
  source: openalex
  worker: o012
  batch: 2
---

# Branched stellate hair anchor scaffold

Organism: Solanum melongena (eggplant) and Solanum sisymbriifolium stellate trichomes; Cucumis sativus cone-shaped hairs; Aquilegia vulgaris, Robinia pseudoacacia, Trifolium montanum wax-plus-hair surfaces.

Structure. Star-shaped multicellular hairs with a vertical arm standing off the surface and accumbent side arms lying nearly parallel to it, so the leaf is held under a branched three-dimensional scaffold instead of a sheet; dense on eggplant and other solanaceous hosts, sometimes over a wax bloom.

Function. For insects it is the anchorage network that makes an otherwise ungraspable waxy leaf walkable: the stink bug Nezara pulled harder on the stellate hairs of eggplant than on smooth glass, and Serangium japonicum attached very well to dense stellate hairs and still well on cone-shaped cucumber hairs. For the plant the same cover is a barrier that slows young larvae and deters other visitors.

Mechanism. A claw tip lands on a side arm and its groove fits that arm's width, so pulling load goes into bending the arm against the claw rather than sliding off, which is why the arm cross-section and spacing matter more than the leaf underneath. Because the arms are soft, unbranched or stellate hairs of the right compliance, they behave as many small form-closure anchors that a rigid smooth pad cannot contact. Where wax and hairs coexist, the raised scaffold supplies grip even where the pad is defeated by the anti-adhesive bloom.

Scale: organism 5 to 30 mm; proposed brick 20 to 50 mm.

References:
- Coleoptera claws and trichome interlocking (2022), doi:10.1007/s00359-022-01554-1
- Mechanoecology: biomechanical aspects of insect-plant interactions (2024), doi:10.1007/s00359-024-01698-2
- Plant trichomes and the biomechanics of defense in various systems, with Solanaceae as a model (2019), doi:10.1139/cjb-2019-0144

Notes. This is the counterpart brick to the hook cards: a branched pile tile that makes a smooth surface grippable, so a printed sleeve or a hook-and-pile pair on the two jaws of a cleaning gripper, and the printed analogue of the loop side of a fabric. No existing brick covers a branched scaffold; loosest overlap is pad_bristle, blk_tapered_rooted_hair_bristle_array and blk_dense_bristle_field_transmitting_sustained_shear, all of which are simple rooted bristles rather than multi-arm stars. Sources are biological measurements only, no one printed or robotised a stellate hair, so both print-evidence lists are empty and print_scale_mm (a 20-50 mm tile standing in for a leaf patch) is my own engineering guess. bio_scale_mm is the stellate canopy over a leaf patch, flagged as not numerically reported. Confidence 0.42 is a fabrication penalty, not a mechanism doubt: overhanging side arms in soft TPU need support structure and the removal of support from a compliant branched array is the likely failure mode; a two-stage printed assembly or a cast branch on a printed root is the practical route. Note also the conflicting selectivity: the same cover that helps claws of some insects deters larvae of others, so the arm height and stiffness must be sized for the intended counterpart hook.
