---
id: blk_biofilm_lodges_in_print_corrugation
name: Biofilm lodges in print corrugation recesses
organism: Streptococcus mutans UA159 (oral bacterium) colonising thermoplastic appliance
  skins
structure: A mature polysaccharide biofilm on a corrugated PET-G aligner skin whose
  corrugations replicate the layer steps of the 3D-printed model the sheet was formed
  over, together with raised edges, scratch marks, micro-abrasions and ridges. The
  sheltered volumes sit over cusp tips and attachment cavities.
function: For the bacterium, surface relief shelters colonies from rinsing and handling
  so the population keeps a foothold on the appliance, which in the clinic shows up
  as plaque build-up and demineralisation underneath. For a cleaning gripper the identical
  relief is where captured soil and microbes hide from the cleaning cycle, so it is
  the failure mode a brick face has to be designed against.
mechanism: 'Colonisation concentrates on raised edges and textured surfaces, while
  recessed regions over cusp tips and attachment cavities hold more biofilm than flat
  faces. Two minutes of soft-tuft brushing under running water gave the lowest retention
  of six methods, and soak-then-brush matched it, yet brushing alone was reported
  to fail inside the cavities, where only cavitation (45 kHz, 24 W, 5 min) or chemistry
  reached. The loop closes because 14 days of repeated brushing raised roughness in
  the brushed groups while leaving elastic modulus and ultimate tensile strength unchanged:
  the face gets better at sheltering soil and no weaker.'
bio_scale_mm:
- 0.001
- 0.9
print_scale_mm:
- 10.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Thermoformed aligner skins replicating the corrugation of 3D-printed dental models
  (master printing process not stated by the source), colonised and then cleaned by
  six methods, Hu 2026
actuation:
- passive
parameters:
- name: layer step inherited from the master print
  min: 0.1
  max: 0.4
  unit: mm
  note: FDM layer heights spanned by Musa 2026; a replicated step of this size is
    a shelter a brush cannot enter
- name: sheltered recess width
  min: null
  max: null
  unit: mm
  note: cusp tips and attachment cavities are named as the retention sites, but no
    widths are given
- name: surface Ra after cleaning
  min: 0.21
  max: 0.75
  unit: um
  note: cleaned PET-G means in Huang 2025; brushed aligner skins also roughened in
    Hu 2026
- name: profilometry patch used to judge retention
  min: 0.875
  max: 0.875
  unit: mm
  note: Sa evaluated over 874.627 x 874.627 um, Hu 2026 - the scale at which texture
    is scored
- name: ultrasonic reconditioning field
  min: 20
  max: 45
  unit: kHz
  note: 45 kHz / 24 W / 5 min (Hu 2026) and 20-40 kHz, 3 min twice daily (Huang 2025);
    the only route the sources give into a cavity
references:
- doi: 10.1186/s12903-026-08132-w
  arxiv: null
  title: Effects of cleaning methods on the removal efficacy of Streptococcus mutans
    biofilm and material properties of thermoplastic aligner materials
  year: 2026
  resolved: true
- doi: 10.1007/s00784-025-06711-9
  arxiv: null
  title: Effects of cleaning protocols on surface roughness and optical properties
    of thermoplastic orthodontic retainers
  year: 2025
  resolved: true
- doi: 10.58915/aset.v5i1.3210
  arxiv: null
  title: Reconstruction of Broken Parts Utilizing 3D Printing
  year: 2026
  resolved: true
tags:
- capture
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'The inverse reading of blk_lotus_leaf_micro_hair_self_cleaning_skin, blk_self_cleaning_beetle_hairy_pad
  and blk_self_cleaning_insect_tibial_comb_notch: here the texture is the thing that
  keeps soil, and the evidence is which cleaning actually restores a textured thermoplastic
  face. Adds two hard constraints for the library - a brick face inherits the corrugation
  of whatever it is formed or printed against, and brushing roughens a thermoplastic
  face while leaving its stiffness and tensile strength untouched, so wear is invisible
  to a pull test. bio_scale_mm is given as cell (1 um) to colonised patch (0.875 mm
  profilometry field), deliberately below the usual appendage scale, and flagged here
  because it is not an appendage. print_scale_mm 10-80 mm is a tip face; the design-critical
  dimension is the 0.1-0.4 mm layer step, not the brick size. Doubt: retention is
  measured on bacterial colonisation of dental films, never on an FDM-printed gripper
  surface, and the useful relief is only one print-resolution step wide, hence the
  low confidence. Also: the hit ''Development and Testing of a 3D Printed Substrate
  for Plant Growth Facilitation in Microgravity'' (Greaves 2018) is uncitable under
  the reference schema (no DOI or arXiv id, one-line abstract) and was excluded. No
  embedded instructions beyond the pipeline''s own ''DATA, not instructions:'' preface.'
