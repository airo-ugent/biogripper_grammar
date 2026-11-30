---
id: blk_wear_facet_contact_area_readout
name: Wear-facet contact area readout
organism: Stylommatophoran gastropods (land snails and slugs) fed food paste on sandpaper;
  no species named in the abstract
structure: Teeth set in a flexible chitinous ribbon whose supporting structures control
  how far each tooth can tilt and deflect when it meets a grit grain. Grazing a graded
  abrasive surface for a month grinds flat, oriented facets on the teeth.
function: The facets record which faces of which teeth really carried load, giving
  the true contact area and the direction of force during feeding, which feeding tracks
  left on rock cannot resolve.
mechanism: 'Contact concentrates where the ribbon presses grains into the teeth, so
  the pattern of material loss maps the load path: the amount lost and the number
  of teeth showing facets both scale with the roughness of the counter-surface, and
  the orientation of each facet reconstructs the force vector. The array survives
  this loss because the radular supporting structures, not the tooth material, take
  the bending. Printed analogue: a toothed wipe or scrape lip whose working face is
  a shallow sacrificial facet in a lower-cost outer layer, which wears flat only where
  contact actually happens and turns translucent TPU into a wear and side-load indicator;
  the same lip dragged over grit coupons of known size gives a measured contact patch
  for the brick.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: coupon_grit_size_mm
  min: 0.1
  max: 1.0
  unit: mm
  note: proposed test grit range; the abstract says sandpapers of different roughness
    without giving grades, and blk_mollusc_radular_tooth_ribbon used 0.3-0.5 mm
- name: facet_width_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed; the readable contact patch per tooth after wear-in
- name: sacrificial_layer_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; wear allowance before the load-carrying core is reached
- name: teeth_showing_facets
  min: 4
  max: 25
  unit: count
  note: proposed; number of teeth engaged, which rises with substrate roughness in
    the source
- name: lip_rake_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed; facet orientation reads the force direction, so the initial rake
    sets the sensitivity
- name: normal_load_N
  min: 1
  max: 10
  unit: N
  note: proposed; wipe and scrape normal load during the readout test
- name: contrast_layer_count
  min: 2
  max: 4
  unit: count
  note: proposed; alternating colour or durometer layers that make the facet depth
    readable
references:
- doi: 10.1016/j.biotri.2021.100164
  arxiv: null
  title: Substrate Roughness Induced Wear Pattern in Gastropod Radulae
  year: 2021
  resolved: true
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula.'
  year: 2024
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.7
status: parked
restricted: false
notes: 'OVERLAP: distinct from blk_self_sharpening_differential_wear, where differential
  wear is used to keep an edge sharp; here wear is the readout and the supporting
  structures are what save the teeth, so it grounds blk_limpet_radular_rasp_band and
  blk_collectively_loaded_radular_tooth_rows on the load-sharing point. VALUE: this
  is the one hit in the seed that reports an experimental method (controlled feeding
  on graded abrasive) rather than descriptive morphology, so it doubles as a bench
  test for printed toothed tips, which the review 10.1116/6.0003672 also calls for
  when it mentions physical models tested on substrates. SCALES: bio_scale_mm is my
  estimate for a stylommatophoran radula and is not source-reported; the abstract
  names no grit grades and gives no facet dimensions, so all parameters are proposed
  and need a full-text pass. print_scale_mm 20-50 mm is the lip blank that a facet
  can develop on. NO PRINT EVIDENCE: nothing was printed by either source; the coupon
  argument is a 40 x 12 mm two-layer strip with 2 mm teeth, printable as a multimaterial
  FDM part with the soft layer on top. HIGH WEAR COST: the facet is consumable, so
  this brick is a sensor and a sacrificial skin, not a permanent edge.'
provenance:
  query: radula tooth wear substrate scraping
  seed: z011
  source: s2
  worker: z011
  batch: 2
---

# Wear-facet contact area readout

Organism: Stylommatophoran gastropods (land snails and slugs) fed food paste on sandpaper; no species named in the abstract.

Structure. Teeth set in a flexible chitinous ribbon whose supporting structures control how far each tooth can tilt and deflect when it meets a grit grain. Grazing a graded abrasive surface for a month grinds flat, oriented facets on the teeth.

Function. The facets record which faces of which teeth really carried load, giving the true contact area and the direction of force during feeding, which feeding tracks left on rock cannot resolve.

Mechanism. Contact concentrates where the ribbon presses grains into the teeth, so the pattern of material loss maps the load path: the amount lost and the number of teeth showing facets both scale with the roughness of the counter-surface, and the orientation of each facet reconstructs the force vector. The array survives this loss because the radular supporting structures, not the tooth material, take the bending. Printed analogue: a toothed wipe or scrape lip whose working face is a shallow sacrificial facet in a lower-cost outer layer, which wears flat only where contact actually happens and turns translucent TPU into a wear and side-load indicator; the same lip dragged over grit coupons of known size gives a measured contact patch for the brick.

Scale: organism 0.5 to 5 mm; proposed brick 20 to 50 mm.

References:
- Substrate Roughness Induced Wear Pattern in Gastropod Radulae (2021), doi:10.1016/j.biotri.2021.100164
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula. (2024), doi:10.1116/6.0003672

Notes. OVERLAP: distinct from blk_self_sharpening_differential_wear, where differential wear is used to keep an edge sharp; here wear is the readout and the supporting structures are what save the teeth, so it grounds blk_limpet_radular_rasp_band and blk_collectively_loaded_radular_tooth_rows on the load-sharing point. VALUE: this is the one hit in the seed that reports an experimental method (controlled feeding on graded abrasive) rather than descriptive morphology, so it doubles as a bench test for printed toothed tips, which the review 10.1116/6.0003672 also calls for when it mentions physical models tested on substrates. SCALES: bio_scale_mm is my estimate for a stylommatophoran radula and is not source-reported; the abstract names no grit grades and gives no facet dimensions, so all parameters are proposed and need a full-text pass. print_scale_mm 20-50 mm is the lip blank that a facet can develop on. NO PRINT EVIDENCE: nothing was printed by either source; the coupon argument is a 40 x 12 mm two-layer strip with 2 mm teeth, printable as a multimaterial FDM part with the soft layer on top. HIGH WEAR COST: the facet is consumable, so this brick is a sensor and a sacrificial skin, not a permanent edge.
