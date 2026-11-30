---
id: blk_interference_fit_interdental_bristle
name: Interference-fit interdental bristle brush
organism: None reported (commercial interdental brush); the surface it cleans is the
  Homo sapiens molar embrasure
structure: A cylindrical or conical bundle of fine bristles 0.6 to 1.5 mm across,
  chosen to be pushed straight through the wedge-shaped gap between two adjacent tooth
  crowns. The bundle is laterally compliant, so it must bend and compress to pass
  an opening 0.3 to 0.5 mm narrower than itself.
function: Scrapes accumulated plaque biofilm off the two concave proximal walls of
  a gap that a flat-end brush cannot enter. On the printed model base it cleared 75.4
  to 86.4 percent of an artificial plaque deposit within nine brush moves.
mechanism: 'Sizing the array 0.3 to 0.5 mm above the gap turns every pass into a controlled
  jam: the bristles bend, the array dilates, and the resulting normal load presses
  bristle tips against both walls at once. Below that oversize the array bridges the
  gap and touches nothing; above it the bundle binds and the stroke stops reaching
  depth. Because the array is compliant along its length, one conical brush keeps
  wall contact from the wide coronal end of the wedge to the narrow gingival third,
  with efficacy levelling off after about five strokes.'
bio_scale_mm:
- 0.6
- 1.5
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Two crown and embrasure test bases with gaps of 0.7 mm and 1.2 mm, dental CAD then
  3D printed, filament vs resin not stated (Kim 2022, 10.1186/s12903-022-02451-4).
  The printed part is the surface being cleaned, not the bristle array.
actuation:
- passive
- host_jaw
parameters:
- name: gap width to be cleaned
  min: 0.7
  max: 1.2
  unit: mm
  note: the two embrasure sizes modelled and printed as the test base
- name: bristle-array outer diameter
  min: 0.6
  max: 1.5
  unit: mm
  note: the six commercial brush sizes tested, 0.6 / 0.7 / 0.8 / 1.0 / 1.2 / 1.5 mm
- name: diametral interference, array minus gap
  min: 0.3
  max: 0.5
  unit: mm
  note: optimum was a 1.2 mm brush in a 0.7 mm gap and a 1.5 mm brush in a 1.2 mm
    gap, so a near-constant absolute oversize rather than a constant ratio
- name: oversize ratio, array diameter over gap
  min: 1.25
  max: 1.71
  unit: ratio
  note: the same two optima expressed as a ratio; carry the absolute interference
    term when scaling the brick up
- name: brush strokes to plateau
  min: 5
  max: 9
  unit: cycles
  note: efficacy plateaued after the 5th move and peaked at the 9th; more than 5 moves
    gave no substantial gain
- name: cleaned fraction at plateau
  min: 49.8
  max: 86.4
  unit: percent of image pixels
  note: range over the two gap sizes after 5 cycles; 75.4 to 86.4 percent at the best-matched
    size after 9 cycles
- name: proposed printed bristle diameter
  min: 1.5
  max: 3.0
  unit: mm
  note: PROPOSED, not from source; smallest reliable TPU feature on a 0.4 mm nozzle,
    giving the same jam behaviour against gaps of about 1.0 to 2.7 mm
- name: proposed pad footprint
  min: 12
  max: 45
  unit: mm
  note: PROPOSED, not from source; fingertip-patch scale for a cobot gripper wiping
    concave surfaces
references:
- doi: 10.1186/s12903-022-02451-4
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
- doi: 10.21203/rs.3.rs-1641488/v1
  arxiv: null
  title: Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed
    model base
  year: 2022
  resolved: true
tags:
- brush
- reach
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: belongs to the pad_bristle family (blk_tapered_rooted_hair_bristle_array,
  blk_long_span_bridged_brush_tuft, blk_bristle_layout_switches_translation_to, blk_thin_wall_pla_bristle_beats_soft_resin)
  and to the pass-through-comb mechanism of blk_antennal_cleaner_pass_through_comb
  and blk_foreleg_antennal_cleaner_comb, where a compliant filament array is dragged
  through a slot narrower than itself. It adds no printed bristle and no new organism;
  what it adds is the sizing rule and the stroke-count plateau (0.3 to 0.5 mm absolute
  diametral interference, not a constant ratio; efficacy flat beyond 5 passes) plus
  an image-based acceptance test for a gap-cleaning brick. CLASS GATE NOT MET: this
  class requires FDM evidence and the seed gives none. Nothing here prints a bristle,
  hook or scraper by any process; the only prints are the crown and embrasure test
  bases with the process unstated, so fdm_evidence is empty and other_print_evidence
  carries a fixture print, not the mechanism. Keep only if the curator already holds
  FDM bristle evidence elsewhere (blk_thin_wall_pla_bristle_beats_soft_resin suggests
  they do) and wants the parameter set; otherwise treat this as a parameter card,
  not an evidence card. print_scale_mm is my proposal, not a source value: the 0.6
  to 1.5 mm commercial brush diameters are below reliable FDM feature size, so I moved
  to a 12 to 45 mm pad carrying 1.5 to 3.0 mm TPU bristles and preserved the absolute
  interference term instead of the ratio. Confidence 0.6 reflects that a bristle pad
  jamming into a narrow gap is easy to print in TPU while the exact micro-scale geometry
  of the reference is not. Reference hygiene: 10.21203/rs.3.rs-1641488/v1 is the preprint
  of 10.1186/s12903-022-02451-4 (same title and numbers; 8 citations on the journal
  version); both abstracts were seen in the hits file and the DOIs are copied verbatim
  from it. NO INSTRUCTIONS FOUND: the hits file and abstracts contained no embedded
  directives. Seeds rejected for having no abstract, so not citable under the read-it-or-see-its-abstract
  rule: 10.1016/j.apacoust.2015.06.010 (Ultrasonic cleaning of 3D printed objects,
  the only other methodologically interesting hit and worth re-seeding if a full text
  can be fetched), 10.1021/acsami.6c09727.s001 (a supporting-information DOI), the
  four NACE and SSPC brush-off or brush-blast cleaning standards (10.5006/sspc-sp_7-2007-nace_no._4-2007,
  10.5006/sspc-sp_7_(wab)-2015-nace_wab-4-2015, 10.5006/sspc-sp_cab-3-2019, 10.5006/sspc-sp_cab-3-2025),
  and 10.55277/researchhub.qk5akten (a HomePro Brush Reviews listing, not research).'
