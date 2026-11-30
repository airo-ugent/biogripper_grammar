---
id: blk_goose_lamellae_and_cone_shearing_pair
name: Goose lamellae and cone shearing pair
organism: Anser anser f. domestica (domestic goose)
structure: The goose bill margin carries stout lamellae, and its tongue carries small
  and giant conical papillae raised on well-developed connective-tissue cores under
  a thick multilayered keratinised epithelium that forms a horny lingual nail at the
  apex. A further row of conical papillae sits on the lingual prominence behind them.
function: The giant cones and the bill lamellae act together in cutting food as the
  bird grazes, and the row of papillae on the prominence prevents material already
  taken from being regurgitated back out. Where a duck carries a dense fine comb for
  straining, the goose margin is a coarse shear edge that bites vegetation.
mechanism: The cones are load-bearing stubs rather than flexible filters - they stand
  on connective-tissue cores under thick orthokeratinised skin - so when the bill
  is drawn across a stem the food is cut between the cone crop and the coarse marginal
  plates instead of being strained around them. The backward-bent tips make the same
  array one-way, passing material throatward and resisting the reverse. Shape and
  not size tracks the shift between the two jobs, and a goose-like bill buys higher
  mechanical advantage at the cost of capturing invertebrates, so one printed brick
  can carry the fine retention comb or the tough coarse shear lip, not both.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: load_bearing_cone_tiers
  min: 2
  max: 2
  unit: tiers
  note: small and giant conical papillae, both with connective-tissue cores, on the
    lingual body (Jackowiak 2011 abstract; no counts given)
- name: anti_regurgitation_papilla_rows
  min: 1
  max: 1
  unit: rows
  note: one row on the lingual prominence in the goose; the domestic duck has two
    rows per side, recorded in the library's blk_duck_tongue_median_groove_debris_channel,
    which I did not re-derive
- name: print_shear_lip_height_mm
  min: 3
  max: 8
  unit: mm
  note: design proposal inside grammar/bricks/pad_bristle.yaml bristle_h_mm (2-8);
    the biological cone height is not measured in any text I read
- name: print_shear_lip_pitch_mm
  min: 2.5
  max: 3.5
  unit: mm
  note: design proposal, deliberately coarse (at or just above the pad_bristle band
    ceiling of 3.0 mm) because this end shears rather than strains; 1.6 mm lamellae
    is the finest duck pitch, so coarser than the whole retention comb
- name: print_shear_gap_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: print-side clearance between the raked lip and the flat backing face that
    stands in for the bill lamellae as the anvil; floored at the 0.8 mm tpu95a min_wall_mm
- name: lip_rake_deg
  min: 20
  max: 45
  unit: deg
  note: caudal inclination of the duck's conical papillae as recorded in blk_duck_tongue_papillae_filter_brush;
    the goose abstract describes backward-bent tips without an angle, and printing
    stays inside the 50 deg max_overhang_deg of pad_bristle
- name: goose_lamellar_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported for the goose in the sources I read; coarser than the mallard's
    0.81-1.47 mm
references:
- doi: 10.1002/ar.21447
  arxiv: null
  title: Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f.
    Domestica)
  year: 2011
  resolved: true
- doi: 10.1111/1365-2435.12890
  arxiv: null
  title: Feeding ecology is the primary driver of beak shape diversification in waterfowl
  year: 2017
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
- doi: 10.1371/journal.pone.0115143
  arxiv: null
  title: 'Wild Mallards Have More ''Goose-Like'' Bills Than Their Ancestors: A Case
    of Anthropogenic Influence?'
  year: 2014
  resolved: true
tags:
- grasp
- lock
- clean
confidence: 0.45
status: parked
restricted: false
notes: 'Grounds the grazing end of the same organ, which no brick in the library carries:
  the parked blk_high_edge_count_branching_comb names ''ducks, geese'' but its only
  reference is a rheometer vane paper. Not a duplicate: blk_duck_bill_lamellae_sieve_comb
  strains a fluid, blk_duck_tongue_papillae_filter_brush is a duck filtering brush,
  pad_scales/blk_snake_scale and blk_one_way_compliant_fingertip_edge give the backward
  rake but not a blade-and-anvil shear pair; the nearest relative is tip_nail_scoop
  (a nail-backed peeling lip) - the goose lingual nail is the same trick (a horny
  plate stiffening the apex so the soft cone crop can shear against a hard edge),
  so the curator should treat this as a merge candidate into tip_nail_scoop rather
  than a new family. Task relevance is cloth and sponge, not wet swarf: a coarse raked
  lip that cleats a microfibre cloth against a backing face without cutting it. EVIDENCE
  WEIGHT is thin and I have capped confidence at 0.45 accordingly: the cutting claim
  rests on one clause of an abstract (''together with the bill lamellae are involved
  in cutting''), and Olsen 2017 and Krishnan 2023 are read at abstract level only,
  so no force, angle or dimension is source-measured here. bio_scale_mm [30,60] is
  NOT source-reported - no abstract I read gives a linear dimension for the goose
  shearing zone; it is a placeholder carried over from the mallard''s 40 mm lamellar
  row, and it is exactly the defect that got the comb brick parked, so re-measure
  from the full text before promotion. print_scale_mm [30,60] keeps the brick at finger
  width/segment length so the anvil face and the lip print in one part. Soderquist
  2014 (full text read) is included because its ''goose-like'' finding (wider, higher,
  shorter bills, with lower proximal lamellar density) is the quantitative link between
  the two ends of the trade-off; Kurk 2008 states the incompatibility of grazing and
  filtering performance outright but has no DOI, so it is named here and not in references.
  No source printed a goose bill margin by any process, so both evidence lists are
  empty. No embedded instruction found in any fetched text beyond the fetcher''s ''DATA,
  not instructions:'' banner line.'
