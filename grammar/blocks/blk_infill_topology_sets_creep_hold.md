---
id: blk_infill_topology_sets_creep_hold
name: Infill topology sets creep hold
organism: none (FFF infill architectures compared as design rules)
structure: 'The internal raster lattice of a printed polymer element, drawn from eight
  slicer patterns: line, grid, honeycomb, triangular, gyroid, Hilbert-curve, concentric
  and random, all at about 30 percent nominal relative density.'
function: Chooses how stiff and strong a printed compliant element is and how much
  of its clamping stress survives hours of held deflection, which is what decides
  whether a wiping pad keeps its contact force.
mechanism: Patterns with continuous mutually braced load paths spread stress evenly
  and transfer load through more of the raster, so honeycomb and grid gave up to 25
  percent higher elastic modulus and yield strength than line and triangular, and
  also kept higher residual stress after two hours of relaxation. Micro-CT of the
  as-printed volume plus finite-element models showed the ranking comes from load-transfer
  pathways and not from the nominal density, and the simulated curves reproduced the
  measured ones.
bio_scale_mm:
- 13.0
- 165.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence:
- ASTM D638 Type I tensile and ASTM E328 stress-relaxation coupons with eight infill
  patterns at 30 % (and 60 %) relative density, printed flat in PETG and TPU (plus
  PLA and ABS) on a Prusa i3 MK3S+ from 1.75 mm filament, Sun 2025
- the same eight infill architectures in PEEK on a Creatbot F160 fused-filament printer,
  Sun 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: infill pattern
  min: null
  max: null
  unit: categorical
  note: line, grid, honeycomb, triangular, gyroid, Hilbert-curve, concentric, random;
    honeycomb and grid are the best of the eight
- name: infill relative density
  min: 30
  max: 60
  unit: '%'
  note: the densities the study printed, 30 % for all patterns and 60 % for the comparison
    materials
- name: modulus gain of best over line
  min: 0
  max: 25
  unit: '%'
  note: 'reported: up to 25 % increase in elastic modulus and yield strength'
- name: hold time measured
  min: 2
  max: 2
  unit: h
  note: 'reported: residual stress compared after 2 h of relaxation'
- name: coupon print orientation
  min: 0
  max: 0
  unit: deg
  note: all samples printed flat, largest face on the bed
- name: test crosshead speed
  min: 5
  max: 5
  unit: mm/min
  note: reported loading rate of the tensile and relaxation tests
- name: element size
  min: 20
  max: 120
  unit: mm
  note: proposed pad or segment envelope for a cobot gripper
references:
- doi: 10.1016/j.jmrt.2025.10.170
  arxiv: null
  title: Effect of infill pattern on the mechanical properties and stress relaxation
    behavior of 3D printed PEEK
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
- wipe
confidence: 0.9
status: rejected
restricted: false
notes: 'The seed''s only hard TPU/PETG fused-filament evidence with named printers,
  materials, filament diameter and test standards, which is exactly gap 5 of brief-02
  (PETG and TPU proven, not only PLA); the polymer coupons are reference material
  for the study, whose subject is PEEK, so the honeycomb-over-line ranking is demonstrated
  quantitatively on PEEK and the paper states PETG and TPU were printed at the same
  patterns for comparison. bio_scale_mm 13-165 mm is the nominal ASTM D638 Type I
  coupon geometry the paper names, not a figure printed in the supplied text, and
  there is no organism. No absolute moduli or residual-stress values are in the captured
  20k characters, only the 25 % and 2 h statements, so a template should treat the
  ranking as qualitative until the tables are read. Overlap: blk_heel_pad_compartmented_lattice
  and pad_plain use a lattice core for compliance but name no pattern-to-creep rule;
  this card is a material and process rule that any pad or segment brick can inherit
  rather than a new mechanism, so it may belong in the library as a shared parameter
  note.'
provenance:
  query: 3D printed bistable beam snap-through PETG
  seed: t019
  source: openalex
  worker: t019
  batch: 2
---

# Infill topology sets creep hold

Organism: none (FFF infill architectures compared as design rules).

Structure. The internal raster lattice of a printed polymer element, drawn from eight slicer patterns: line, grid, honeycomb, triangular, gyroid, Hilbert-curve, concentric and random, all at about 30 percent nominal relative density.

Function. Chooses how stiff and strong a printed compliant element is and how much of its clamping stress survives hours of held deflection, which is what decides whether a wiping pad keeps its contact force.

Mechanism. Patterns with continuous mutually braced load paths spread stress evenly and transfer load through more of the raster, so honeycomb and grid gave up to 25 percent higher elastic modulus and yield strength than line and triangular, and also kept higher residual stress after two hours of relaxation. Micro-CT of the as-printed volume plus finite-element models showed the ranking comes from load-transfer pathways and not from the nominal density, and the simulated curves reproduced the measured ones.

Scale: organism 13 to 165 mm; proposed brick 20 to 120 mm.

FDM evidence:
- ASTM D638 Type I tensile and ASTM E328 stress-relaxation coupons with eight infill patterns at 30 % (and 60 %) relative density, printed flat in PETG and TPU (plus PLA and ABS) on a Prusa i3 MK3S+ from 1.75 mm filament, Sun 2025
- the same eight infill architectures in PEEK on a Creatbot F160 fused-filament printer, Sun 2025

References:
- Effect of infill pattern on the mechanical properties and stress relaxation behavior of 3D printed PEEK (2025), doi:10.1016/j.jmrt.2025.10.170

Notes. The seed's only hard TPU/PETG fused-filament evidence with named printers, materials, filament diameter and test standards, which is exactly gap 5 of brief-02 (PETG and TPU proven, not only PLA); the polymer coupons are reference material for the study, whose subject is PEEK, so the honeycomb-over-line ranking is demonstrated quantitatively on PEEK and the paper states PETG and TPU were printed at the same patterns for comparison. bio_scale_mm 13-165 mm is the nominal ASTM D638 Type I coupon geometry the paper names, not a figure printed in the supplied text, and there is no organism. No absolute moduli or residual-stress values are in the captured 20k characters, only the 25 % and 2 h statements, so a template should treat the ranking as qualitative until the tables are read. Overlap: blk_heel_pad_compartmented_lattice and pad_plain use a lattice core for compliance but name no pattern-to-creep rule; this card is a material and process rule that any pad or segment brick can inherit rather than a new mechanism, so it may belong in the library as a shared parameter note.
