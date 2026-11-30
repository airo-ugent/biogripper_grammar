---
id: blk_hierarchically_foamed_compliant_brushing
name: Hierarchically foamed compliant brushing lip
organism: Aves plumulaceous feather, afterfeather and barbs (hierarchical porous keratin
  tuft) as the analogue
structure: 'Thermoplastic strands deposited by FDM and foamed inline with supercritical
  CO2 in one continuous step, giving two pore scales inside one strand: roughly 1
  to 300 micrometre microporosity in the cell walls and 0.3 to 10 millimetre macroporosity
  between them, demonstrated in PLA, in a soft poly(lactide-co-caprolactone) copolymer
  filament and in a PLA with 10 percent beta-tricalcium phosphate particles. As a
  brick it is a brushing or wiping lip with a porous core and a denser printed skin.'
function: 'Biology: down and afterfeather are low-density, buckling-soft porous keratin
  that cushions, insulates and closes over a contact. Printed: the same two-scale
  porosity at gripper scale lets a lip or thick bristle press far at a nearly flat
  force, hold liquid or loose fibres for wet wiping, and open again to shed the debris
  between strokes.'
mechanism: Cell-wall bending takes the first part of the deflection and macro-pore
  collapse extends the plateau, so the element gets soft without getting weak and
  recovers between strokes rather than packing down. The cellular morphology is controlled
  during deposition by substrate temperature and print speed, so the pore content,
  and with it the local stiffness, can be graded along a single printed path instead
  of being fixed by the geometry.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- porous strands and hierarchical structures produced in one continuous step by Fused
  Deposition Modeling plus supercritical CO2 foaming, from food-grade PLA filament,
  a soft poly(lactide-co-caprolactone) copolymer filament and a PLA/beta-TCP 90-10
  composite filament; pores 1 to 300 micrometre micro and 0.3 to 10 millimetre macro,
  Modesto 2017
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: micropore size
  min: 1
  max: 300
  unit: um
  note: reported range for the cellular (micro) scale in the printed strands
- name: macropore size
  min: 0.3
  max: 10
  unit: mm
  note: reported range for the macro scale of the hierarchical structure
- name: deposition temperature
  min: null
  max: null
  unit: celsius
  note: named by the authors as a control on foam porosity and pore distribution;
    values not in the abstract
- name: deposition speed
  min: null
  max: null
  unit: mm/s
  note: the second in-line handle on pore morphology, which is how a stiffness gradient
    along one print would be written
- name: lip thickness
  min: 3
  max: 12
  unit: mm
  note: estimate; the macro pores are already 0.3 to 10 mm so a thinner lip is mostly
    wall
- name: ceramic filler fraction
  min: 0
  max: 10
  unit: weight or volume percent
  note: PLA to beta-TCP 90-10 in the composite filament; a stiff wear phase in a foamed
    body, useful for a scraper edge but not characterised as one
references:
- doi: 10.1002/admt.201700145
  arxiv: null
  title: 3D Printing of Polymers with Hierarchical Continuous Porosity
  year: 2017
  resolved: true
tags:
- wipe
- conform
- brush
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps blk_foamed_tpu_stable_friction_wiping_skin, blk_printed_foam_tpu_pad_with_taped_friction,
  blk_buckling_free_low_density_gyroid_tpu and blk_human_palmar_pad_with_foam_core;
  the new content is the two-scale pore numbers (1 to 300 micrometre inside 0.3 to
  10 millimetre) and the finding that print speed and deposition temperature tune
  the foam on line, which is a grading handle those bricks do not have. Big caveat:
  the process is FDM deposition plus a supercritical CO2 foaming line, so it is not
  reproducible on a desktop machine, and confidence is low for that reason — the plain-FDM
  fallback for a template is a low-infill or gyroid TPU lip, which loses the microporosity
  and therefore the liquid handling. The feather anchor is my own analogy for a hierarchical
  porous compliant keratin tuft; no source in this seed measured it, and bio_scale_mm
  is an estimate.'
provenance:
  query: 3D printed hair fused deposition modeling soft strands bristles
  seed: p006
  source: s2
  worker: p006
  batch: 3
---

# Hierarchically foamed compliant brushing lip

Organism: Aves plumulaceous feather, afterfeather and barbs (hierarchical porous keratin tuft) as the analogue.

Structure. Thermoplastic strands deposited by FDM and foamed inline with supercritical CO2 in one continuous step, giving two pore scales inside one strand: roughly 1 to 300 micrometre microporosity in the cell walls and 0.3 to 10 millimetre macroporosity between them, demonstrated in PLA, in a soft poly(lactide-co-caprolactone) copolymer filament and in a PLA with 10 percent beta-tricalcium phosphate particles. As a brick it is a brushing or wiping lip with a porous core and a denser printed skin.

Function. Biology: down and afterfeather are low-density, buckling-soft porous keratin that cushions, insulates and closes over a contact. Printed: the same two-scale porosity at gripper scale lets a lip or thick bristle press far at a nearly flat force, hold liquid or loose fibres for wet wiping, and open again to shed the debris between strokes.

Mechanism. Cell-wall bending takes the first part of the deflection and macro-pore collapse extends the plateau, so the element gets soft without getting weak and recovers between strokes rather than packing down. The cellular morphology is controlled during deposition by substrate temperature and print speed, so the pore content, and with it the local stiffness, can be graded along a single printed path instead of being fixed by the geometry.

Scale: organism 5 to 60 mm; proposed brick 25 to 60 mm.

FDM evidence:
- porous strands and hierarchical structures produced in one continuous step by Fused Deposition Modeling plus supercritical CO2 foaming, from food-grade PLA filament, a soft poly(lactide-co-caprolactone) copolymer filament and a PLA/beta-TCP 90-10 composite filament; pores 1 to 300 micrometre micro and 0.3 to 10 millimetre macro, Modesto 2017

References:
- 3D Printing of Polymers with Hierarchical Continuous Porosity (2017), doi:10.1002/admt.201700145

Notes. Overlaps blk_foamed_tpu_stable_friction_wiping_skin, blk_printed_foam_tpu_pad_with_taped_friction, blk_buckling_free_low_density_gyroid_tpu and blk_human_palmar_pad_with_foam_core; the new content is the two-scale pore numbers (1 to 300 micrometre inside 0.3 to 10 millimetre) and the finding that print speed and deposition temperature tune the foam on line, which is a grading handle those bricks do not have. Big caveat: the process is FDM deposition plus a supercritical CO2 foaming line, so it is not reproducible on a desktop machine, and confidence is low for that reason — the plain-FDM fallback for a template is a low-infill or gyroid TPU lip, which loses the microporosity and therefore the liquid handling. The feather anchor is my own analogy for a hierarchical porous compliant keratin tuft; no source in this seed measured it, and bio_scale_mm is an estimate.
