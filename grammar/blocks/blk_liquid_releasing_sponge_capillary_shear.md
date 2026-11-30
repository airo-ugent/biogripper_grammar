---
id: blk_liquid_releasing_sponge_capillary_shear
name: Liquid-releasing sponge capillary shear pad
organism: Zhangixalus arboreus (arboreal tree frog, Rhacophoridae), toe-pad surface;
  replicated as hexagonal channels written on a polyvinyl-alcohol sponge face
structure: A compliant sponge body holds water and releases it at the contacting face,
  whose surface is scored with a hexagonal channel grid of fine ridges. The grooves
  between the ridges hold and feed the liquid layer at the interface.
function: It produces a high shear force against a wet counter-surface with no glue,
  suction or mucus chemistry, and holds that force on uneven surfaces. In the frog
  it is the grip that lets the pad hold and drag on wet, rough substrates.
mechanism: Pressing the saturated sponge expels liquid onto the interface, and the
  sponge regulates the thickness of the liquid layer between structure and object.
  When the liquid present is small, surface tension breaks the layer into many microcapillary
  bridges whose resistance to sliding is what carries the shear force, together with
  solid contact of the ridge tops. Measured maximum shear force was 0.22 N against
  a flat surface and 0.34 N against an uneven one at 300 to 500 µm of press, so the
  soft structured face gained on roughness, and the shear force fell once the structure
  was made too fine because the microstructures agglomerated.
bio_scale_mm:
- 0.125
- 0.5
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- hexagonal channels of 500, 375, 250, 188 and 125 µm per side written into the face
  of a purchased PVA sponge by femtosecond laser grooving, i.e. laser machining of
  a foam rather than an additive process, Shiratori et al. 2023
actuation:
- passive
- host_jaw
parameters:
- name: hexagon side length
  min: 0.125
  max: 0.5
  unit: mm
  note: the five tested values; force dropped at the finest so the printed analogue
    should go coarser, 1 to 2 mm
- name: channel depth / ridge height
  min: null
  max: null
  unit: mm
  note: not stated in the abstract; must exceed the press stroke so the ridges stay
    standing
- name: press (indentation) depth
  min: 0.3
  max: 0.5
  unit: mm
  note: 300, 400 and 500 µm tested; printed analogue 0.5 to 2 mm of pad deflection
- name: relief between ridges at full press
  min: null
  max: null
  unit: mm
  note: keeps the liquid layer from being squeezed out entirely; the agglomeration
    limit is the failure mode
- name: liquid content
  min: null
  max: null
  unit: fraction of saturation
  note: sets the film thickness that decides whether bridges form; too much floods
    them
- name: sponge/foam face size
  min: 25
  max: 60
  unit: mm
  note: printed pad footprint
references:
- doi: 10.1063/5.0160377
  arxiv: null
  title: Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond
    laser processing of PVA sponge
  year: 2023
  resolved: true
- doi: 10.1108/ilt-07-2021-0247/v3/decision1
  arxiv: null
  title: Decision letter for "Numerical investigation of squeeze film lubrication
    on bioinspired hexagonal patterned surface"
  year: 2021
  resolved: true
tags:
- wipe
- adhere
- conform
- clean
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: this is the mechanism of blk_mucus_channel_fluid_reservoir_pad (that
  brick already names Litoria caerulea and Zhangixalus arboreus for its artificial
  replica), so the curator should treat it as a merge; it adds the fabricated geometry
  list (500/375/250/188/125 µm), the press and slide conditions, the 0.22 N flat versus
  0.34 N uneven force result and the agglomeration limit, which is a printable-feature
  floor for the template. Also touches blk_tree_frog_hexagonal_toe_pad_cells and the
  class (e) sponge-holding problem: here the pad itself is the liquid-bearing medium,
  so a printed permeable TPU lattice face could double as the wipe medium. TEST CONDITIONS
  not listed as parameters: slide speeds of 20 and 40 mm/s, useful for the trial protocol.
  PRINT SCALE: no source gives its sample dimensions, so 25 to 60 mm is my choice
  for a fingertip pad; the 0.125 to 0.5 mm channel pitch is deliberately scaled up
  to 1 to 2 mm for FDM. DOUBT: the capillary-bridge shear depends on a liquid film
  of the order of the structure height, so a coarse printed copy will sit in a different
  regime; a coupon run is needed before this is believed. DOUBT: the second reference
  is the same decision-letter DOI flagged on the squeeze-film card and may not resolve.
  FDM EVIDENCE: none; the only build is femtosecond-laser grooving of a sponge, which
  is not FDM, so this card is parked under the class (b) rule even though a TPU lattice
  version is easy to imagine. No embedded instructions found; only abstracts were
  available for this seed.'
