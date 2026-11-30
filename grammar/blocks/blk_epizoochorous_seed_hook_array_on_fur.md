---
id: blk_epizoochorous_seed_hook_array_on_fur
name: Epizoochorous seed hook array on fur
organism: Epizoochorous alpine-meadow plants (seven unnamed forb/grass species) dispersed
  by yak, Poephagus grunniens
structure: 'A whole seed unit (diaspore) carrying stiff hooked or awned appendages
  that stand proud of its body. The recipient side is not smooth: the vector''s pelage
  varies with coat type, body height on the animal, and season, so the counter-surface
  is a fibrous pile of variable depth.'
function: The hooked unit snags the coat and is carried away, spreading plants between
  pastures; simulated fur-adhesion tests showed retention rate and retention time
  both rise with the length of the seed's adhesive structures. Seasonal coat and behaviour
  changes shifted dispersal distance in the order spring > summer > autumn > winter.
mechanism: Each appendage has to penetrate the pile far enough to bend a hair or loop
  around it; hold is then friction plus curvature, resisted by bending the hook sideways
  or straightening it. Because engagement is statistical, a longer appendage captures
  more fibres and each extra fibre adds a share of the pull-out load, which is why
  retention grew monotonically with appendage length. Too short engages nothing, and
  an over-long or over-stiff hook deflects aside instead of threading the pile.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook height above backing
  min: 2
  max: 5
  unit: mm
  note: Scout proposal; the source reports only a positive correlation between adhesive-structure
    length and retention, no absolute length.
- name: recipient pile depth engaged
  min: 3
  max: 12
  unit: mm
  note: Scout range for knitted/woven cloth and open-cell foam nap; hook height should
    sit in this band or exceed it slightly.
- name: hook areal density
  min: 4
  max: 30
  unit: per cm^2
  note: Scout proposal; total hold is the sum of engaged fibres, so density trades
    against pile access between hooks.
- name: hook tip curvature radius
  min: 0.4
  max: 1.5
  unit: mm
  note: Scout proposal scaled from the printed-burr lineage already in the library;
    tight radius resists pull-out, blunt radius survives cycling.
- name: backing thickness
  min: 2
  max: 6
  unit: mm
  note: Scout proposal; compliant backing lets individual hooks find pile height,
    stiff backing raises per-hook load.
- name: patch footprint
  min: 15
  max: 40
  unit: mm
  note: Fingertip-pad footprint for a cobot gripper, chosen to match the library's
    existing tip bricks.
- name: pull-off direction to surface normal
  min: 30
  max: 90
  unit: deg
  note: Scout proposal; the hook is directional, and the seasonal/behavioural result
    implies orientation relative to nap matters.
references:
- doi: 10.3389/fpls.2025.1569043
  arxiv: null
  title: Estimated epizoochory seed dispersal distances by grazing yak across seasons
    in an alpine meadow
  year: 2025
  resolved: true
tags:
- adhere
- capture
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: same hook family as blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop,
  blk_burdock_burr_hooked_bract_array and blk_stiffness_switchable_hooked_skin (which
  already cites Galium aparine and Xanthium sp. as burr analogues). What this card
  adds over them is a scaling rule and a test protocol rather than new geometry: retention
  rate and retention time both increase with adhesive-structure length, and attachment
  depends on the recipient coat (type, body height, season), i.e. the brick must be
  sized against the target fabric/foam pile, not in isolation. That supports a template
  family of hook heights matched to pile depth and a simulated-fur adhesion bench
  test (press, pull, count retained) as the brick''s acceptance metric. EVIDENCE LIMITS:
  read only this paper''s abstract; it gives no mm dimensions, no forces and no species
  names, so bio_scale_mm [5,30] is my estimate for a whole hooked diaspore and every
  parameter is a scout proposal, not a source value. No printed version exists in
  any source, hence empty evidence lists. The most on-topic hit for this seed, Sato,
  Goto & Koike 2023 ''Seed attachment by epizoochory depends on animal fur, body height,
  and plant phenology'' (doi 10.1016/j.actao.2023.103914), arrived with an empty abstract
  and no full text, so it is deliberately NOT cited here per the reference rule; recommend
  a full-text follow-up. print_scale_mm chosen as a fingertip hook patch consistent
  with existing tip-family bricks.'
provenance:
  query: seed hooks epizoochory attachment force
  seed: o019
  source: crossref
  worker: o019
  batch: 2
---

# Epizoochorous seed hook array on fur

Organism: Epizoochorous alpine-meadow plants (seven unnamed forb/grass species) dispersed by yak, Poephagus grunniens.

Structure. A whole seed unit (diaspore) carrying stiff hooked or awned appendages that stand proud of its body. The recipient side is not smooth: the vector's pelage varies with coat type, body height on the animal, and season, so the counter-surface is a fibrous pile of variable depth.

Function. The hooked unit snags the coat and is carried away, spreading plants between pastures; simulated fur-adhesion tests showed retention rate and retention time both rise with the length of the seed's adhesive structures. Seasonal coat and behaviour changes shifted dispersal distance in the order spring > summer > autumn > winter.

Mechanism. Each appendage has to penetrate the pile far enough to bend a hair or loop around it; hold is then friction plus curvature, resisted by bending the hook sideways or straightening it. Because engagement is statistical, a longer appendage captures more fibres and each extra fibre adds a share of the pull-out load, which is why retention grew monotonically with appendage length. Too short engages nothing, and an over-long or over-stiff hook deflects aside instead of threading the pile.

Scale: organism 5 to 30 mm; proposed brick 15 to 40 mm.

References:
- Estimated epizoochory seed dispersal distances by grazing yak across seasons in an alpine meadow (2025), doi:10.3389/fpls.2025.1569043

Notes. OVERLAP: same hook family as blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop, blk_burdock_burr_hooked_bract_array and blk_stiffness_switchable_hooked_skin (which already cites Galium aparine and Xanthium sp. as burr analogues). What this card adds over them is a scaling rule and a test protocol rather than new geometry: retention rate and retention time both increase with adhesive-structure length, and attachment depends on the recipient coat (type, body height, season), i.e. the brick must be sized against the target fabric/foam pile, not in isolation. That supports a template family of hook heights matched to pile depth and a simulated-fur adhesion bench test (press, pull, count retained) as the brick's acceptance metric. EVIDENCE LIMITS: read only this paper's abstract; it gives no mm dimensions, no forces and no species names, so bio_scale_mm [5,30] is my estimate for a whole hooked diaspore and every parameter is a scout proposal, not a source value. No printed version exists in any source, hence empty evidence lists. The most on-topic hit for this seed, Sato, Goto & Koike 2023 'Seed attachment by epizoochory depends on animal fur, body height, and plant phenology' (doi 10.1016/j.actao.2023.103914), arrived with an empty abstract and no full text, so it is deliberately NOT cited here per the reference rule; recommend a full-text follow-up. print_scale_mm chosen as a fingertip hook patch consistent with existing tip-family bricks.
