---
id: blk_sandfish_scale_glycan_grit_shedding
name: Sandfish scale glycan grit-shedding brush
organism: Scincus scincus (sandfish skink, Scincidae), body integumentary scales;
  the same glycans were isolated from plants (almond, mistletoe)
structure: The skink's sand-swimming body is covered by a dense integument of small
  keratinised scales that the source describes as combining very low friction for
  aeolian desert sand with high abrasion resistance. Carried in that scale surface
  are neutral glycans ending in five to nine mannose residues.
function: 'The integument lets the animal swim through loose sand by body undulation:
  grains slide over the skin instead of catching, packing and abrading it, so the
  lizard can move through and dive into an aeolian bed without wearing its own covering.'
mechanism: The authors find the scale glycans causally responsible for the low friction
  and speculate that they act as a low-density spacer brush, holding sand particles
  away from the densely packed scale surface and thereby cutting the van der Waals
  contact between grain and skin. Covalently binding the same neutral glycans to an
  acrylic polymer (poly(methyl methacrylate), acrylic car coatings) at roughly one
  molecule per 4 nm2 brought both the friction for and the adhesion of sand close
  to sandfish-scale levels. So the effect is a nanometre-thick grafted brush on a
  hard, wear-resistant substrate, not a macroscopic texture; the plant glycans worked
  as well as the lizard's.
bio_scale_mm:
- 5.0
- 200.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: glycan grafting density
  min: 0.25
  max: 0.25
  unit: molecules/nm^2
  note: 'source: approximately one molecule per 4 nm2; the only quantitative surface
    parameter the abstract gives'
- name: mannose residues per glycan
  min: 5
  max: 9
  unit: count
  note: neutral glycans the authors identify as the friction-reducing fraction
- name: spacer brush height
  min: 1
  max: 3
  unit: nm
  note: not reported by the source; my order of magnitude for a 5-9 mannose chain
    at 0.25 molecules/nm^2. This is the scale that FDM cannot reach
- name: substrate
  min: null
  max: null
  unit: null
  note: source tested poly(methyl methacrylate) and commercial acrylic car coatings
    with the glycans covalently bound; a printed PETG/PLA face is chemically different
    and would need its own coupling route
- name: coated patch size on a brick
  min: 20
  max: 120
  unit: mm
  note: 'brick-level: the fingertip-skin area that must carry the coating during a
    wipe or scrape stroke'
- name: FDM face feature floor
  min: 0.2
  max: 0.5
  unit: mm
  note: my engineering estimate of the smallest reliable printed relief on a TPU/PETG
    face; 5 orders of magnitude above the biological spacer, which is why a printed
    micro-relief is only a crude fallback for this mechanism
references:
- doi: 10.1098/rsif.2016.0103
  arxiv: null
  title: Neutral glycans from sandfish skin can reduce friction of polymers
  year: 2016
  resolved: true
tags:
- adhere
- scrape
- wipe
- clean
confidence: 0.08
status: verified
restricted: false
notes: 'New reference for the library - no existing card cites this paper or any glycan/chemistry
  route (grep for glycan|mannose|abrasion|van der Waals over batch-03/bricks.json
  returns only a cockroach microspine comment and blk_bristle_tuft_abrasion_of_a_petg_skin).
  Mechanism-level overlap with the low-friction-face family: pad_scales and blk_snake_overlapping_flake_low_friction
  (both reptile skin textures), blk_low_friction_shearing_mushroom_array (Chrysomelidae
  tarsal setae), blk_infill_graded_tpu_friction_face and blk_spinule_friction_on_shark_skin
  - all of these get low granular/particle friction from GEOMETRY, none from surface
  chemistry, and that difference is the whole content of this card. The useful brick
  translation is a post-process: a dip- or graft-coated acrylic face on a printed
  pad that sheds grit and dragged cleaning media, so the pad keeps its friction against
  the surface instead of against trapped particles. Confidence is deliberately low:
  an FDM print cannot place a 2 nm grafted brush, the source printed nothing at all
  (both evidence lists empty; the PMMA coupons and car coatings are moulded/commercial,
  not prints), and the abstract gives no geometry, no friction coefficient and no
  animal dimensions. bio_scale_mm [5, 200] is NOT from the source (the abstract reports
  no sizes): 5 mm = a multi-scale skin patch and 200 mm = an adult skink''s scale-covered
  body, both my order-of-magnitude estimates - correct them at verification if the
  full text gives scale dimensions. print_scale_mm [20, 120] is chosen from the brick
  interface, not the biology: a wipe-pad skin segment that mounts over a fingertip
  in the pad family, since the mechanism itself is size-independent. Suggest routing
  this to the curator as a coating/chemistry lead rather than a printable geometry
  card; class (c) does not demand FDM evidence but the six promotion criteria probably
  will not like an empty evidence list. The plant half of the result (almond and mistletoe
  glycans, named only by common name in the abstract - the binomials would be my own
  identification, so I have not written them) is the same mechanism and is deliberately
  NOT split into a second plant card; if batch (c) needs a plant-counted card, split
  it at verification with the reference restated, not invented. No full text was fetched
  for this seed and no embedded instructions were seen in any tool output.'
