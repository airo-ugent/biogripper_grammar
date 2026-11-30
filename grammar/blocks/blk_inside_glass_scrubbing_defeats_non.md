---
id: blk_inside_glass_scrubbing_defeats_non
name: Inside-glass scrubbing defeats non-enveloped virus
organism: none; hand-held drinking-glass interior scrubbing device
structure: A manual scrubbing device applied to the inner surface of artificially
  contaminated drinking glasses; the abstract reports the cleaning outcome and the
  rinsing procedure, not the geometry of the tool.
function: It removed all three tested viruses from glass - HSV-1, HAV and MNV titers
  dropped by 4.4 ± 0.1 to 5.3 ± 0.0 log10 PFU - where the detergents alone inactivated
  only the enveloped virus.
mechanism: 'Mechanical shear on the surface plus surfactant chemistry: HAV and MNV
  titers were not significantly affected by 60 s in detergent at up to 43 °C, so for
  non-enveloped viruses the physical scrubbing action, not the chemistry, is what
  detaches and removes them.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: contact_time_s
  min: 60
  max: 60
  unit: s
  note: detergent incubation time in the companion chemistry test, not the scrub stroke
- name: detergent_temperature_c
  min: null
  max: 43
  unit: degC
  note: up to 43 °C in the incubation test; scrub temperature not stated
- name: log_reduction_pfu
  min: 4.4
  max: 5.3
  unit: log10 PFU
  note: measured removal from glass by manual scrubbing (± 0.1 on the lower bound)
references:
- doi: 10.1016/j.fm.2023.104404
  arxiv: null
  title: Household dishwashing detergents efficiently inactivate HSV-1, but not the
    non-enveloped viruses HAV and MNV, while all viruses were removed from glass by
    manual scrubbing.
  year: 2023
  resolved: true
tags:
- scrape
- brush
- wipe
- clean
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Value is the performance target for a concave-interior cleaning brick: >4
  log10 PFU removal by mechanical action where chemistry alone fails on non-enveloped
  viruses; that is the cleaning-fraction evidence this batch asks for. Doubts: abstract
  only, tool geometry and stroke force are unknown, so ''structure'' is deliberately
  vague and this is a justification card, not a design source. Overlap: pad_bristle
  and pad_nail_scoop-type edges (tip_nail_scoop) both target getting an edge or tuft
  inside a concave vessel; this adds the inside-of-glass cleaning measurement, not
  a new structure. No print or FDM evidence, so the FDM gate is unmet. print_scale_mm
  is my proposal for a compliant plug that seats in a 60-80 mm cup mouth; bio_scale_mm
  0 because no device dimension is reported.'
provenance:
  query: dishwashing robot scrubbing
  seed: k008
  source: s2
  worker: k008
  batch: 4
---

# Inside-glass scrubbing defeats non-enveloped virus

Organism: none; hand-held drinking-glass interior scrubbing device.

Structure. A manual scrubbing device applied to the inner surface of artificially contaminated drinking glasses; the abstract reports the cleaning outcome and the rinsing procedure, not the geometry of the tool.

Function. It removed all three tested viruses from glass - HSV-1, HAV and MNV titers dropped by 4.4 ± 0.1 to 5.3 ± 0.0 log10 PFU - where the detergents alone inactivated only the enveloped virus.

Mechanism. Mechanical shear on the surface plus surfactant chemistry: HAV and MNV titers were not significantly affected by 60 s in detergent at up to 43 °C, so for non-enveloped viruses the physical scrubbing action, not the chemistry, is what detaches and removes them.

Scale: organism 0 to 0 mm; proposed brick 40 to 80 mm.

References:
- Household dishwashing detergents efficiently inactivate HSV-1, but not the non-enveloped viruses HAV and MNV, while all viruses were removed from glass by manual scrubbing. (2023), doi:10.1016/j.fm.2023.104404

Notes. Value is the performance target for a concave-interior cleaning brick: >4 log10 PFU removal by mechanical action where chemistry alone fails on non-enveloped viruses; that is the cleaning-fraction evidence this batch asks for. Doubts: abstract only, tool geometry and stroke force are unknown, so 'structure' is deliberately vague and this is a justification card, not a design source. Overlap: pad_bristle and pad_nail_scoop-type edges (tip_nail_scoop) both target getting an edge or tuft inside a concave vessel; this adds the inside-of-glass cleaning measurement, not a new structure. No print or FDM evidence, so the FDM gate is unmet. print_scale_mm is my proposal for a compliant plug that seats in a 60-80 mm cup mouth; bio_scale_mm 0 because no device dimension is reported.
