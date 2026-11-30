---
id: blk_surgeonfish_broom_like_tooth_fringe
name: Surgeonfish broom-like tooth fringe
organism: Ctenochaetus striatus (striped surgeonfish, Acanthuridae), the flexible
  tooth fringe at the mouth edge and the palate behind it
structure: The mouth edge carries a fringe of slender, visibly flexible teeth that
  the animal sweeps like a broom over rock, and a specially shaped palate sits behind
  it for gripping and removing hard encrusted material. Krone et al. describe sweeping
  and scraping as two separate feeding actions done by these two parts of one mouth.
function: It harvests film, detritus and loose sediment off reef rock, sweeping it
  into the mouth and breaking off pieces of hardened substrate; the fish then exports
  the mineral load outside the rocky zone in its faeces. The sweeping (broom) role
  dominates, the scraping (eroding) role is the smaller share.
mechanism: The compliant teeth bend on contact so the fringe keeps touching an uneven
  surface instead of bridging its hollows, and in the sweep direction they load as
  cantilevers that push loose particles inward. The rigid palate behind acts as a
  backing so the teeth can lever and peel crust off rather than slide over it. Compliance
  in the drag direction plus a hard backing is what lets one edge follow a concave
  rock face while still carrying normal load.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 30.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fringe_length_mm
  min: 6
  max: 15
  unit: mm
  note: proposed; source gives no tooth length
- name: fringe_pitch_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; source gives no tooth count or spacing
- name: rake_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed backward lean so the sweep direction loads the teeth in bending
- name: backing_web_thickness_mm
  min: 2
  max: 5
  unit: mm
  note: proposed stand-in for the rigid palate behind the flexible fringe
- name: lip_arc_width_mm
  min: 25
  max: 50
  unit: mm
  note: proposed width of the sweeping edge of one fingertip brick
- name: followed_concave_radius_mm
  min: 15
  max: 80
  unit: mm
  note: proposed; smallest inside corner the fringe should stay in contact with
- name: sweep_stroke_ratio
  min: 0.5
  max: 1.0
  unit: '-'
  note: proposed stroke length / fringe length; source reports no kinematics
references:
- doi: 10.1007/s10347-010-0239-8
  arxiv: null
  title: Effect of the surgeonfish Ctenochaetus striatus (Acanthuridae) on the processes
    of sediment transport and deposition on a coral reef in the Red Sea
  year: 2011
  resolved: true
tags:
- brush
- wipe
- clean
- conform
- reach
confidence: 0.55
status: parked
restricted: false
notes: 'Measured values the source reports: 150 faeces samples from six individuals
  analysed; C. striatus removes at least 18% of the inorganic sediment sinking onto
  the reef crest; the eroded (scraped) share of exported matter is about 13%, with
  sweeping clearly dominating scraping. It reports no organism size, tooth length,
  tooth count, angle, stiffness or contact force, so bio_scale_mm [10, 25] mm is my
  estimate for the fringe across the mouth of a reef forage fish of this genus and
  every parameter is a proposed template range, not a source value. Mechanically the
  structure does: keep a fringe of slender cantilevers in contact with an uneven surface
  while dragging material inward, with a hard surface behind for peeling; it does
  not: grip, adhere, or set a controlled normal force, and no force data exist, so
  the analogy to a loaded wiping lip is weak on mechanics and only the sweeping/cleaning
  function is documented. Overlap: closest library bricks are pad_bristle (bristle
  fields, TPU) and tip_corner_scraper (corner-following lip); the new content here
  is the paired soft-fringe-plus-rigid-backing (palate) layout and the fact that sweeping,
  not point scraping, is the dominant action; nothing here duplicates tip_nail_scoop,
  wrist_waterbomb, wrist_cross_flexure, pad_miura or pad_scales. print_scale_mm [30,
  55] mm chosen larger than tip_corner_scraper (length 12-30 mm) and pad_bristle (length
  8-30 mm) because the broom must span an arc across a corner rather than reach into
  one point. Full text (text_file 07.txt) contains only the abstract and keywords,
  so this card rests on that abstract.'
provenance:
  query: flexible teeth scraping uneven substrate fish
  seed: a03
  source: s2
  worker: a03
  batch: 5
---

# Surgeonfish broom-like tooth fringe

Organism: Ctenochaetus striatus (striped surgeonfish, Acanthuridae), the flexible tooth fringe at the mouth edge and the palate behind it.

Structure. The mouth edge carries a fringe of slender, visibly flexible teeth that the animal sweeps like a broom over rock, and a specially shaped palate sits behind it for gripping and removing hard encrusted material. Krone et al. describe sweeping and scraping as two separate feeding actions done by these two parts of one mouth.

Function. It harvests film, detritus and loose sediment off reef rock, sweeping it into the mouth and breaking off pieces of hardened substrate; the fish then exports the mineral load outside the rocky zone in its faeces. The sweeping (broom) role dominates, the scraping (eroding) role is the smaller share.

Mechanism. The compliant teeth bend on contact so the fringe keeps touching an uneven surface instead of bridging its hollows, and in the sweep direction they load as cantilevers that push loose particles inward. The rigid palate behind acts as a backing so the teeth can lever and peel crust off rather than slide over it. Compliance in the drag direction plus a hard backing is what lets one edge follow a concave rock face while still carrying normal load.

Scale: organism 10 to 25 mm; proposed brick 30 to 55 mm.

References:
- Effect of the surgeonfish Ctenochaetus striatus (Acanthuridae) on the processes of sediment transport and deposition on a coral reef in the Red Sea (2011), doi:10.1007/s10347-010-0239-8

Notes. Measured values the source reports: 150 faeces samples from six individuals analysed; C. striatus removes at least 18% of the inorganic sediment sinking onto the reef crest; the eroded (scraped) share of exported matter is about 13%, with sweeping clearly dominating scraping. It reports no organism size, tooth length, tooth count, angle, stiffness or contact force, so bio_scale_mm [10, 25] mm is my estimate for the fringe across the mouth of a reef forage fish of this genus and every parameter is a proposed template range, not a source value. Mechanically the structure does: keep a fringe of slender cantilevers in contact with an uneven surface while dragging material inward, with a hard surface behind for peeling; it does not: grip, adhere, or set a controlled normal force, and no force data exist, so the analogy to a loaded wiping lip is weak on mechanics and only the sweeping/cleaning function is documented. Overlap: closest library bricks are pad_bristle (bristle fields, TPU) and tip_corner_scraper (corner-following lip); the new content here is the paired soft-fringe-plus-rigid-backing (palate) layout and the fact that sweeping, not point scraping, is the dominant action; nothing here duplicates tip_nail_scoop, wrist_waterbomb, wrist_cross_flexure, pad_miura or pad_scales. print_scale_mm [30, 55] mm chosen larger than tip_corner_scraper (length 12-30 mm) and pad_bristle (length 8-30 mm) because the broom must span an arc across a corner rather than reach into one point. Full text (text_file 07.txt) contains only the abstract and keywords, so this card rests on that abstract.