provenance:
  query: sandfish skin friction
  seed: b030
  source: crossref
  worker: b030
  batch: 3
---

# Sandfish scale glycan grit-shedding brush

Organism: Scincus scincus (sandfish skink, Scincidae), body integumentary scales; the same glycans were isolated from plants (almond, mistletoe).

Structure. The skink's sand-swimming body is covered by a dense integument of small keratinised scales that the source describes as combining very low friction for aeolian desert sand with high abrasion resistance. Carried in that scale surface are neutral glycans ending in five to nine mannose residues.

Function. The integument lets the animal swim through loose sand by body undulation: grains slide over the skin instead of catching, packing and abrading it, so the lizard can move through and dive into an aeolian bed without wearing its own covering.

Mechanism. The authors find the scale glycans causally responsible for the low friction and speculate that they act as a low-density spacer brush, holding sand particles away from the densely packed scale surface and thereby cutting the van der Waals contact between grain and skin. Covalently binding the same neutral glycans to an acrylic polymer (poly(methyl methacrylate), acrylic car coatings) at roughly one molecule per 4 nm2 brought both the friction for and the adhesion of sand close to sandfish-scale levels. So the effect is a nanometre-thick grafted brush on a hard, wear-resistant substrate, not a macroscopic texture; the plant glycans worked as well as the lizard's.

Scale: organism 5 to 200 mm; proposed brick 20 to 120 mm.

References:
- Neutral glycans from sandfish skin can reduce friction of polymers (2016), doi:10.1098/rsif.2016.0103

Notes. New reference for the library - no existing card cites this paper or any glycan/chemistry route (grep for glycan|mannose|abrasion|van der Waals over batch-03/bricks.json returns only a cockroach microspine comment and blk_bristle_tuft_abrasion_of_a_petg_skin). Mechanism-level overlap with the low-friction-face family: pad_scales and blk_snake_overlapping_flake_low_friction (both reptile skin textures), blk_low_friction_shearing_mushroom_array (Chrysomelidae tarsal setae), blk_infill_graded_tpu_friction_face and blk_spinule_friction_on_shark_skin - all of these get low granular/particle friction from GEOMETRY, none from surface chemistry, and that difference is the whole content of this card. The useful brick translation is a post-process: a dip- or graft-coated acrylic face on a printed pad that sheds grit and dragged cleaning media, so the pad keeps its friction against the surface instead of against trapped particles. Confidence is deliberately low: an FDM print cannot place a 2 nm grafted brush, the source printed nothing at all (both evidence lists empty; the PMMA coupons and car coatings are moulded/commercial, not prints), and the abstract gives no geometry, no friction coefficient and no animal dimensions. bio_scale_mm [5, 200] is NOT from the source (the abstract reports no sizes): 5 mm = a multi-scale skin patch and 200 mm = an adult skink's scale-covered body, both my order-of-magnitude estimates - correct them at verification if the full text gives scale dimensions. print_scale_mm [20, 120] is chosen from the brick interface, not the biology: a wipe-pad skin segment that mounts over a fingertip in the pad family, since the mechanism itself is size-independent. Suggest routing this to the curator as a coating/chemistry lead rather than a printable geometry card; class (c) does not demand FDM evidence but the six promotion criteria probably will not like an empty evidence list. The plant half of the result (almond and mistletoe glycans, named only by common name in the abstract - the binomials would be my own identification, so I have not written them) is the same mechanism and is deliberately NOT split into a second plant card; if batch (c) needs a plant-counted card, split it at verification with the reference restated, not invented. No full text was fetched for this seed and no embedded instructions were seen in any tool output.
