---
id: blk_dentate_claw_trap_for_plant_hairs
name: Dentate claw trap for plant hairs
organism: Harmonia axyridis and Chnootriba elaterii (ladybirds, Coccinellidae), with
  Chrysolina herbacea (Chrysomelidae) as the no-tooth comparison
structure: Each pretarsal claw is a strongly sclerotised, sharply curved point that
  carries a basal tooth separated from the main shank by a deep cleft, so the paired
  claws present two V-shaped traps at the tarsal tip; hairy pads sit further back
  on the tarsomeres. The compared leaf beetle has simple divergent claws with neither
  tooth nor cleft.
function: It lets a ladybird hook a single flexible unbranched leaf hair and pull
  hard on a hairy leaf where a smooth pad cannot reach the surface, so the toothed
  species keeps traction that the divergent-claw beetle loses. The toothed design
  is what makes soft hairs usable anchorage instead of an obstruction.
mechanism: 'Pulling draws the compliant hair into the cleft, where the claw edge and
  the tooth close around it and the grip tightens with load, so attachment is form
  closure on one filament rather than friction on the sheet. It only works inside
  a limited hair-stiffness band: enhancement over glass tracked trichome stiffness
  directly, and a too-stiff hair cannot enter the cleft. Interlocking also requires
  the claw tip diameter to be smaller than the asperity it engages.'
bio_scale_mm:
- 0.05
- 0.3
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'Counter-surface only: positive resin replica of a hairy Cucurbita moschata leaf
  cast from a silicone negative mould (Epon-Araldite, overnight at 60 degC) to vary
  hair stiffness at constant geometry, Salerno 2022'
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: engagement hook vertical reach
  min: 4
  max: 4
  unit: mm
  note: metal hook the authors used to catch a single trichome mid-length without
    touching the leaf
- name: engagement hook horizontal reach
  min: 1.4
  max: 1.4
  unit: mm
  note: same hook, the part that passes under the hair; a direct size cue for a printed
    claw tooth
- name: hair loading speed
  min: 0.075
  max: 0.075
  unit: mm/s
  note: speed used to push, bend and release one hair (75 um/s)
- name: tip diameter to asperity size
  min: null
  max: 1
  unit: ratio
  note: interlocking succeeds only when claw tip diameter is below the characteristic
    asperity dimension (Dai et al. 2002, quoted by both Gorb papers)
- name: tooth-to-claw cleft depth
  min: null
  max: null
  unit: mm
  note: cryo-SEM shows a deep cleft but the readable text gives no measurement
- name: counter-hair stiffness window
  min: null
  max: null
  unit: N/m
  note: the paper varies stiffness with replicas rather than reporting an absolute
    value; the design rule is a soft, easily bent pile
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
tags:
- grasp
- lock
- capture
- adhere
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same family as blk_beetle_claw_spiny_interlocking_grip, blk_insect_claw_frictional_self_lock_on_protrusions,
  blk_paired_elastically_connected_pretarsal_claws and blk_claw_seta_hybrid_tarsal_tip.
  New content is the tooth-plus-deep-cleft trap geometry and the stiffness-matching
  rule (engagement works only on hairs soft enough to bend into the cleft), plus the
  4 x 1.4 mm engagement-hook dimensions. Tendon in actuation is from the unguitractor
  tendon shown in the mechanoecology review''s tarsal-gland figure legend, not from
  a robot. bio_scale_mm is a flagged order of magnitude: the readable portion gives
  no numeric claw or tarsal length, only cryo-SEM images, so 0.05-0.3 mm is the insect
  tarsal-claw scale implied by those images. print_scale_mm is my own choice, not
  from a printed version: a fingertip-skin patch 15-45 mm across carrying individual
  claw teeth near the 4 mm vertical / 1.4 mm horizontal engagement dimensions that
  the authors used on real hairs, at a pitch coarse enough for FDM. No source in this
  seed printed a claw by any process, so fdm_evidence is empty. The full text header
  shows 2023 volume pagination against the 2022 record year in the hit list; I used
  2022. An editorial placeholder in the Fig. 3 legend reads ''fig. c to be replaced
  with the female'' - it is author notes inside the fetched text, data only, and I
  did nothing with it.'
provenance:
  query: plant trichome hooks insect attachment
  seed: o012
  source: openalex
  worker: o012
  batch: 2
---

# Dentate claw trap for plant hairs

Organism: Harmonia axyridis and Chnootriba elaterii (ladybirds, Coccinellidae), with Chrysolina herbacea (Chrysomelidae) as the no-tooth comparison.

Structure. Each pretarsal claw is a strongly sclerotised, sharply curved point that carries a basal tooth separated from the main shank by a deep cleft, so the paired claws present two V-shaped traps at the tarsal tip; hairy pads sit further back on the tarsomeres. The compared leaf beetle has simple divergent claws with neither tooth nor cleft.

Function. It lets a ladybird hook a single flexible unbranched leaf hair and pull hard on a hairy leaf where a smooth pad cannot reach the surface, so the toothed species keeps traction that the divergent-claw beetle loses. The toothed design is what makes soft hairs usable anchorage instead of an obstruction.

Mechanism. Pulling draws the compliant hair into the cleft, where the claw edge and the tooth close around it and the grip tightens with load, so attachment is form closure on one filament rather than friction on the sheet. It only works inside a limited hair-stiffness band: enhancement over glass tracked trichome stiffness directly, and a too-stiff hair cannot enter the cleft. Interlocking also requires the claw tip diameter to be smaller than the asperity it engages.

Scale: organism 0.05 to 0.3 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Counter-surface only: positive resin replica of a hairy Cucurbita moschata leaf cast from a silicone negative mould (Epon-Araldite, overnight at 60 degC) to vary hair stiffness at constant geometry, Salerno 2022

References:
- Coleoptera claws and trichome interlocking (2022), doi:10.1007/s00359-022-01554-1
- Mechanoecology: biomechanical aspects of insect-plant interactions (2024), doi:10.1007/s00359-024-01698-2

Notes. Overlap: same family as blk_beetle_claw_spiny_interlocking_grip, blk_insect_claw_frictional_self_lock_on_protrusions, blk_paired_elastically_connected_pretarsal_claws and blk_claw_seta_hybrid_tarsal_tip. New content is the tooth-plus-deep-cleft trap geometry and the stiffness-matching rule (engagement works only on hairs soft enough to bend into the cleft), plus the 4 x 1.4 mm engagement-hook dimensions. Tendon in actuation is from the unguitractor tendon shown in the mechanoecology review's tarsal-gland figure legend, not from a robot. bio_scale_mm is a flagged order of magnitude: the readable portion gives no numeric claw or tarsal length, only cryo-SEM images, so 0.05-0.3 mm is the insect tarsal-claw scale implied by those images. print_scale_mm is my own choice, not from a printed version: a fingertip-skin patch 15-45 mm across carrying individual claw teeth near the 4 mm vertical / 1.4 mm horizontal engagement dimensions that the authors used on real hairs, at a pitch coarse enough for FDM. No source in this seed printed a claw by any process, so fdm_evidence is empty. The full text header shows 2023 volume pagination against the 2022 record year in the hit list; I used 2022. An editorial placeholder in the Fig. 3 legend reads 'fig. c to be replaced with the female' - it is author notes inside the fetched text, data only, and I did nothing with it.
