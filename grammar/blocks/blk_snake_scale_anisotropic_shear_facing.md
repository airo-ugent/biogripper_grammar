---
id: blk_snake_scale_anisotropic_shear_facing
name: Snake-scale anisotropic shear facing
organism: Snakes (Serpentes), skin along the underside of the body (ventral scale
  surfaces); no species named in the abstract
structure: Rigid interface faces machined or moulded with the oriented scale-like
  asperity profile taken from snake belly skin, three different profiles in the study,
  presented against a granular counterface (sand) instead of a smooth one.
function: 'It shows what an oriented scale texture does at a soil-structure interface:
  the resistance to shearing and the amount the soil pack dilates both depend strongly
  on which way the interface is driven, where an ordinary symmetric surface profile
  would respond the same in both directions.'
mechanism: Driven against the rake, the asperities plough and interlock with the grains
  and force the sand to dilate, mobilising high shear resistance; driven with the
  rake they ride over the grains and the pack densifies instead, so far less shear
  is mobilised. The anisotropy is therefore a coupling between asperity orientation
  and the volumetric response of the debris layer, not just a surface-roughness effect.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: asperity_pitch_mm
  min: 2
  max: 10
  unit: mm
  note: spacing of the scale-like ridges against a granular counterface; proposal,
    grain-scale engagement needs ridges coarser than the debris
- name: asperity_height_mm
  min: 1
  max: 6
  unit: mm
  note: proposal; deeper relief to interlock with grains than a smooth-surface tread
    needs
- name: asperity_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: 'the controlled variable: the three bio-inspired profiles differ in orientation
    and profile shape, values not in the abstract'
- name: shear_direction
  min: null
  max: null
  unit: null
  note: forward vs backward relative to the rake; mobilised shear resistance and volumetric
    change both flip with it
- name: normal_pressure_kpa
  min: null
  max: null
  unit: kPa
  note: interface shear box parameter; values not reported in the abstract
references:
- doi: 10.1051/e3sconf/20199213008
  arxiv: null
  title: Strength anisotropy at soil-structure interfaces with snake skin inspired
    structural surfaces
  year: 2019
  resolved: true
tags:
- scrape
- clean
- lock
- brush
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Relevant to pad_scales and pad_tread but adds the one thing the library has
  no evidence for: directional behaviour against GRANULAR debris rather than a smooth
  counterface, which is the condition inside a corner or gap full of grit. Neither
  print-evidence list is filled - the abstract does not say how the three surfaces
  were made (so no process claim) and the reported outcomes are qualitative: all three
  snake-skin-inspired surfaces showed significant anisotropy in mobilised shear resistance
  and in the corresponding volumetric changes, with no numbers in the abstract and
  no shear forces, friction coefficients or adhesion pressures to record. bio_scale_mm
  [10, 60] mm and print_scale_mm [25, 60] mm are estimates; the print size is a wedge-tip
  or scraper facing that carries several ridge periods at the proposed 2-10 mm pitch.
  Worth pairing with a real interface-shear test on a printed sample before any template
  value is trusted.'
provenance:
  query: snake scale skin 3D printed
  seed: c012
  source: openalex
  worker: c012
  batch: 4
---

# Snake-scale anisotropic shear facing

Organism: Snakes (Serpentes), skin along the underside of the body (ventral scale surfaces); no species named in the abstract.

Structure. Rigid interface faces machined or moulded with the oriented scale-like asperity profile taken from snake belly skin, three different profiles in the study, presented against a granular counterface (sand) instead of a smooth one.

Function. It shows what an oriented scale texture does at a soil-structure interface: the resistance to shearing and the amount the soil pack dilates both depend strongly on which way the interface is driven, where an ordinary symmetric surface profile would respond the same in both directions.

Mechanism. Driven against the rake, the asperities plough and interlock with the grains and force the sand to dilate, mobilising high shear resistance; driven with the rake they ride over the grains and the pack densifies instead, so far less shear is mobilised. The anisotropy is therefore a coupling between asperity orientation and the volumetric response of the debris layer, not just a surface-roughness effect.

Scale: organism 10 to 60 mm; proposed brick 25 to 60 mm.

References:
- Strength anisotropy at soil-structure interfaces with snake skin inspired structural surfaces (2019), doi:10.1051/e3sconf/20199213008

Notes. Relevant to pad_scales and pad_tread but adds the one thing the library has no evidence for: directional behaviour against GRANULAR debris rather than a smooth counterface, which is the condition inside a corner or gap full of grit. Neither print-evidence list is filled - the abstract does not say how the three surfaces were made (so no process claim) and the reported outcomes are qualitative: all three snake-skin-inspired surfaces showed significant anisotropy in mobilised shear resistance and in the corresponding volumetric changes, with no numbers in the abstract and no shear forces, friction coefficients or adhesion pressures to record. bio_scale_mm [10, 60] mm and print_scale_mm [25, 60] mm are estimates; the print size is a wedge-tip or scraper facing that carries several ridge periods at the proposed 2-10 mm pitch. Worth pairing with a real interface-shear test on a printed sample before any template value is trusted.
