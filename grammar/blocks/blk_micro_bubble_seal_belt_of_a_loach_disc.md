---
id: blk_micro_bubble_seal_belt_of_a_loach_disc
name: Micro-bubble seal belt of a loach disc
organism: Beaufortia kweichowensis (Guizhou hillstream loach, Gastromyzontidae), unculi
  micro-column field on the ventral fin and body skin of the attachment disc
structure: The whole underside forms a disc of pectoral fins, pelvic fins and oral
  tissue, 654 to 895 mm squared on a 51 to 73 mm fish. Its seal zone is carpeted with
  keratinous micro-columns (unculi) averaging 9 um diameter with slightly concave
  bases, continuous at the fin-ray roots and standing in the gaps between rays.
function: It holds the fish on wet, slippery and fouled rock at any slope in a torrent,
  resisting a normal pull of up to about 1000 times body weight, and the fish attaches
  without having to press itself down first.
mechanism: 'When the column field is wet it entraps a ring of about 50 um bubbles;
  the partial-wetting liquid bridges raise the fluidic resistance of the micro-gap,
  so the disc sustains a much larger pressure difference - over 20 N with bubbles
  against about 8 N without, and dissolving the bubbles with ethanol collapses the
  adhesion while the columns never touch the substrate. So the micro-texture works
  as a leak resistor, not as friction, and the fin rays between the sealed zones carry
  the tangential load instead. It fails on rough surfaces: tenacity falls off with
  roughness and the fish could not attach above about 63 um.'
bio_scale_mm:
- 28.9
- 33.7
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_footprint_area_mm2
  min: 654.0
  max: 895.0
  unit: mm2
  note: 'source: measured attachment disc area of 12 fish; drives the printed footprint'
- name: seal_land_width_mm
  min: 3.0
  max: 8.0
  unit: mm
  note: proposed width of the bubble-trapping belt, printed as the continuous rim
    zone
- name: rim_texture_height_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed FDM floor scaling of the 9 um unculi; 30-100x coarser, so only the
    principle transfers
- name: rim_texture_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; the printed texture must stay coarser than the bubbles it has to
    trap
- name: entrapped_bubble_diameter_mm
  min: 0.05
  max: 0.05
  unit: mm
  note: 'source: about 50 um average, five times the column diameter'
- name: max_target_roughness_mm
  min: 0.031
  max: 0.063
  unit: mm
  note: 'source: adhered to wet sandpapers down to this band, failed above about 63
    um'
- name: hold_tenacity_kPa
  min: 9.0
  max: 34.0
  unit: kPa
  note: computed from the reported 8 N (weak seal) and 20-22 N (with bubbles) over
    the 654-895 mm2 disc; measurement capped by the fish's spine breaking
references:
- doi: 10.1038/srep37221
  arxiv: null
  title: The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae
  year: 2016
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'New organism for the library - no hillstream loach or unculi card exists in
  grammar/blocks. Closest are blk_clingfish_disc_margin_friction_skirt (hierarchical
  microvilli that interdigitate on rough surfaces) and blk_remora_adaptive_suction_disc;
  this card''s different claim is that a wet seal belt can work by entrapped bubbles
  raising leak resistance, with measured before/after forces, which is the mechanism
  that would keep a TPU pad stuck to a wet tiled or glassed surface mid-wipe. Caveats
  the curator must weigh: it is passive suction (no pump, but a pressure difference),
  so it is ''without vacuum'' only in the no-generator sense; and its geometry (9
  um columns, 50 um bubbles) is one to two orders below any FDM capability, so confidence
  0.35 reflects transfer risk, not printability of a coarser land. No print evidence
  of any process. bio_scale_mm is the equivalent diameter of the source-reported disc
  area, computed as sqrt(4A/pi), not a stated length. Shares its single reference
  with the fin-ray brake card of this seed - check the dedupe rule.'
provenance:
  query: remora adhesive disc spinules friction
  seed: g020
  source: openalex
  worker: g020
  batch: 3
---

# Micro-bubble seal belt of a loach disc

Organism: Beaufortia kweichowensis (Guizhou hillstream loach, Gastromyzontidae), unculi micro-column field on the ventral fin and body skin of the attachment disc.

Structure. The whole underside forms a disc of pectoral fins, pelvic fins and oral tissue, 654 to 895 mm squared on a 51 to 73 mm fish. Its seal zone is carpeted with keratinous micro-columns (unculi) averaging 9 um diameter with slightly concave bases, continuous at the fin-ray roots and standing in the gaps between rays.

Function. It holds the fish on wet, slippery and fouled rock at any slope in a torrent, resisting a normal pull of up to about 1000 times body weight, and the fish attaches without having to press itself down first.

Mechanism. When the column field is wet it entraps a ring of about 50 um bubbles; the partial-wetting liquid bridges raise the fluidic resistance of the micro-gap, so the disc sustains a much larger pressure difference - over 20 N with bubbles against about 8 N without, and dissolving the bubbles with ethanol collapses the adhesion while the columns never touch the substrate. So the micro-texture works as a leak resistor, not as friction, and the fin rays between the sealed zones carry the tangential load instead. It fails on rough surfaces: tenacity falls off with roughness and the fish could not attach above about 63 um.

Scale: organism 28.9 to 33.7 mm; proposed brick 40 to 90 mm.

References:
- The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae (2016), doi:10.1038/srep37221

Notes. New organism for the library - no hillstream loach or unculi card exists in grammar/blocks. Closest are blk_clingfish_disc_margin_friction_skirt (hierarchical microvilli that interdigitate on rough surfaces) and blk_remora_adaptive_suction_disc; this card's different claim is that a wet seal belt can work by entrapped bubbles raising leak resistance, with measured before/after forces, which is the mechanism that would keep a TPU pad stuck to a wet tiled or glassed surface mid-wipe. Caveats the curator must weigh: it is passive suction (no pump, but a pressure difference), so it is 'without vacuum' only in the no-generator sense; and its geometry (9 um columns, 50 um bubbles) is one to two orders below any FDM capability, so confidence 0.35 reflects transfer risk, not printability of a coarser land. No print evidence of any process. bio_scale_mm is the equivalent diameter of the source-reported disc area, computed as sqrt(4A/pi), not a stated length. Shares its single reference with the fin-ray brake card of this seed - check the dedupe rule.
