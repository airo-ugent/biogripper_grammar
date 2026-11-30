---
id: blk_cored_versus_coreless_papilla_stiffness
name: Cored versus coreless papilla stiffness pairing
organism: Anser anser f. domestica (domestic goose) and Anas platyrhynchos f. domestica
  (domestic duck)
structure: 'The lateral surfaces of the tongue body carry two structurally different
  papilla classes side by side: conical papillae, which are epithelial pegs built
  on well-developed connective-tissue cores and covered by thick orthokeratin, and
  filiform papillae, which are simply long keratinized processes of the epithelium
  with no core at all and form a dense brush over and between the cones.'
function: The cored cones brace, grip and, together with the bill lamellae, cut; the
  coreless filiform brush does the filtering and traps fine particles while bending
  over the items underneath. Both animals need the two classes at once to move from
  sieving prey to cropping vegetation.
mechanism: 'Stiffness is set by whether the process contains a connective-tissue core,
  not by its outside shape alone: a cored cone behaves as a short beam with an internal
  post and resists transverse load, while a coreless filament is a tapering keratin
  cantilever that deflects and recovers. The filiform brush also overlaps the cones,
  so the compliant elements shield the load-bearing ones and the field keeps working
  over a range of item sizes. Inclination separates the two classes further - the
  small conical plates lean 40-45 deg toward the ventral side, the large cones only
  20-30 deg caudally - so the same field has a raking set and a bracing set.'
bio_scale_mm:
- 10.0
- 49.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: conical papilla pairs per tongue
  min: 6
  max: 20
  unit: pairs
  note: 'duck: 14 pairs small conical in the rostral body plus 6 pairs large conical
    behind them'
- name: small cone inclination
  min: 40
  max: 45
  unit: deg
  note: measured toward the ventral surface of the tongue
- name: large cone inclination
  min: 20
  max: 30
  unit: deg
  note: caudal, measured to the lingual body
- name: cone count in prominence rows
  min: 12
  max: 16
  unit: cones
  note: 16 in the first row (8 per side), 12 in the second (6 per side), tips bent
    over the flat root surface
- name: keratin cover thickness on cones
  min: 0.076
  max: 0.229
  unit: mm
  note: orthokeratinized epithelium over conical papillae, duck morphometry
- name: papilla field length
  min: 30
  max: 49
  unit: mm
  note: lingual body with prominence averages 4.9 cm
- name: printed field length
  min: 40
  max: 70
  unit: mm
  note: proposed, one finger segment so both classes fit in one print
- name: printed core infill split
  min: 15
  max: 100
  unit: percent
  note: 'proposed: cored teeth solid or with a 100% infill post, coreless teeth hollow
    or 15-30% infill, so one file prints both stiffness classes without a second filament'
references:
- doi: 10.1002/ar.21447
  arxiv: null
  title: Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f.
    Domestica)
  year: 2011
  resolved: true
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
tags:
- brush
- capture
- conform
- clean
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: strongest with blk_duck_tongue_papillae_filter_brush (verified) and
  with the pad_bristle family (blk_cat_tongue_filiform_papillae_array, blk_tapered_rooted_hair_bristle_array,
  blk_density_graded_rabbit_filiform_bristle_field, blk_resilin_graded_bristle_socket,
  blk_angled_bristle_array_anisotropic). It is worth keeping because the biological
  design variable here is the presence or absence of an internal core, not the density,
  diameter or inclination those bricks already use - and that maps onto one FDM lever:
  solid versus hollow / infill percentage in the same brush field. The two inclination
  sets (40-45 deg vs 20-30 deg) and the 16/12 cone rows are new numbers for the library.
  Individual papilla height and width are in the duck paper''s Table 1 but do not
  appear in the fetched text (truncated at ~20k characters), so none is quoted. No
  printed version in any source.'
provenance:
  query: duck bill lamellae filter feeding morphology
  seed: z006
  source: openalex
  worker: z006
  batch: 2
---

# Cored versus coreless papilla stiffness pairing

Organism: Anser anser f. domestica (domestic goose) and Anas platyrhynchos f. domestica (domestic duck).

Structure. The lateral surfaces of the tongue body carry two structurally different papilla classes side by side: conical papillae, which are epithelial pegs built on well-developed connective-tissue cores and covered by thick orthokeratin, and filiform papillae, which are simply long keratinized processes of the epithelium with no core at all and form a dense brush over and between the cones.

Function. The cored cones brace, grip and, together with the bill lamellae, cut; the coreless filiform brush does the filtering and traps fine particles while bending over the items underneath. Both animals need the two classes at once to move from sieving prey to cropping vegetation.

Mechanism. Stiffness is set by whether the process contains a connective-tissue core, not by its outside shape alone: a cored cone behaves as a short beam with an internal post and resists transverse load, while a coreless filament is a tapering keratin cantilever that deflects and recovers. The filiform brush also overlaps the cones, so the compliant elements shield the load-bearing ones and the field keeps working over a range of item sizes. Inclination separates the two classes further - the small conical plates lean 40-45 deg toward the ventral side, the large cones only 20-30 deg caudally - so the same field has a raking set and a bracing set.

Scale: organism 10 to 49 mm; proposed brick 40 to 70 mm.

References:
- Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f. Domestica) (2011), doi:10.1002/ar.21447
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2

Notes. Overlap: strongest with blk_duck_tongue_papillae_filter_brush (verified) and with the pad_bristle family (blk_cat_tongue_filiform_papillae_array, blk_tapered_rooted_hair_bristle_array, blk_density_graded_rabbit_filiform_bristle_field, blk_resilin_graded_bristle_socket, blk_angled_bristle_array_anisotropic). It is worth keeping because the biological design variable here is the presence or absence of an internal core, not the density, diameter or inclination those bricks already use - and that maps onto one FDM lever: solid versus hollow / infill percentage in the same brush field. The two inclination sets (40-45 deg vs 20-30 deg) and the 16/12 cone rows are new numbers for the library. Individual papilla height and width are in the duck paper's Table 1 but do not appear in the fetched text (truncated at ~20k characters), so none is quoted. No printed version in any source.
