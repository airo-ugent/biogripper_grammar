---
id: blk_basally_anchored_multicuspid_scraping
name: Basally anchored multicuspid scraping row
organism: Eurynotoidiidae (Lapkosubia and Isadia species, middle to late Permian ray-finned
  fishes), compared with extant grazing Cichlidae, Acanthuridae, Siganidae and Serrasalmidae
structure: Multicuspid crowns set as marginal teeth in a single row along an elongate
  jaw, with functional teeth separated from each other. Each tooth is ankylosed in
  its attachment and implanted labially (pleurodont), so jaw tissue overgrows the
  flank of the crown instead of gripping it only at the base.
function: Grazed and cut filamentous algae and scraped periphyton off hard substrates,
  on the authors' wear-pattern reading. The strengthened attachment lets a slender
  crown take repeated sideways drag, and replacement teeth formed outside the bone
  keep the row working as crowns wear out.
mechanism: 'Ankylosis plus the labial overgrowth enlarges the bonded area and moves
  failure away from the thin neck of the crown, which is where a base-anchored tooth
  snaps under a lateral load. Widely spaced homodont crowns in one row keep each tooth
  clear of debris between passes. Printed analogue: a toothed lip where each tooth
  is bonded along a flank, a printed dovetail or a tooth root laid sideways into the
  pad body with bonded length several times the tooth width, instead of a plug in
  a round socket; this is the retention rule for a replaceable scraper or rake insert.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bonded_flank_length_to_width_ratio
  min: 2
  max: 6
  unit: ratio
  note: proposed; the analogue of pleurodont overgrowth running up the crown flank
- name: tooth_spacing_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; the source notes functional teeth separated along the jaw, without
    measurement
- name: cusps_per_crown
  min: 2
  max: 7
  unit: count
  note: proposed multicuspid crown; the source reports multicuspid teeth without counting
    cusps
- name: root_embedment_depth_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; sideways embedment into the pad body
- name: dovetail_draft_angle_deg
  min: 0
  max: 30
  unit: deg
  note: proposed; 0 degrees locks the insert and needs a flexible filament, above
    15 it pulls out under drag
- name: insert_crown_height_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed; crown standing proud of the flank bond
references:
- doi: 10.1111/pala.12700
  arxiv: null
  title: 'Early ray‐finned herbivores: the dental system of Eurynotoidiidae (Actinopterygii;
    middle–late Permian, European Russia) and implications for palaeobiology and palaeoecology'
  year: 2024
  resolved: true
tags:
- scrape
- clean
- lock
confidence: 0.45
status: parked
restricted: false
notes: 'WEAKEST CARD OF THE SEED: a fossil taxon, used for one design principle (tooth
  retention along a flank) rather than as an extant mechanism, and the herbivory reading
  is the authors'' hypothesis from wear patterns and comparison with living grazers.
  Nothing about the attachment was mechanically tested, so confidence is capped at
  0.45 and the printed claim is only the geometry. OVERLAP: blk_advancing_radular_tooth_row_ribbon
  and blk_chiton_radula_conveyor_belt_tooth_rows cover replacement of worn rows, and
  blk_mineralized_radular_tooth_working_tips covers the wear face, but no existing
  brick covers how a printed tooth is held in its socket, which is the actual failure
  mode of the pad_bristle and tooth-insert templates. The alternating plus possible
  unilateral whole-jaw replacement is an extra argument for the replaceable-insert
  family in card 1. SCALES: bio_scale_mm is my estimate for a jaw tooth-row segment
  in a Permian fish and is not source-reported; the abstract gives no dimensions at
  all. print_scale_mm 20-45 mm is the toothed lip blank. NO PRINT EVIDENCE: nothing
  printed; the coupon argument is a 25 x 10 mm lip with three teeth embedded sideways
  on 6 mm pitch, which prints without supports if the draft angle stays above about
  15 degrees. TITLE NOTE: the ray-finned hyphen in the copied title is a U+2010 as
  it came from the search result.'
provenance:
  query: radula tooth wear substrate scraping
  seed: z011
  source: s2
  worker: z011
  batch: 2
---

# Basally anchored multicuspid scraping row

Organism: Eurynotoidiidae (Lapkosubia and Isadia species, middle to late Permian ray-finned fishes), compared with extant grazing Cichlidae, Acanthuridae, Siganidae and Serrasalmidae.

Structure. Multicuspid crowns set as marginal teeth in a single row along an elongate jaw, with functional teeth separated from each other. Each tooth is ankylosed in its attachment and implanted labially (pleurodont), so jaw tissue overgrows the flank of the crown instead of gripping it only at the base.

Function. Grazed and cut filamentous algae and scraped periphyton off hard substrates, on the authors' wear-pattern reading. The strengthened attachment lets a slender crown take repeated sideways drag, and replacement teeth formed outside the bone keep the row working as crowns wear out.

Mechanism. Ankylosis plus the labial overgrowth enlarges the bonded area and moves failure away from the thin neck of the crown, which is where a base-anchored tooth snaps under a lateral load. Widely spaced homodont crowns in one row keep each tooth clear of debris between passes. Printed analogue: a toothed lip where each tooth is bonded along a flank, a printed dovetail or a tooth root laid sideways into the pad body with bonded length several times the tooth width, instead of a plug in a round socket; this is the retention rule for a replaceable scraper or rake insert.

Scale: organism 2 to 20 mm; proposed brick 20 to 45 mm.

References:
- Early ray‐finned herbivores: the dental system of Eurynotoidiidae (Actinopterygii; middle–late Permian, European Russia) and implications for palaeobiology and palaeoecology (2024), doi:10.1111/pala.12700

Notes. WEAKEST CARD OF THE SEED: a fossil taxon, used for one design principle (tooth retention along a flank) rather than as an extant mechanism, and the herbivory reading is the authors' hypothesis from wear patterns and comparison with living grazers. Nothing about the attachment was mechanically tested, so confidence is capped at 0.45 and the printed claim is only the geometry. OVERLAP: blk_advancing_radular_tooth_row_ribbon and blk_chiton_radula_conveyor_belt_tooth_rows cover replacement of worn rows, and blk_mineralized_radular_tooth_working_tips covers the wear face, but no existing brick covers how a printed tooth is held in its socket, which is the actual failure mode of the pad_bristle and tooth-insert templates. The alternating plus possible unilateral whole-jaw replacement is an extra argument for the replaceable-insert family in card 1. SCALES: bio_scale_mm is my estimate for a jaw tooth-row segment in a Permian fish and is not source-reported; the abstract gives no dimensions at all. print_scale_mm 20-45 mm is the toothed lip blank. NO PRINT EVIDENCE: nothing printed; the coupon argument is a 25 x 10 mm lip with three teeth embedded sideways on 6 mm pitch, which prints without supports if the draft angle stays above about 15 degrees. TITLE NOTE: the ray-finned hyphen in the copied title is a U+2010 as it came from the search result.
