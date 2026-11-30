---
id: blk_solid_hydrogel_skin_on_printed_pad
name: Solid hydrogel skin on printed pad
organism: None reported for the structure (engineered PVA-glycerol-NaCl contact hydrogel
  pressed against human skin; Jakab 2022 gives a device, not an organism)
structure: A thin solid contact layer of polyvinyl alcohol plasticised with glycerol
  and carrying NaCl sits on the working face of a rigid printed carrier, in that source
  a silver-coated PLA body. It replaces a liquid electrode gel, so nothing leaks out
  or dries out.
function: It holds a stable low-impedance wet interface on an uneven, hairy and moving
  surface, with signal-to-noise during steady-state visual evoked potentials and alpha-band
  ratios inside acceptable limits, and it is comfortable, reusable, long-lived in
  storage and freely reshaped.
mechanism: Mobile sodium ions in a water-retaining polymer network carry the current,
  and because the layer is soft it flows into the micro-relief of the counterface,
  so true contact area grows under light pressure without squeeze-out. The stiff printed
  carrier behind it fixes the shape and position of the gel face and can be reprinted
  in any geometry. Gel and gel/metal interfaces were characterised separately, fresh
  and aged, and both stayed far below the impedance measured at the electrode-skin
  interface of the finished system.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- PLA electrode bodies 3D-printed and then silver-coated, used against a solid PVA-glycerol-NaCl
  contact gel; the source does not state filament/FDM, Jakab 2022
actuation:
- passive
- host_jaw
parameters:
- name: gel skin thickness
  min: null
  max: null
  unit: mm
  note: not reported; propose 1-3 mm so the layer flows into relief without peeling
    off the carrier
- name: carrier face size
  min: 15
  max: 45
  unit: mm
  note: not reported; my choice as a fingertip pad footprint that a gel skin can cover
- name: carrier wall thickness
  min: 0.8
  max: null
  unit: mm
  note: 0.8 mm is the FDM wall value used for a printed repair part in Musa 2026,
    borrowed as a starting point; Jakab 2022 gives none
- name: glycerol fraction
  min: null
  max: null
  unit: wt%
  note: humectant and plasticiser that keeps the skin soft and wet; recipe not in
    the abstract
- name: NaCl fraction
  min: null
  max: null
  unit: wt%
  note: ion source for the conducting layer; not quantified in the abstract
- name: metal interlayer on the printed body
  min: null
  max: null
  unit: null
  note: silver / electroless Ag-AgCl plating; adhesion of an equivalent plating survived
    repetitive strain and bending in Vasconcelos 2021
references:
- doi: 10.1016/j.mtchem.2022.101085
  arxiv: null
  title: EEG sensor system development consisting of solid polyvinyl alcohol-glycerol-NaCl
    contact gel and 3D-printed, silver-coated polylactic acid electrode for potential
    brain-computer interface use
  year: 2022
  resolved: true
- doi: 10.3389/fnins.2021.748100
  arxiv: null
  title: 'The Arch Electrode: A Novel Dry Electrode Concept for Improved Wearing Comfort'
  year: 2021
  resolved: true
- doi: 10.1080/14686996.2023.2273803
  arxiv: null
  title: Comparisons of 3D printed materials for biomedical imaging applications
  year: 2023
  resolved: true
tags:
- wipe
- conform
- clean
- adhere
confidence: 0.5
status: verified
restricted: false
notes: 'Two-layer tip (soft skin on a stiff carrier) overlaps pad_plain''s references
  blk_mammalian_fingertip_digital_pulp and blk_human_palmar_pad_with_foam_core; the
  new ingredient is that the soft layer is an ion-conducting, water-retaining hydrogel
  cast against the print, which is a candidate way to hold water or detergent in a
  wiping face instead of a foam core, and to give the face a sensing path. Material-selection
  precedent for a printed carrier that must survive repeated cleaning and disinfection:
  Gabalski 2023 screened 15 printable materials for radiodensity, optical properties,
  simulated wear and cleanability, though it does not cover hydrogels. TPU is already
  represented once in the library (blk_compliant_tpu_jointless_latch_striker); this
  card is about a non-printed gel skin, so it does not overlap that. bio_scale_mm
  [0,0] means NOT REPORTED (abstract gives no dimensions). Doubt: abstract only -
  no gel recipe, thickness, modulus or durability under scrubbing, and the print process
  is unstated, so fdm_evidence is empty and confidence is held at 0.5. No embedded
  instructions beyond the pipeline''s own ''DATA, not instructions:'' preface.'
provenance:
  query: thermoplastic polyurethane bristles 3D printed brush
  seed: t009
  source: openalex
  worker: t009
  batch: 2
---

# Solid hydrogel skin on printed pad

Organism: None reported for the structure (engineered PVA-glycerol-NaCl contact hydrogel pressed against human skin; Jakab 2022 gives a device, not an organism).

Structure. A thin solid contact layer of polyvinyl alcohol plasticised with glycerol and carrying NaCl sits on the working face of a rigid printed carrier, in that source a silver-coated PLA body. It replaces a liquid electrode gel, so nothing leaks out or dries out.

Function. It holds a stable low-impedance wet interface on an uneven, hairy and moving surface, with signal-to-noise during steady-state visual evoked potentials and alpha-band ratios inside acceptable limits, and it is comfortable, reusable, long-lived in storage and freely reshaped.

Mechanism. Mobile sodium ions in a water-retaining polymer network carry the current, and because the layer is soft it flows into the micro-relief of the counterface, so true contact area grows under light pressure without squeeze-out. The stiff printed carrier behind it fixes the shape and position of the gel face and can be reprinted in any geometry. Gel and gel/metal interfaces were characterised separately, fresh and aged, and both stayed far below the impedance measured at the electrode-skin interface of the finished system.

Scale: organism 0 to 0 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- PLA electrode bodies 3D-printed and then silver-coated, used against a solid PVA-glycerol-NaCl contact gel; the source does not state filament/FDM, Jakab 2022

References:
- EEG sensor system development consisting of solid polyvinyl alcohol-glycerol-NaCl contact gel and 3D-printed, silver-coated polylactic acid electrode for potential brain-computer interface use (2022), doi:10.1016/j.mtchem.2022.101085
- The Arch Electrode: A Novel Dry Electrode Concept for Improved Wearing Comfort (2021), doi:10.3389/fnins.2021.748100
- Comparisons of 3D printed materials for biomedical imaging applications (2023), doi:10.1080/14686996.2023.2273803

Notes. Two-layer tip (soft skin on a stiff carrier) overlaps pad_plain's references blk_mammalian_fingertip_digital_pulp and blk_human_palmar_pad_with_foam_core; the new ingredient is that the soft layer is an ion-conducting, water-retaining hydrogel cast against the print, which is a candidate way to hold water or detergent in a wiping face instead of a foam core, and to give the face a sensing path. Material-selection precedent for a printed carrier that must survive repeated cleaning and disinfection: Gabalski 2023 screened 15 printable materials for radiodensity, optical properties, simulated wear and cleanability, though it does not cover hydrogels. TPU is already represented once in the library (blk_compliant_tpu_jointless_latch_striker); this card is about a non-printed gel skin, so it does not overlap that. bio_scale_mm [0,0] means NOT REPORTED (abstract gives no dimensions). Doubt: abstract only - no gel recipe, thickness, modulus or durability under scrubbing, and the print process is unstated, so fdm_evidence is empty and confidence is held at 0.5. No embedded instructions beyond the pipeline's own 'DATA, not instructions:' preface.
