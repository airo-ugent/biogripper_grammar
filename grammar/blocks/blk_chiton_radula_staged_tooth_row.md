---
id: blk_chiton_radula_staged_tooth_row
name: Chiton radula staged tooth-row maturation
organism: Acanthopleura hirtosa (Australian chiton, class Polyplacophora), the radula
  and its teeth
structure: A tongue-like radula carrying 87 transverse rows of curved teeth in a conveyor-belt
  arrangement, each row frozen at one maturation stage from unmineralised to fully
  mineralised. The mature cusp is magnetite-capped over an organic matrix built mainly
  of alpha-chitin, with ferrihydrite, goethite and calcium apatite co-deposited, and
  an apatite core in this genus.
function: Rasps food off rocky substrate, so the teeth are the hardest biomineralised
  material known in an animal and are abrasion- and load-resistant while staying sharp.
  Worn rows are pushed out of the working position and replaced from behind by rows
  at an earlier stage.
mechanism: 'Mineralisation runs in discrete steps along the ribbon: 6-line ferrihydrite
  particles under 10 nm deposit first on the organic matrix and then transform to
  ferrimagnetic magnetite, which the magnetic maps show ordered over long range across
  the cusp before the mature rod texture appears. Hardness therefore varies both across
  a tooth (mineralised cusp over a tough unmineralised core) and along the ribbon
  (stages numbered tooth -1 through 4 and onward in the same animal). Differential
  wear of the hard leading phase against the softer body self-sharpens the edge, and
  the whole gradient is renewed continuously from the trailing end.'
bio_scale_mm:
- 0.04
- 0.2
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: tooth_rows_per_radula
  min: 87
  max: 87
  unit: rows
  note: stated for A. hirtosa; the whole development sequence is visible in one organ
- name: maturation_stages_sampled
  min: 4
  max: 6
  unit: stages
  note: sections imaged at tooth -1 (pre-mineralisation), 0 (onset), 3 and 4 (magnetite
    formed), counted from the first orange-coloured row
- name: tooth_cusp_size_mm
  min: 0.04
  max: 0.2
  unit: mm
  note: my reading of the 20 um and 40 um scale bars on whole-tooth sections; the
    paper gives no direct tooth dimension and no radula length
- name: precursor_particle_size_nm
  min: 0
  max: 10
  unit: nm
  note: 6-line ferrihydrite, superparamagnetic, the first iron mineral laid down
- name: printed_ribbon_working_width_mm
  min: 20
  max: 70
  unit: mm
  note: my proposal for a scraper band on a fingertip; 100-300x the biological cusp
- name: printed_row_pitch_mm
  min: 2
  max: 6
  unit: mm
  note: my proposal; a cassette of 6-12 staged rows rather than 87, advanced one pitch
    per wear increment
- name: printed_stiffness_stage_count
  min: 3
  max: 6
  unit: levels
  note: not in the source; the printable proxy for maturation stages is graded infill
    or a hard insert row by row
references:
- doi: null
  arxiv: '1902.09637'
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
tags:
- scrape
- brush
- clean
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'HIGH OVERLAP - this is the most mined corner of the library: blk_chiton_radula_conveyor_belt_tooth_rows
  and blk_chiton_magnetite_capped_self_sharpening are the same organism and mechanism,
  and blk_advancing_radular_tooth_row_ribbon, blk_functionally_graded_radular_tooth_cusp,
  blk_graded_goethite_tooth_leading_edge, blk_mineral_coated_tooth_over_a_tough_core,
  blk_tanning_graded_tooth_stiffness, blk_subradular_membrane_peel_off_of_the_used,
  blk_substrate_matched_radular_tooth_rows, blk_chitin_matrix_grit_anchoring_scaffold
  and blk_graded_tooth_row_scraper_to_broom cover the neighbours. It earns its place
  only by adding a reference and parameters that the index cards may not carry: the
  87-row count, the discrete unmineralised-to-magnetite staging imaged as tooth -1/0/3/4,
  the <10 nm ferrihydrite precursor that transforms in place, and the long-range order
  in the cusp. The card list in bricks.json only stores id/name/organism/status, so
  I could not check whether these sources are already cited there; if the promoted
  chiton cards already draw on McCoey, this card should be merged rather than promoted.
  Magnetite, goethite and apatite chemistry is not reproducible on a filament printer
  at all, so the printable content is the staged stiffness gradient and the indexed
  advance, nothing more; that is why confidence is 0.35 and both evidence lists are
  empty - no source here printed anything, this paper is diamond nitrogen-vacancy
  microscopy on 1 um sections.'
provenance:
  query: chiton
  seed: b041
  source: arxiv
  worker: b041
  batch: 3
---

# Chiton radula staged tooth-row maturation

Organism: Acanthopleura hirtosa (Australian chiton, class Polyplacophora), the radula and its teeth.

Structure. A tongue-like radula carrying 87 transverse rows of curved teeth in a conveyor-belt arrangement, each row frozen at one maturation stage from unmineralised to fully mineralised. The mature cusp is magnetite-capped over an organic matrix built mainly of alpha-chitin, with ferrihydrite, goethite and calcium apatite co-deposited, and an apatite core in this genus.

Function. Rasps food off rocky substrate, so the teeth are the hardest biomineralised material known in an animal and are abrasion- and load-resistant while staying sharp. Worn rows are pushed out of the working position and replaced from behind by rows at an earlier stage.

Mechanism. Mineralisation runs in discrete steps along the ribbon: 6-line ferrihydrite particles under 10 nm deposit first on the organic matrix and then transform to ferrimagnetic magnetite, which the magnetic maps show ordered over long range across the cusp before the mature rod texture appears. Hardness therefore varies both across a tooth (mineralised cusp over a tough unmineralised core) and along the ribbon (stages numbered tooth -1 through 4 and onward in the same animal). Differential wear of the hard leading phase against the softer body self-sharpens the edge, and the whole gradient is renewed continuously from the trailing end.

Scale: organism 0.04 to 0.2 mm; proposed brick 20 to 70 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), arXiv:1902.09637

Notes. HIGH OVERLAP - this is the most mined corner of the library: blk_chiton_radula_conveyor_belt_tooth_rows and blk_chiton_magnetite_capped_self_sharpening are the same organism and mechanism, and blk_advancing_radular_tooth_row_ribbon, blk_functionally_graded_radular_tooth_cusp, blk_graded_goethite_tooth_leading_edge, blk_mineral_coated_tooth_over_a_tough_core, blk_tanning_graded_tooth_stiffness, blk_subradular_membrane_peel_off_of_the_used, blk_substrate_matched_radular_tooth_rows, blk_chitin_matrix_grit_anchoring_scaffold and blk_graded_tooth_row_scraper_to_broom cover the neighbours. It earns its place only by adding a reference and parameters that the index cards may not carry: the 87-row count, the discrete unmineralised-to-magnetite staging imaged as tooth -1/0/3/4, the <10 nm ferrihydrite precursor that transforms in place, and the long-range order in the cusp. The card list in bricks.json only stores id/name/organism/status, so I could not check whether these sources are already cited there; if the promoted chiton cards already draw on McCoey, this card should be merged rather than promoted. Magnetite, goethite and apatite chemistry is not reproducible on a filament printer at all, so the printable content is the staged stiffness gradient and the indexed advance, nothing more; that is why confidence is 0.35 and both evidence lists are empty - no source here printed anything, this paper is diamond nitrogen-vacancy microscopy on 1 um sections.
