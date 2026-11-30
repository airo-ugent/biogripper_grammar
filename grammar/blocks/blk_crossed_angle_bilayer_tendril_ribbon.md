---
id: blk_crossed_angle_bilayer_tendril_ribbon
name: Crossed-angle bilayer tendril ribbon
organism: Cucumis sativus (cucumber, Cucurbitaceae), tendril showing bending and chiral
  twisting distortions
structure: Two anisotropic layers bonded at a crossed angle of +45 or -45 deg, each
  contracting along its own alignment direction, cut into ribbons about 20 by 2 by
  0.2 mm.
function: One element gives the tendril's two motions - it bends toward one stimulus
  or helically curls, left- or right-handed, under another - and returns reversibly.
mechanism: Bending comes from a through-thickness gradient of contraction in the activated
  layer. The twist comes from the mismatch between the two layers' shrinkage directions,
  and the sign of the crossing angle decides the handedness of the helix; a printed
  version has to get its contraction gradient from strain stored during extrusion
  and released on heating, as in the polymer-on-paper blank.
bio_scale_mm:
- 1.0
- 60.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Dual-layer liquid-crystal-elastomer ribbons (about 20 x 2 x 0.2 mm) cast from toluene
  solutions into PTFE rectangular moulds 2.0 x 2.0 x 1.5 cm, partially crosslinked
  at 60 degC for 4 h, uniaxially stretched to 140-160 % of original length, then fully
  crosslinked at 60 degC for 72 h, Wang 2016 (no printing)
actuation:
- other
- passive
parameters:
- name: crossing_angle_deg
  min: -45
  max: 45
  unit: deg
  note: +45 or -45 deg between the two layers flips right- versus left-handed helix;
    the FDM analogue is the raster direction of each printed layer
- name: layer_thickness_mm
  min: 0.2
  max: 1.2
  unit: mm
  note: 0.2 mm total in Wang 2016; a printed two-layer skin needs about 0.4 mm minimum
- name: ribbon_width_mm
  min: 2
  max: 10
  unit: mm
  note: 0.2 cm in Wang 2016
- name: ribbon_length_mm
  min: 20
  max: 100
  unit: mm
  note: 2.0 cm in Wang 2016; upper bound set by a cobot fingertip brick
- name: imposed_prestrain_pct
  min: 40
  max: 60
  unit: '%'
  note: layers stretched to 140-160 % of original length before bonding (Wang 2016)
- name: activation_temperature_C
  min: 57
  max: 67.5
  unit: degC
  note: layer clearing points 57 and 67 degC; NIR-driven surface temperature reached
    65.5-67.5 degC (Wang 2016)
- name: response_time_s
  min: 8
  max: 720
  unit: s
  note: 8 s to curl into a helix under near-infrared, about 12 min to full bending
    under 365 nm ultraviolet
- name: glass_transition_C
  min: -10
  max: -10
  unit: degC
  note: bilayer Tg about -10 degC with a nematic-to-isotropic transition near 65 degC,
    so the ribbon is soft at room temperature
references:
- doi: 10.1038/ncomms13981
  arxiv: null
  title: A plant tendril mimic soft actuator with phototunable bending and chiral
    twisting motion modes
  year: 2016
  resolved: true
- doi: 10.1021/acsami.7b18079
  arxiv: null
  title: 'Soft Tendril-Inspired Grippers: Shape Morphing of Programmable Polymer–Paper
    Bilayer Composites'
  year: 2018
  resolved: true
