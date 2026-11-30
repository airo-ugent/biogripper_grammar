---
id: blk_differential_wear_self_sharpening
name: Differential-wear self-sharpening mandible tip
organism: Glossosoma boltoni (case-making caddisfly, Trichoptera), larval mandible
  tip
structure: 'A small grazing mandible whose tip carries two cuticle grades side by
  side: the medial (inner) flank of the keel is significantly softer and more flexible,
  the lateral flank harder and stiffer. Documented wear concentrates on the medial
  surface of the sharp tip.'
function: The larva grazes algae off rock that carries abrasive sediment, a duty that
  otherwise ends in a blunted or failed mouthpart. Because the medial face abrades
  faster than the lateral one, the tip keeps a sharp keel through the instar instead
  of blunting symmetrically.
mechanism: 'Self-sharpening by differential abrasion: two flanks with different wear
  rates erode unequally, so the keel''s included angle is preserved or tightens as
  material is removed. The gradient is produced by tanning/sclerotisation - confocal
  autofluorescence co-varied with the modulus and hardness maps - and not by metals:
  Ca, Cl, Cu, Fe, K, Mg, Mn, P, S, Si and Zn were detected but at contents too low
  to correlate with the mechanical properties.'
bio_scale_mm:
- 0.1
- 0.5
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flank_included_angle_deg
  min: 20
  max: 45
  unit: deg
  note: PROPOSED. Choose so the hard flank still reads as a keel after the soft flank
    has lost its designed allowance.
- name: soft_flank_share
  min: 0.3
  max: 0.7
  unit: fraction
  note: 'PROPOSED: share of the keel given to the faster-wearing (softer) face. Source
    reports which flank is softer, not an area fraction.'
- name: wear_rate_ratio
  min: null
  max: null
  unit: '-'
  note: 'NOT REPORTED: the source says only that the medial cuticle was significantly
    softer and more flexible than the lateral one; no hardness ratio or wear depth
    is given in the abstract.'
- name: hard_skin_perimeters
  min: 2
  max: 6
  unit: perimeters
  note: 'PROPOSED FDM route to the lateral hard flank: dense/solid outer perimeters
    in PETG or PLA against a sparser or TPU opposite flank.'
- name: edge_radius_mm
  min: 0.2
  max: 0.5
  unit: mm
  note: PROPOSED, FDM-limited starting sharpness; the brick's point is that this radius
    is maintained by wear rather than by the slicer.
- name: tip_cross_section_width_mm
  min: 0.1
  max: 0.15
  unit: mm
  note: 'Biological sense of scale only: in the companion nanowear study the distal
    tooth cross-section was polished to about 100 um long-axis width for testing (Deegala
    2026), which no FDM brick reaches.'
references:
- doi: 10.1038/s41598-024-55211-5
  arxiv: null
  title: Mandible mechanical properties and composition of the larval Glossosoma boltoni
    (Trichoptera, Insecta)
  year: 2024
  resolved: true
tags:
- scrape
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the mechanism is the scraper-edge twin of pad_bristle''s existing
  source blk_softer_bristles_clean_better_while (softer bristles clean better while
  wearing) - same trade, moved from a bristle array to a wedge flank, and it also
  echoes tip_nail_scoop''s blk_duck_lingual_nail_hard_backed_soft_tip. Adds a reference
  the library does not have: a self-sharpening edge achieved without any transition
  metal, purely by tanning gradient. Printed brick idea: a wedge tip whose two flanks
  are different filaments (or different infill/skin), so a worn-out scraper re-trims
  itself during use and its life ends at a predictable, inspectable geometry. ABSTRACT
  ONLY - I did not read this paper''s full text (no text_file in the hits), so no
  nanoindentation values, wear depths or mandible lengths are available; bio_scale_mm
  0.1-0.5 mm is my inference for a larval trichopteran mandible and is NOT reported
  by the source. FDM EVIDENCE: none in this source. Doubt: differential wear in polymers
  is slow and substrate-dependent, so the self-sharpening may only show after many
  scraping cycles; a bench abrasion test (fixed cycles on sandpaper or grit film,
  measure keel angle) is the cheap way to falsify the brick.'
provenance:
  query: insect mandible cutting edge wear
  seed: k020
  source: openalex
  worker: k020
  batch: 4
---

# Differential-wear self-sharpening mandible tip

Organism: Glossosoma boltoni (case-making caddisfly, Trichoptera), larval mandible tip.

Structure. A small grazing mandible whose tip carries two cuticle grades side by side: the medial (inner) flank of the keel is significantly softer and more flexible, the lateral flank harder and stiffer. Documented wear concentrates on the medial surface of the sharp tip.

Function. The larva grazes algae off rock that carries abrasive sediment, a duty that otherwise ends in a blunted or failed mouthpart. Because the medial face abrades faster than the lateral one, the tip keeps a sharp keel through the instar instead of blunting symmetrically.

Mechanism. Self-sharpening by differential abrasion: two flanks with different wear rates erode unequally, so the keel's included angle is preserved or tightens as material is removed. The gradient is produced by tanning/sclerotisation - confocal autofluorescence co-varied with the modulus and hardness maps - and not by metals: Ca, Cl, Cu, Fe, K, Mg, Mn, P, S, Si and Zn were detected but at contents too low to correlate with the mechanical properties.

Scale: organism 0.1 to 0.5 mm; proposed brick 10 to 30 mm.

References:
- Mandible mechanical properties and composition of the larval Glossosoma boltoni (Trichoptera, Insecta) (2024), doi:10.1038/s41598-024-55211-5

Notes. OVERLAP: the mechanism is the scraper-edge twin of pad_bristle's existing source blk_softer_bristles_clean_better_while (softer bristles clean better while wearing) - same trade, moved from a bristle array to a wedge flank, and it also echoes tip_nail_scoop's blk_duck_lingual_nail_hard_backed_soft_tip. Adds a reference the library does not have: a self-sharpening edge achieved without any transition metal, purely by tanning gradient. Printed brick idea: a wedge tip whose two flanks are different filaments (or different infill/skin), so a worn-out scraper re-trims itself during use and its life ends at a predictable, inspectable geometry. ABSTRACT ONLY - I did not read this paper's full text (no text_file in the hits), so no nanoindentation values, wear depths or mandible lengths are available; bio_scale_mm 0.1-0.5 mm is my inference for a larval trichopteran mandible and is NOT reported by the source. FDM EVIDENCE: none in this source. Doubt: differential wear in polymers is slow and substrate-dependent, so the self-sharpening may only show after many scraping cycles; a bench abrasion test (fixed cycles on sandpaper or grit film, measure keel angle) is the cheap way to falsify the brick.
