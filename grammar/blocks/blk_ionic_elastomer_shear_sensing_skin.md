---
id: blk_ionic_elastomer_shear_sensing_skin
name: Ionic elastomer shear-sensing skin
organism: None named in source - ion-conducting elastomer (ionogel, ionic polymer
  metal composite, ionic liquid-crystal elastomer) sensor layer
structure: A thin ion-conducting elastomer film with dispersed ionic liquid, sandwiched
  between compliant electrodes, read as a capacitive or impedometric element; the
  same material class also works in reverse as a bending actuator.
function: It reports the tangential load in a contact pad - the shear that builds
  just before the pad slips - while being as soft and stretchable as the pad it is
  buried in, which is what a wiping or scraping gripper needs to hold a constant contact
  state.
mechanism: Deformation moves the dispersed ions and changes the double-layer capacitance
  or impedance at the electrodes, so strain, pressure and shear each shift the signal;
  liquid-crystal elastomer variants also generate a flexoelectric signal that can
  be amplified by integrating an organic electrochemical transistor. The layer adds
  essentially no restoring stiffness of its own compared with the surrounding elastomer.
bio_scale_mm:
- 1.0
- 50.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: sensing_layer_thickness
  min: 0.2
  max: 2
  unit: mm
  note: Proposed; the review abstract gives no thickness and its full text was not
    fetched
- name: pad_footprint_of_layer
  min: 200
  max: 2000
  unit: mm^2
  note: Proposed so the layer fits a fingertip pad (library pad_plain) without altering
    its shear compliance
- name: electrode_stretch_modulus
  min: null
  max: null
  unit: MPa
  note: Must stay below the host TPU pad's modulus or the layer stiffens the pad;
    no value in the abstract
- name: signal_class
  min: null
  max: null
  unit: configuration
  note: Strain, pressure and shear sensor classes are named in the abstract; the shear
    mode is the one relevant to a wiping pad
references:
- doi: 10.1016/j.eng.2021.02.014
  arxiv: null
  title: Ionic Elastomers for Electric Actuators and Sensors
  year: 2021
  resolved: true
tags:
- conform
- wipe
confidence: 0.25
status: verified
restricted: false
notes: 'OVERLAP: this is a sensing alternative to blk_shear_reading_elastomeric_skin_pad
  (verified, human fingertip) and it duplicates the shear-readout role already served
  by pad_pocket''s Hall taxel stack, so its value is only as a soft-ionics option
  and it should probably be parked. Weakest card in the batch: only the review abstract
  was available (no text_file for this hit), it names no organism, no numeric performance,
  and its printing mention is 4D-printed systems as a future direction, which is not
  a print of this mechanism - hence both evidence lists are empty by the rule that
  inference is not allowed. Confidence 0.25 reflects that an encapsulated ionic layer
  in a 5-150 mm TPU/PETG print is plausible but unevidenced here, and sealing an ionic
  gel against a wiping environment is the hard part. Kept because the seed query returned
  it and a later seed on shear readout may want the pointer. bio_scale_mm 1-50 mm
  is the film-scale to pad-scale span of the reviewed devices as implied by the abstract''s
  wearable-skin framing (assumption); print_scale_mm 20-60 mm is a fingertip pad footprint.'
provenance:
  query: remote center compliance device elastomer shear pad
  seed: t022
  source: openalex
  worker: t022
  batch: 2
---

# Ionic elastomer shear-sensing skin

Organism: None named in source - ion-conducting elastomer (ionogel, ionic polymer metal composite, ionic liquid-crystal elastomer) sensor layer.

Structure. A thin ion-conducting elastomer film with dispersed ionic liquid, sandwiched between compliant electrodes, read as a capacitive or impedometric element; the same material class also works in reverse as a bending actuator.

Function. It reports the tangential load in a contact pad - the shear that builds just before the pad slips - while being as soft and stretchable as the pad it is buried in, which is what a wiping or scraping gripper needs to hold a constant contact state.

Mechanism. Deformation moves the dispersed ions and changes the double-layer capacitance or impedance at the electrodes, so strain, pressure and shear each shift the signal; liquid-crystal elastomer variants also generate a flexoelectric signal that can be amplified by integrating an organic electrochemical transistor. The layer adds essentially no restoring stiffness of its own compared with the surrounding elastomer.

Scale: organism 1 to 50 mm; proposed brick 20 to 60 mm.

References:
- Ionic Elastomers for Electric Actuators and Sensors (2021), doi:10.1016/j.eng.2021.02.014

Notes. OVERLAP: this is a sensing alternative to blk_shear_reading_elastomeric_skin_pad (verified, human fingertip) and it duplicates the shear-readout role already served by pad_pocket's Hall taxel stack, so its value is only as a soft-ionics option and it should probably be parked. Weakest card in the batch: only the review abstract was available (no text_file for this hit), it names no organism, no numeric performance, and its printing mention is 4D-printed systems as a future direction, which is not a print of this mechanism - hence both evidence lists are empty by the rule that inference is not allowed. Confidence 0.25 reflects that an encapsulated ionic layer in a 5-150 mm TPU/PETG print is plausible but unevidenced here, and sealing an ionic gel against a wiping environment is the hard part. Kept because the seed query returned it and a later seed on shear readout may want the pointer. bio_scale_mm 1-50 mm is the film-scale to pad-scale span of the reviewed devices as implied by the abstract's wearable-skin framing (assumption); print_scale_mm 20-60 mm is a fingertip pad footprint.