tags:
- wrap
- conform
- grasp
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'MEASURED VALUES (Wang 2016, full text read): ribbons ca. 2.0 cm long x 0.2
  cm wide x 0.2 mm thick; crossed angle 45 deg or -45 deg; Tg about -10 degC, nematic-to-isotropic
  transition about 65 degC, clearing points of the two layers 57 degC and 67 degC;
  UV 365 nm gives bending with no motion for the first 1.5 min, a roughly linear next
  5.5 min, full deformation in about 12 min; NIR 808 +/- 3 nm at 8 W gives helical
  curling in 8 s and a surface temperature of about 65.5-67.5 degC; recovery by visible
  light (18.6 W xenon lamp) or heat; stretch 140-160 % of original length; chromophore
  length change 10 to 5.6 A (molecular, not a brick parameter). No source printed
  this mechanism by FDM; the only filament-extrusion precedent in this seed is Wang
  2018, which is card 1''s build, so I left fdm_evidence empty here rather than double-count
  it. Overlap: no library brick selects bend versus twist by a layer crossing angle
  - flexure and return_strip are passive hinges. bio_scale_mm [1, 60]: the source
  photographs a cucumber tendril but reports no size, so I used the order of cucurbit/vitaceous
  coil diameters measured elsewhere in this seed (16.1-20.4 mm, Saito 2022) and the
  ~1 mm tendril diameter (Must 2019). Doubt: light-switchable contraction is not reproducible
  in plain TPU/PETG/PLA - only the programmed helix and its handedness are - so keep
  this card for the crossing-angle and prestrain parameters, not as a standalone brick.'
provenance:
  query: 3D printed tendril
  seed: c001
  source: openalex
  worker: c001
  batch: 4
---

# Crossed-angle bilayer tendril ribbon

Organism: Cucumis sativus (cucumber, Cucurbitaceae), tendril showing bending and chiral twisting distortions.

Structure. Two anisotropic layers bonded at a crossed angle of +45 or -45 deg, each contracting along its own alignment direction, cut into ribbons about 20 by 2 by 0.2 mm.

Function. One element gives the tendril's two motions - it bends toward one stimulus or helically curls, left- or right-handed, under another - and returns reversibly.

Mechanism. Bending comes from a through-thickness gradient of contraction in the activated layer. The twist comes from the mismatch between the two layers' shrinkage directions, and the sign of the crossing angle decides the handedness of the helix; a printed version has to get its contraction gradient from strain stored during extrusion and released on heating, as in the polymer-on-paper blank.

Scale: organism 1 to 60 mm; proposed brick 20 to 100 mm.

Other print evidence (not FDM):
- Dual-layer liquid-crystal-elastomer ribbons (about 20 x 2 x 0.2 mm) cast from toluene solutions into PTFE rectangular moulds 2.0 x 2.0 x 1.5 cm, partially crosslinked at 60 degC for 4 h, uniaxially stretched to 140-160 % of original length, then fully crosslinked at 60 degC for 72 h, Wang 2016 (no printing)

References:
- A plant tendril mimic soft actuator with phototunable bending and chiral twisting motion modes (2016), doi:10.1038/ncomms13981
- Soft Tendril-Inspired Grippers: Shape Morphing of Programmable Polymer–Paper Bilayer Composites (2018), doi:10.1021/acsami.7b18079

Notes. MEASURED VALUES (Wang 2016, full text read): ribbons ca. 2.0 cm long x 0.2 cm wide x 0.2 mm thick; crossed angle 45 deg or -45 deg; Tg about -10 degC, nematic-to-isotropic transition about 65 degC, clearing points of the two layers 57 degC and 67 degC; UV 365 nm gives bending with no motion for the first 1.5 min, a roughly linear next 5.5 min, full deformation in about 12 min; NIR 808 +/- 3 nm at 8 W gives helical curling in 8 s and a surface temperature of about 65.5-67.5 degC; recovery by visible light (18.6 W xenon lamp) or heat; stretch 140-160 % of original length; chromophore length change 10 to 5.6 A (molecular, not a brick parameter). No source printed this mechanism by FDM; the only filament-extrusion precedent in this seed is Wang 2018, which is card 1's build, so I left fdm_evidence empty here rather than double-count it. Overlap: no library brick selects bend versus twist by a layer crossing angle - flexure and return_strip are passive hinges. bio_scale_mm [1, 60]: the source photographs a cucumber tendril but reports no size, so I used the order of cucurbit/vitaceous coil diameters measured elsewhere in this seed (16.1-20.4 mm, Saito 2022) and the ~1 mm tendril diameter (Must 2019). Doubt: light-switchable contraction is not reproducible in plain TPU/PETG/PLA - only the programmed helix and its handedness are - so keep this card for the crossing-angle and prestrain parameters, not as a standalone brick.