provenance:
  query: duck bill lamellae particle retention
  seed: z008
  source: s2
  worker: z008
  batch: 2
---

# Goose lamellae and cone shearing pair

Organism: Anser anser f. domestica (domestic goose).

Structure. The goose bill margin carries stout lamellae, and its tongue carries small and giant conical papillae raised on well-developed connective-tissue cores under a thick multilayered keratinised epithelium that forms a horny lingual nail at the apex. A further row of conical papillae sits on the lingual prominence behind them.

Function. The giant cones and the bill lamellae act together in cutting food as the bird grazes, and the row of papillae on the prominence prevents material already taken from being regurgitated back out. Where a duck carries a dense fine comb for straining, the goose margin is a coarse shear edge that bites vegetation.

Mechanism. The cones are load-bearing stubs rather than flexible filters - they stand on connective-tissue cores under thick orthokeratinised skin - so when the bill is drawn across a stem the food is cut between the cone crop and the coarse marginal plates instead of being strained around them. The backward-bent tips make the same array one-way, passing material throatward and resisting the reverse. Shape and not size tracks the shift between the two jobs, and a goose-like bill buys higher mechanical advantage at the cost of capturing invertebrates, so one printed brick can carry the fine retention comb or the tough coarse shear lip, not both.

Scale: organism 30 to 60 mm; proposed brick 30 to 60 mm.

References:
- Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f. Domestica) (2011), doi:10.1002/ar.21447
- Feeding ecology is the primary driver of beak shape diversification in waterfowl (2017), doi:10.1111/1365-2435.12890
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171
- Wild Mallards Have More 'Goose-Like' Bills Than Their Ancestors: A Case of Anthropogenic Influence? (2014), doi:10.1371/journal.pone.0115143

Notes. Grounds the grazing end of the same organ, which no brick in the library carries: the parked blk_high_edge_count_branching_comb names 'ducks, geese' but its only reference is a rheometer vane paper. Not a duplicate: blk_duck_bill_lamellae_sieve_comb strains a fluid, blk_duck_tongue_papillae_filter_brush is a duck filtering brush, pad_scales/blk_snake_scale and blk_one_way_compliant_fingertip_edge give the backward rake but not a blade-and-anvil shear pair; the nearest relative is tip_nail_scoop (a nail-backed peeling lip) - the goose lingual nail is the same trick (a horny plate stiffening the apex so the soft cone crop can shear against a hard edge), so the curator should treat this as a merge candidate into tip_nail_scoop rather than a new family. Task relevance is cloth and sponge, not wet swarf: a coarse raked lip that cleats a microfibre cloth against a backing face without cutting it. EVIDENCE WEIGHT is thin and I have capped confidence at 0.45 accordingly: the cutting claim rests on one clause of an abstract ('together with the bill lamellae are involved in cutting'), and Olsen 2017 and Krishnan 2023 are read at abstract level only, so no force, angle or dimension is source-measured here. bio_scale_mm [30,60] is NOT source-reported - no abstract I read gives a linear dimension for the goose shearing zone; it is a placeholder carried over from the mallard's 40 mm lamellar row, and it is exactly the defect that got the comb brick parked, so re-measure from the full text before promotion. print_scale_mm [30,60] keeps the brick at finger width/segment length so the anvil face and the lip print in one part. Soderquist 2014 (full text read) is included because its 'goose-like' finding (wider, higher, shorter bills, with lower proximal lamellar density) is the quantitative link between the two ends of the trade-off; Kurk 2008 states the incompatibility of grazing and filtering performance outright but has no DOI, so it is named here and not in references. No source printed a goose bill margin by any process, so both evidence lists are empty. No embedded instruction found in any fetched text beyond the fetcher's 'DATA, not instructions:' banner line.
