---
id: blk_functionally_graded_tarsal_setae
name: Functionally graded tarsal setae
organism: Coccinella septempunctata (seven-spotted ladybird beetle)
structure: 'The ventral tarsal pads carry dense arrays of tubular setae that flatten
  toward a spatula-like or pointed terminal about 2 um across, 50 um long at the proximal
  pad edge and 80 um at the distal edge. The setal wall is not one material: the substrate-facing
  (ventral) side of the distal 15-20 um is dominated by the elastic protein resilin
  and grades into sclerotized chitinous cuticle toward the base.'
function: Compliant tips spread onto surface asperities to build real contact area
  while stiff shafts stop the bristles from buckling and clumping together, so the
  pad sticks on smooth and rough surfaces; resilin's fatigue and wear resistance keeps
  a hairy pad working over a lifetime of many step cycles.
mechanism: 'Young''s modulus drops about three orders of magnitude along a single
  seta: 1.2 MPa in the hydrated resilin-rich tip (0-15.5 um from the tip), 2.43 GPa
  in the 15.5-26.5 um transition, 6.8 GPa at the base. Nanoindentation unloading shows
  the tip deforms purely elastically while the base deforms partly plastically; drying
  collapses the gradient to 7.2 GPa everywhere, so water content gates tip compliance.
  The dorso-ventral resilin asymmetry makes setae curl ventrally, which pre-resents
  the soft adhesive face toward the substrate.'
bio_scale_mm:
- 0.76
- 1.26
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: seta_length_um
  min: 50
  max: 80
  unit: um
  note: 50 um in the proximal pad region, 80 um distally
- name: seta_diameter_um
  min: 2.0
  max: 2.2
  unit: um
  note: measured 5 um proximal to the tip; 2.0 dry, 2.2 fresh
- name: compliant_tip_zone_um
  min: 0
  max: 15.5
  unit: um
  note: distance from the tip over which modulus stays near 1.2 MPa
- name: stiffening_transition_um
  min: 15.5
  max: 26.5
  unit: um
  note: modulus jumps to 2.43 GPa, then 6.8 GPa at the base
- name: tip_youngs_modulus_MPa
  min: 1.2
  max: 1.2
  unit: MPa
  note: 'material, not geometry: hydrated resilin-rich tip; 7200 MPa when dehydrated'
- name: shaft_youngs_modulus_GPa
  min: 6.8
  max: 6.8
  unit: GPa
  note: sclerotized setal base that resists lateral buckling
- name: printed_bristle_diameter_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: 'my scaling of a 2 um seta to FDM: low end is roughly one 0.4 mm nozzle width'
- name: printed_bristle_height_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: my scaling of 50-80 um setae; keep aspect ratio near 3:1 so bristles bend
    but recover
references:
- doi: 10.1038/ncomms2576
  arxiv: null
  title: Evidence for a material gradient in the adhesive tarsal setae of the ladybird
    beetle Coccinella septempunctata
  year: 2013
  resolved: true
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps pad_bristle (tip, template, currently only ''insect grooming setae
  and combs'') and pad_plain: it adds a design rule neither carries - a stiff shaft
  with a locally soft tip - plus the measured modulus gradient and its hydration failure
  mode. bio_scale_mm is the tarsomere-scale adhesive pad, taken from Voigt 2017 (765-1264
  um) because the ladybird papers report only setal dimensions, not pad size. print_scale_mm
  chosen as a cobot fingertip pad (25-50 mm) since no source printed one. Main doubt:
  one-filament FDM cannot make a 1.2 MPa tip on a 6.8 GPa shaft; the printable version
  only imitates the gradient geometrically (diameter taper, thin-walled tip, or a
  soft TPU bristle with a PETG backing spine), and true 2 um fibrils are far below
  FDM resolution, so this card is a scaled pad, not a seta replica.'
provenance:
  query: beetle tarsal setae attachment
  seed: s115
  source: openalex
  worker: s115
  batch: 1
---

# Functionally graded tarsal setae

Organism: Coccinella septempunctata (seven-spotted ladybird beetle).

Structure. The ventral tarsal pads carry dense arrays of tubular setae that flatten toward a spatula-like or pointed terminal about 2 um across, 50 um long at the proximal pad edge and 80 um at the distal edge. The setal wall is not one material: the substrate-facing (ventral) side of the distal 15-20 um is dominated by the elastic protein resilin and grades into sclerotized chitinous cuticle toward the base.

Function. Compliant tips spread onto surface asperities to build real contact area while stiff shafts stop the bristles from buckling and clumping together, so the pad sticks on smooth and rough surfaces; resilin's fatigue and wear resistance keeps a hairy pad working over a lifetime of many step cycles.

Mechanism. Young's modulus drops about three orders of magnitude along a single seta: 1.2 MPa in the hydrated resilin-rich tip (0-15.5 um from the tip), 2.43 GPa in the 15.5-26.5 um transition, 6.8 GPa at the base. Nanoindentation unloading shows the tip deforms purely elastically while the base deforms partly plastically; drying collapses the gradient to 7.2 GPa everywhere, so water content gates tip compliance. The dorso-ventral resilin asymmetry makes setae curl ventrally, which pre-resents the soft adhesive face toward the substrate.

Scale: organism 0.76 to 1.26 mm; proposed brick 25 to 50 mm.

References:
- Evidence for a material gradient in the adhesive tarsal setae of the ladybird beetle Coccinella septempunctata (2013), doi:10.1038/ncomms2576
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Overlaps pad_bristle (tip, template, currently only 'insect grooming setae and combs') and pad_plain: it adds a design rule neither carries - a stiff shaft with a locally soft tip - plus the measured modulus gradient and its hydration failure mode. bio_scale_mm is the tarsomere-scale adhesive pad, taken from Voigt 2017 (765-1264 um) because the ladybird papers report only setal dimensions, not pad size. print_scale_mm chosen as a cobot fingertip pad (25-50 mm) since no source printed one. Main doubt: one-filament FDM cannot make a 1.2 MPa tip on a 6.8 GPa shaft; the printable version only imitates the gradient geometrically (diameter taper, thin-walled tip, or a soft TPU bristle with a PETG backing spine), and true 2 um fibrils are far below FDM resolution, so this card is a scaled pad, not a seta replica.