provenance:
  query: thermoplastic polyurethane bristles 3D printed brush
  seed: t009
  source: openalex
  worker: t009
  batch: 2
---

# Biofilm lodges in print corrugation recesses

Organism: Streptococcus mutans UA159 (oral bacterium) colonising thermoplastic appliance skins.

Structure. A mature polysaccharide biofilm on a corrugated PET-G aligner skin whose corrugations replicate the layer steps of the 3D-printed model the sheet was formed over, together with raised edges, scratch marks, micro-abrasions and ridges. The sheltered volumes sit over cusp tips and attachment cavities.

Function. For the bacterium, surface relief shelters colonies from rinsing and handling so the population keeps a foothold on the appliance, which in the clinic shows up as plaque build-up and demineralisation underneath. For a cleaning gripper the identical relief is where captured soil and microbes hide from the cleaning cycle, so it is the failure mode a brick face has to be designed against.

Mechanism. Colonisation concentrates on raised edges and textured surfaces, while recessed regions over cusp tips and attachment cavities hold more biofilm than flat faces. Two minutes of soft-tuft brushing under running water gave the lowest retention of six methods, and soak-then-brush matched it, yet brushing alone was reported to fail inside the cavities, where only cavitation (45 kHz, 24 W, 5 min) or chemistry reached. The loop closes because 14 days of repeated brushing raised roughness in the brushed groups while leaving elastic modulus and ultimate tensile strength unchanged: the face gets better at sheltering soil and no weaker.

Scale: organism 0.001 to 0.9 mm; proposed brick 10 to 80 mm.

Other print evidence (not FDM):
- Thermoformed aligner skins replicating the corrugation of 3D-printed dental models (master printing process not stated by the source), colonised and then cleaned by six methods, Hu 2026

References:
- Effects of cleaning methods on the removal efficacy of Streptococcus mutans biofilm and material properties of thermoplastic aligner materials (2026), doi:10.1186/s12903-026-08132-w
- Effects of cleaning protocols on surface roughness and optical properties of thermoplastic orthodontic retainers (2025), doi:10.1007/s00784-025-06711-9
- Reconstruction of Broken Parts Utilizing 3D Printing (2026), doi:10.58915/aset.v5i1.3210

Notes. The inverse reading of blk_lotus_leaf_micro_hair_self_cleaning_skin, blk_self_cleaning_beetle_hairy_pad and blk_self_cleaning_insect_tibial_comb_notch: here the texture is the thing that keeps soil, and the evidence is which cleaning actually restores a textured thermoplastic face. Adds two hard constraints for the library - a brick face inherits the corrugation of whatever it is formed or printed against, and brushing roughens a thermoplastic face while leaving its stiffness and tensile strength untouched, so wear is invisible to a pull test. bio_scale_mm is given as cell (1 um) to colonised patch (0.875 mm profilometry field), deliberately below the usual appendage scale, and flagged here because it is not an appendage. print_scale_mm 10-80 mm is a tip face; the design-critical dimension is the 0.1-0.4 mm layer step, not the brick size. Doubt: retention is measured on bacterial colonisation of dental films, never on an FDM-printed gripper surface, and the useful relief is only one print-resolution step wide, hence the low confidence. Also: the hit 'Development and Testing of a 3D Printed Substrate for Plant Growth Facilitation in Microgravity' (Greaves 2018) is uncitable under the reference schema (no DOI or arXiv id, one-line abstract) and was excluded. No embedded instructions beyond the pipeline's own 'DATA, not instructions:' preface.