provenance:
  query: tree frog toe pad hexagonal channels friction wet surface
  seed: g011
  source: s2
  worker: g011
  batch: 3
---

# Liquid-releasing sponge capillary shear pad

Organism: Zhangixalus arboreus (arboreal tree frog, Rhacophoridae), toe-pad surface; replicated as hexagonal channels written on a polyvinyl-alcohol sponge face.

Structure. A compliant sponge body holds water and releases it at the contacting face, whose surface is scored with a hexagonal channel grid of fine ridges. The grooves between the ridges hold and feed the liquid layer at the interface.

Function. It produces a high shear force against a wet counter-surface with no glue, suction or mucus chemistry, and holds that force on uneven surfaces. In the frog it is the grip that lets the pad hold and drag on wet, rough substrates.

Mechanism. Pressing the saturated sponge expels liquid onto the interface, and the sponge regulates the thickness of the liquid layer between structure and object. When the liquid present is small, surface tension breaks the layer into many microcapillary bridges whose resistance to sliding is what carries the shear force, together with solid contact of the ridge tops. Measured maximum shear force was 0.22 N against a flat surface and 0.34 N against an uneven one at 300 to 500 µm of press, so the soft structured face gained on roughness, and the shear force fell once the structure was made too fine because the microstructures agglomerated.

Scale: organism 0.125 to 0.5 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- hexagonal channels of 500, 375, 250, 188 and 125 µm per side written into the face of a purchased PVA sponge by femtosecond laser grooving, i.e. laser machining of a foam rather than an additive process, Shiratori et al. 2023

References:
- Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond laser processing of PVA sponge (2023), doi:10.1063/5.0160377
- Decision letter for "Numerical investigation of squeeze film lubrication on bioinspired hexagonal patterned surface" (2021), doi:10.1108/ilt-07-2021-0247/v3/decision1

Notes. OVERLAP: this is the mechanism of blk_mucus_channel_fluid_reservoir_pad (that brick already names Litoria caerulea and Zhangixalus arboreus for its artificial replica), so the curator should treat it as a merge; it adds the fabricated geometry list (500/375/250/188/125 µm), the press and slide conditions, the 0.22 N flat versus 0.34 N uneven force result and the agglomeration limit, which is a printable-feature floor for the template. Also touches blk_tree_frog_hexagonal_toe_pad_cells and the class (e) sponge-holding problem: here the pad itself is the liquid-bearing medium, so a printed permeable TPU lattice face could double as the wipe medium. TEST CONDITIONS not listed as parameters: slide speeds of 20 and 40 mm/s, useful for the trial protocol. PRINT SCALE: no source gives its sample dimensions, so 25 to 60 mm is my choice for a fingertip pad; the 0.125 to 0.5 mm channel pitch is deliberately scaled up to 1 to 2 mm for FDM. DOUBT: the capillary-bridge shear depends on a liquid film of the order of the structure height, so a coarse printed copy will sit in a different regime; a coupon run is needed before this is believed. DOUBT: the second reference is the same decision-letter DOI flagged on the squeeze-film card and may not resolve. FDM EVIDENCE: none; the only build is femtosecond-laser grooving of a sponge, which is not FDM, so this card is parked under the class (b) rule even though a TPU lattice version is easy to imagine. No embedded instructions found; only abstracts were available for this seed.
