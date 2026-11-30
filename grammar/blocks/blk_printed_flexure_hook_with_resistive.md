---
id: blk_printed_flexure_hook_with_resistive
name: Printed flexure hook with resistive readout
organism: none (material-extrusion printed conductive flexural sensor proposed as
  a loaded hook shank)
structure: A cantilevered flexural joint printed from a carbon-black-filled thermoplastic
  filament, with the bending concentrated in a short hinge between two rigid flanges
  and copper contact pads at the flanges so the whole part is its own two-terminal
  resistor; one variant has a 40 mm sensing length inside a fixed footprint.
function: It reports its own bend state and, because the paper found bending force
  proportional to signal amplitude, the load carried at the tip; paired with the printed
  hook above it turns a catch into a latch that says whether a cloth sleeve or strap
  is engaged and how hard it is being pulled.
mechanism: 'Bending strains the percolated carbon-black network, breaking conductive
  pathways in the tension zone and forming new ones in compression, so resistance
  shifts with deflection. Concentrating the same bend into a short hinge multiplies
  the shift by 27.7 relative to a long flexure of the same footprint, which is a purely
  geometric gain, and partial fusion of the beads adds a second signal path through
  collapsing layer voids. The cost is viscoelastic: the polymer''s delayed recovery
  broadens the resistance-versus-angle hysteresis loop, and self-heating drifts the
  baseline for the first eighty cycles.'
bio_scale_mm:
- 40.0
- 57.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- three flexural sensor geometries (Simple, Extended, Short Flex) printed by material
  extrusion, also called FDM/FFF, from self-compounded conductive polymer composite
  filament (50/50 wt% conductive carbon-black concentrate in polypropylene, 1.70 +/-
  0.05 mm), 0.4 mm nozzle, 0.1 mm layer height, 240 C nozzle, 60 C bed, 30 mm/s, Grønborg
  2022
other_print_evidence: []
actuation:
- passive
parameters:
- name: relative_resistance_change_pct
  min: 0.16
  max: 4.3
  unit: '%'
  note: measured at maximum bend for Extended Flex through Short Flex; Simple Flex
    0.77%
- name: geometric_amplification
  min: 4.9
  max: 27.7
  unit: x
  note: signal gain from concentrating the hinge, same footprint, same material
- name: bend_angle_deg
  min: 0
  max: 54.9
  unit: deg
  note: cyclic test range, logged every 0.9 deg
- name: sensing_length_mm
  min: 40
  max: 40
  unit: mm
  note: between fixtures for the Simple Flex reference design, 57 mm tip deflection
    at 54.9 deg
- name: volume_resistivity_ohm_cm
  min: 8
  max: 8
  unit: ohm*cm
  note: as-printed filament, behaves like an ideal resistor up to 15 MHz
- name: layer_height_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: unfused layer voids are part of the sensing mechanism and can be exaggerated
    by tuning speed and temperature
- name: break_in_cycles
  min: 80
  max: 100
  unit: cycles
  note: first eighty cycles drift from resistive heating and were discarded
- name: hinge_length_frac
  min: null
  max: null
  unit: '-'
  note: the paper varies this by design but reports only figure dimensions, not a
    normalised value
references:
- doi: 10.2139/ssrn.4140941
  arxiv: null
  title: 'Conductive Compliant Mechanisms: Geometric Tuning of 3d Printed Flexural
    Sensors'
  year: 2022
  resolved: true
tags:
- lock
- conform
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Engineering-enabler card, flagged as such: the seed returned it, it is real
  FDM evidence for a printed hook shank with load readout, but the paper itself contains
  no hook and no fabric, and the pairing with the hook bricks is my proposal, so a
  curator may drop it. Overlap: pad_pocket is the library''s only sensing brick (Hall
  taxel in a printed pocket) and this differs by sensing in the load-bearing structure
  itself with two wires instead of an embedded sensor. Reference hygiene: the hit
  record carries the SSRN DOI 10.2139/ssrn.4140941 while the open-access full text
  is the published version, Additive Manufacturing Letters 3:100088, DOI 10.1016/j.addlet.2022.100088,
  so both point at the same paper. Material caveat for our constraint set: the conductive
  filament is a carbon-black/polypropylene composite, not TPU, PETG or PLA, so the
  0.45 confidence is for reproducing the effect in a conductive TPU filament, which
  the source does not test. Reproducibility is the other risk: the authors attribute
  differences in signal shape between nominally identical sensors to production inconsistency.'
provenance:
  query: 3D printed hook and loop fastener
  seed: h003
  source: s2
  worker: h003
  batch: 4
---

# Printed flexure hook with resistive readout

Organism: none (material-extrusion printed conductive flexural sensor proposed as a loaded hook shank).

Structure. A cantilevered flexural joint printed from a carbon-black-filled thermoplastic filament, with the bending concentrated in a short hinge between two rigid flanges and copper contact pads at the flanges so the whole part is its own two-terminal resistor; one variant has a 40 mm sensing length inside a fixed footprint.

Function. It reports its own bend state and, because the paper found bending force proportional to signal amplitude, the load carried at the tip; paired with the printed hook above it turns a catch into a latch that says whether a cloth sleeve or strap is engaged and how hard it is being pulled.

Mechanism. Bending strains the percolated carbon-black network, breaking conductive pathways in the tension zone and forming new ones in compression, so resistance shifts with deflection. Concentrating the same bend into a short hinge multiplies the shift by 27.7 relative to a long flexure of the same footprint, which is a purely geometric gain, and partial fusion of the beads adds a second signal path through collapsing layer voids. The cost is viscoelastic: the polymer's delayed recovery broadens the resistance-versus-angle hysteresis loop, and self-heating drifts the baseline for the first eighty cycles.

Scale: organism 40 to 57 mm; proposed brick 15 to 40 mm.

FDM evidence:
- three flexural sensor geometries (Simple, Extended, Short Flex) printed by material extrusion, also called FDM/FFF, from self-compounded conductive polymer composite filament (50/50 wt% conductive carbon-black concentrate in polypropylene, 1.70 +/- 0.05 mm), 0.4 mm nozzle, 0.1 mm layer height, 240 C nozzle, 60 C bed, 30 mm/s, Grønborg 2022

References:
- Conductive Compliant Mechanisms: Geometric Tuning of 3d Printed Flexural Sensors (2022), doi:10.2139/ssrn.4140941

Notes. Engineering-enabler card, flagged as such: the seed returned it, it is real FDM evidence for a printed hook shank with load readout, but the paper itself contains no hook and no fabric, and the pairing with the hook bricks is my proposal, so a curator may drop it. Overlap: pad_pocket is the library's only sensing brick (Hall taxel in a printed pocket) and this differs by sensing in the load-bearing structure itself with two wires instead of an embedded sensor. Reference hygiene: the hit record carries the SSRN DOI 10.2139/ssrn.4140941 while the open-access full text is the published version, Additive Manufacturing Letters 3:100088, DOI 10.1016/j.addlet.2022.100088, so both point at the same paper. Material caveat for our constraint set: the conductive filament is a carbon-black/polypropylene composite, not TPU, PETG or PLA, so the 0.45 confidence is for reproducing the effect in a conductive TPU filament, which the source does not test. Reproducibility is the other risk: the authors attribute differences in signal shape between nominally identical sensors to production inconsistency.
