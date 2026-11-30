---
id: blk_hybrid_leaf_and_pivot_flexure_rcc_body
name: Hybrid leaf-and-pivot flexure RCC body
organism: None - engineered monolithic flexure body mixing translational and revolute
  flexure hinges (no organism in this seed)
structure: One compliant body, shaped by topology optimization, in which leaf-type
  translational flexure hinges and pivot-type revolute flexure hinges sit in the same
  load path between an input flange and an output flange.
function: It absorbs larger angular as well as parallel errors than a plain pad ring
  while keeping the transmitted contact force low, so an insertion or a scraping stroke
  that arrives misaligned still seats gently.
mechanism: Lateral error is taken by low-energy bending of the leaf hinges; angular
  error is taken by the pivoting hinges, so the tip rotates about the remote center
  instead of forcing the axial path to stretch. Combining the two hinge types in one
  optimized layout widens the compensation range and lowers peak contact force.
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Compliant part of the prototype manufactured through 3D printing, process and material
  not stated - Liu & Hung 2025
actuation:
- passive
parameters:
- name: Translational error absorbed
  min: 1
  max: 4
  unit: mm
  note: completed peg-in-hole with misalignment up to 4 mm (Liu & Hung 2025)
- name: Angular error absorbed
  min: 2
  max: 9
  unit: deg
  note: up to 9 degrees, the widest angular envelope in this seed's hits
- name: Body diameter
  min: 50
  max: 90
  unit: mm
  note: no dimension in the abstract; transferred from the 80 mm three-bar RCC body
    of Kim 2021
- name: Leaf (translational) hinge web thickness
  min: null
  max: null
  unit: mm
  note: not reported; at this scale a PETG leaf needs thin walls, a TPU leaf trades
    travel for creep
- name: Pivot (revolute) hinge notch radius
  min: null
  max: null
  unit: mm
  note: not reported; the topology result sets it, and it is the parameter a printed
    template would sweep
references:
- doi: 10.1115/1.4068756
  arxiv: null
  title: Topology Optimization of a Remote Center Compliance Device for Peg-in-Hole
    Assembly Operations
  year: 2025
  resolved: true
- doi: 10.1109/access.2021.3066280
  arxiv: null
  title: Displacement Sensor Integrated Into a Remote Center Compliance Device for
    a Robotic Assembly
  year: 2021
  resolved: true
tags:
- conform
- wipe
- scrape
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Strong overlap: this is almost certainly the same paper behind the verified
  blk_mixed_translational_revolute_flexure_rcc (seed s146 stated ''no organism in
  seed s146''), and both RCC papers here come from one group (Chih-Hsing Liu), so
  deduplicate at merge time and keep one card carrying both DOIs. The additions worth
  keeping are the explicit 4 mm / 9 deg envelope and that only the compliant part
  was printed, process unstated, hence an empty fdm_evidence. Only the abstract was
  available for this hit, so every hinge dimension is null rather than guessed; the
  body size is borrowed from Kim 2021 and cited. My explanation of why a leaf/pivot
  pair beats a pad ring at large tilt is compliant-mechanics interpretation of the
  abstract, not a quoted claim. Confidence is capped because a 9 deg excursion in
  a monolithic printed flexure wants PETG or nylon wall thicknesses that FDM prints
  inconsistently, and TPU at that scale stretches rather than hinges.'
provenance:
  query: remote center compliance device
  seed: rt023
  source: s2
  worker: rt023
  batch: 3
---

# Hybrid leaf-and-pivot flexure RCC body

Organism: None - engineered monolithic flexure body mixing translational and revolute flexure hinges (no organism in this seed).

Structure. One compliant body, shaped by topology optimization, in which leaf-type translational flexure hinges and pivot-type revolute flexure hinges sit in the same load path between an input flange and an output flange.

Function. It absorbs larger angular as well as parallel errors than a plain pad ring while keeping the transmitted contact force low, so an insertion or a scraping stroke that arrives misaligned still seats gently.

Mechanism. Lateral error is taken by low-energy bending of the leaf hinges; angular error is taken by the pivoting hinges, so the tip rotates about the remote center instead of forcing the axial path to stretch. Combining the two hinge types in one optimized layout widens the compensation range and lowers peak contact force.

Scale: organism 50 to 90 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- Compliant part of the prototype manufactured through 3D printing, process and material not stated - Liu & Hung 2025

References:
- Topology Optimization of a Remote Center Compliance Device for Peg-in-Hole Assembly Operations (2025), doi:10.1115/1.4068756
- Displacement Sensor Integrated Into a Remote Center Compliance Device for a Robotic Assembly (2021), doi:10.1109/access.2021.3066280

Notes. Strong overlap: this is almost certainly the same paper behind the verified blk_mixed_translational_revolute_flexure_rcc (seed s146 stated 'no organism in seed s146'), and both RCC papers here come from one group (Chih-Hsing Liu), so deduplicate at merge time and keep one card carrying both DOIs. The additions worth keeping are the explicit 4 mm / 9 deg envelope and that only the compliant part was printed, process unstated, hence an empty fdm_evidence. Only the abstract was available for this hit, so every hinge dimension is null rather than guessed; the body size is borrowed from Kim 2021 and cited. My explanation of why a leaf/pivot pair beats a pad ring at large tilt is compliant-mechanics interpretation of the abstract, not a quoted claim. Confidence is capped because a 9 deg excursion in a monolithic printed flexure wants PETG or nylon wall thicknesses that FDM prints inconsistently, and TPU at that scale stretches rather than hinges.
