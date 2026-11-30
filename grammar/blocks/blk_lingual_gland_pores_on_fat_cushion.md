---
id: blk_lingual_gland_pores_on_fat_cushion
name: Lingual gland pores on fat cushion
organism: Anas platyrhynchos f. domestica (domestic duck); compared with Anser anser
  f. domestica (domestic goose)
structure: On the smooth lateral surfaces of the tongue body, 16-18 gland openings
  are set in a line with a mean spacing of 0.9-1.8 mm; the prominence adds 2-3 openings
  on each caudo-lateral surface and the root carries three pairs of caudo-median openings.
  Beneath this mucosa a layer of yellow adipose tissue fills the space over the entoglossal
  cartilage, forming a cushion thickest in the caudal body and under the prominence,
  split into left and right bands forward by a thin vertical connective septum; the
  fat completely surrounds the gland complexes.
function: The glands mucus the tongue so food, sand and detritus slide over it instead
  of sticking, letting the animal move items from water into the oesophagus without
  abrasion. The goose study adds that the fat layer reduces the pressure of a food
  bolus passing through and helps push mucus out of the glands, so cushion and lubrication
  serve one duty.
mechanism: 'A pressurised soft substrate acting on a duct net: compressing the fat
  cushion squeezes the glands embedded in it and expresses mucus out of the pore line
  onto the sliding face. The lubricated skin keeps friction low exactly where the
  load is highest, while the septa and compartmentalised bands stop the cushion from
  being milked sideways. A printed analogue is a firm thin skin over a thick soft
  core bored with a pore line and a feed channel, delivering fluid where the pad presses.'
bio_scale_mm:
- 16.0
- 49.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
parameters:
- name: pore row count
  min: 16
  max: 18
  unit: openings
  note: rostral lingual gland openings in one linear row on each lateral surface
- name: pore pitch
  min: 0.9
  max: 1.8
  unit: mm
  note: mean distance between openings as measured in the duck
- name: secondary pore count
  min: 2
  max: 3
  unit: openings per side
  note: caudo-lateral gland openings on the prominence
- name: median gland pairs
  min: 3
  max: 3
  unit: pairs
  note: caudo-median openings arranged linearly in the root
- name: cushion layer thickness
  min: null
  max: null
  unit: mm
  note: described as a well-developed cushion in the caudal body and prominence; no
    measurement in the fetched text
- name: skin thickness over cushion
  min: 0.076
  max: 0.229
  unit: mm
  note: keratinized layer and whole epithelium of the orthokeratinized cover
- name: printed pore pitch
  min: 1.5
  max: 3
  unit: mm
  note: 'proposed: at least 3-4 nozzle widths so the pores survive printing and do
    not weld shut'
- name: printed soft core thickness
  min: 6
  max: 12
  unit: mm
  note: proposed TPU cushion with an internal feed channel, under a firmer 0.6-1.5
    mm skin
references:
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
- doi: 10.1002/ar.21447
  arxiv: null
  title: Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f.
    Domestica)
  year: 2011
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.45
status: parked
restricted: false
notes: 'Overlap: the mechanical half duplicates the existing cushion bricks (blk_cat_paw_pad_two_layer_lattice_cushion,
  blk_fluid_filled_digital_pulp_cushion, blk_heel_pad_compartmented_lattice, blk_digital_cushion_hemispherical_preload_pad);
  the fluid half duplicates blk_snail_foot_transitional_adhesion_pad, blk_duo_gland_switchable_adhesive_footprint
  and blk_bee_galeal_capillary_channel. Kept because it is the only card in this seed
  that ties a measured pore pitch (0.9-1.8 mm) to a load-bearing cushion and, most
  usefully for this gripper, to carrying cleaning media: a pad that weeps fluid where
  it presses and releases debris instead of smearing it. Real risks: an FDM print
  cannot easily make a leak-proof channel network that is also compliant, and neither
  source measured secretion rate, film thickness or friction reduction, so the fluid
  function is proposed, not evidenced. No printed version in any source.'
provenance:
  query: duck bill lamellae filter feeding morphology
  seed: z006
  source: openalex
  worker: z006
  batch: 2
---

# Lingual gland pores on fat cushion

Organism: Anas platyrhynchos f. domestica (domestic duck); compared with Anser anser f. domestica (domestic goose).

Structure. On the smooth lateral surfaces of the tongue body, 16-18 gland openings are set in a line with a mean spacing of 0.9-1.8 mm; the prominence adds 2-3 openings on each caudo-lateral surface and the root carries three pairs of caudo-median openings. Beneath this mucosa a layer of yellow adipose tissue fills the space over the entoglossal cartilage, forming a cushion thickest in the caudal body and under the prominence, split into left and right bands forward by a thin vertical connective septum; the fat completely surrounds the gland complexes.

Function. The glands mucus the tongue so food, sand and detritus slide over it instead of sticking, letting the animal move items from water into the oesophagus without abrasion. The goose study adds that the fat layer reduces the pressure of a food bolus passing through and helps push mucus out of the glands, so cushion and lubrication serve one duty.

Mechanism. A pressurised soft substrate acting on a duct net: compressing the fat cushion squeezes the glands embedded in it and expresses mucus out of the pore line onto the sliding face. The lubricated skin keeps friction low exactly where the load is highest, while the septa and compartmentalised bands stop the cushion from being milked sideways. A printed analogue is a firm thin skin over a thick soft core bored with a pore line and a feed channel, delivering fluid where the pad presses.

Scale: organism 16 to 49 mm; proposed brick 40 to 80 mm.

References:
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2
- Functional Morphology of the Tongue in the Domestic Goose (Anser Anser f. Domestica) (2011), doi:10.1002/ar.21447

Notes. Overlap: the mechanical half duplicates the existing cushion bricks (blk_cat_paw_pad_two_layer_lattice_cushion, blk_fluid_filled_digital_pulp_cushion, blk_heel_pad_compartmented_lattice, blk_digital_cushion_hemispherical_preload_pad); the fluid half duplicates blk_snail_foot_transitional_adhesion_pad, blk_duo_gland_switchable_adhesive_footprint and blk_bee_galeal_capillary_channel. Kept because it is the only card in this seed that ties a measured pore pitch (0.9-1.8 mm) to a load-bearing cushion and, most usefully for this gripper, to carrying cleaning media: a pad that weeps fluid where it presses and releases debris instead of smearing it. Real risks: an FDM print cannot easily make a leak-proof channel network that is also compliant, and neither source measured secretion rate, film thickness or friction reduction, so the fluid function is proposed, not evidenced. No printed version in any source.