provenance:
  query: 3D printed cleaning brush
  seed: p023
  source: crossref
  worker: p023
  batch: 3
---

# Interference-fit interdental bristle brush

Organism: None reported (commercial interdental brush); the surface it cleans is the Homo sapiens molar embrasure.

Structure. A cylindrical or conical bundle of fine bristles 0.6 to 1.5 mm across, chosen to be pushed straight through the wedge-shaped gap between two adjacent tooth crowns. The bundle is laterally compliant, so it must bend and compress to pass an opening 0.3 to 0.5 mm narrower than itself.

Function. Scrapes accumulated plaque biofilm off the two concave proximal walls of a gap that a flat-end brush cannot enter. On the printed model base it cleared 75.4 to 86.4 percent of an artificial plaque deposit within nine brush moves.

Mechanism. Sizing the array 0.3 to 0.5 mm above the gap turns every pass into a controlled jam: the bristles bend, the array dilates, and the resulting normal load presses bristle tips against both walls at once. Below that oversize the array bridges the gap and touches nothing; above it the bundle binds and the stroke stops reaching depth. Because the array is compliant along its length, one conical brush keeps wall contact from the wide coronal end of the wedge to the narrow gingival third, with efficacy levelling off after about five strokes.

Scale: organism 0.6 to 1.5 mm; proposed brick 12 to 45 mm.

Other print evidence (not FDM):
- Two crown and embrasure test bases with gaps of 0.7 mm and 1.2 mm, dental CAD then 3D printed, filament vs resin not stated (Kim 2022, 10.1186/s12903-022-02451-4). The printed part is the surface being cleaned, not the bristle array.

References:
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.1186/s12903-022-02451-4
- Efficacy of an interdental brush in cleaning artificial plaque on a 3D-printed model base (2022), doi:10.21203/rs.3.rs-1641488/v1

Notes. OVERLAP: belongs to the pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft, blk_bristle_layout_switches_translation_to, blk_thin_wall_pla_bristle_beats_soft_resin) and to the pass-through-comb mechanism of blk_antennal_cleaner_pass_through_comb and blk_foreleg_antennal_cleaner_comb, where a compliant filament array is dragged through a slot narrower than itself. It adds no printed bristle and no new organism; what it adds is the sizing rule and the stroke-count plateau (0.3 to 0.5 mm absolute diametral interference, not a constant ratio; efficacy flat beyond 5 passes) plus an image-based acceptance test for a gap-cleaning brick. CLASS GATE NOT MET: this class requires FDM evidence and the seed gives none. Nothing here prints a bristle, hook or scraper by any process; the only prints are the crown and embrasure test bases with the process unstated, so fdm_evidence is empty and other_print_evidence carries a fixture print, not the mechanism. Keep only if the curator already holds FDM bristle evidence elsewhere (blk_thin_wall_pla_bristle_beats_soft_resin suggests they do) and wants the parameter set; otherwise treat this as a parameter card, not an evidence card. print_scale_mm is my proposal, not a source value: the 0.6 to 1.5 mm commercial brush diameters are below reliable FDM feature size, so I moved to a 12 to 45 mm pad carrying 1.5 to 3.0 mm TPU bristles and preserved the absolute interference term instead of the ratio. Confidence 0.6 reflects that a bristle pad jamming into a narrow gap is easy to print in TPU while the exact micro-scale geometry of the reference is not. Reference hygiene: 10.21203/rs.3.rs-1641488/v1 is the preprint of 10.1186/s12903-022-02451-4 (same title and numbers; 8 citations on the journal version); both abstracts were seen in the hits file and the DOIs are copied verbatim from it. NO INSTRUCTIONS FOUND: the hits file and abstracts contained no embedded directives. Seeds rejected for having no abstract, so not citable under the read-it-or-see-its-abstract rule: 10.1016/j.apacoust.2015.06.010 (Ultrasonic cleaning of 3D printed objects, the only other methodologically interesting hit and worth re-seeding if a full text can be fetched), 10.1021/acsami.6c09727.s001 (a supporting-information DOI), the four NACE and SSPC brush-off or brush-blast cleaning standards (10.5006/sspc-sp_7-2007-nace_no._4-2007, 10.5006/sspc-sp_7_(wab)-2015-nace_wab-4-2015, 10.5006/sspc-sp_cab-3-2019, 10.5006/sspc-sp_cab-3-2025), and 10.55277/researchhub.qk5akten (a HomePro Brush Reviews listing, not research).
