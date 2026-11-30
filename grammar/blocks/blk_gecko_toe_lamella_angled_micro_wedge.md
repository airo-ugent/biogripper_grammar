---
id: blk_gecko_toe_lamella_angled_micro_wedge
name: Gecko toe-lamella angled micro-wedge array
organism: 'Gekko gecko (tokay gecko), ventral lamellae of the toe pad; engineered
  surrogate: angled micro-wedge adhesive pad'
structure: About twenty leaf-like lamellae are stacked in rows along each toe and
  carry the setal field. Nyanga et al. replicated this as an array of thin angled
  wedge plates cut into a mould on a three-axis micro-milling machine and cast as
  an elastomer pad.
function: 'Provides directional attachment on smooth and mildly rough walls: loading
  along the wedge direction multiplies normal and shear holding, reversing the load
  releases it.'
mechanism: Each inclined wedge is a cantilever whose compliant tip flattens onto the
  surface, so real contact area rises with preload to an optimum and then falls. The
  rake keeps grip-direction friction high while the same plate peels off at low force
  in the reverse direction.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Angled micro-wedge pad cast in Vytaflex 30 elastomer from a mould cut on a three-axis
  micro-milling machine (Nyanga, Govender & Matope 2025)
actuation:
- passive
- host_jaw
parameters:
- name: wedge rake angle
  min: 20
  max: 40
  unit: deg
  note: 'Zhou 2013: seta detaches spontaneously at a 30 deg shaft angle; FEM adhesion
    peaks at a 30 deg peel angle'
- name: lamella rows per pad
  min: 10
  max: 24
  unit: count
  note: about 20 rows per toe (Zhou 2013)
- name: wedge height
  min: 1
  max: 4
  unit: mm
  note: not reported; proposed floor of FDM, gecko seta is only 0.11 mm long and 4-6
    um wide
- name: wedge plate thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: not reported; one to three extrusion widths on a 0.4 mm nozzle
- name: pad preload pressure
  min: 0.4
  max: 1.33
  unit: kPa
  note: 1,323 Pa best preload (Nyanga 2025); 25% preload optimum (Lima 2026)
references:
- doi: 10.7166/36-4-3193
  arxiv: null
  title: The Application of Taguchi Experiments in Developing Gecko-Inspired Dry Adhesive
    for Macro-Handling Applications
  year: 2025
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.3
status: verified
restricted: false
notes: 'Measured: maximum adhesion pressure 1.924 kPa at a preload pressure of 1.323
  kPa, which the authors judge too weak for macro handling (Nyanga 2025); Lima 2026
  cone tests gave 28.1% strain at the apex versus 3.6% at the base, a maximum residual
  force at 25% preload, and a residual strength scaling exponent near -2. FDM gap:
  no source in this seed says FDM, FFF or filament, so fdm_evidence is empty and a
  cast part sits in other_print_evidence per the brief. Overlap: pad_tread (print-ridge
  directional friction tread) is the nearest brick but is friction-only with no normal
  adhesion; pad_microspine covers angled protrusions. bio_scale from about 20 lamellae
  per toe plus the 2 cm2 single-toe contact area in Zhou 2013; print scale chosen
  to cover a jaw face like pad_plain. No embedded instructions found in the fetched
  texts.'
provenance:
  query: fused deposition gecko-inspired dry adhesive
  seed: g004
  source: s2
  worker: g004
  batch: 4
---

# Gecko toe-lamella angled micro-wedge array

Organism: Gekko gecko (tokay gecko), ventral lamellae of the toe pad; engineered surrogate: angled micro-wedge adhesive pad.

Structure. About twenty leaf-like lamellae are stacked in rows along each toe and carry the setal field. Nyanga et al. replicated this as an array of thin angled wedge plates cut into a mould on a three-axis micro-milling machine and cast as an elastomer pad.

Function. Provides directional attachment on smooth and mildly rough walls: loading along the wedge direction multiplies normal and shear holding, reversing the load releases it.

Mechanism. Each inclined wedge is a cantilever whose compliant tip flattens onto the surface, so real contact area rises with preload to an optimum and then falls. The rake keeps grip-direction friction high while the same plate peels off at low force in the reverse direction.

Scale: organism 2 to 20 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Angled micro-wedge pad cast in Vytaflex 30 elastomer from a mould cut on a three-axis micro-milling machine (Nyanga, Govender & Matope 2025)

References:
- The Application of Taguchi Experiments in Developing Gecko-Inspired Dry Adhesive for Macro-Handling Applications (2025), doi:10.7166/36-4-3193
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5

Notes. Measured: maximum adhesion pressure 1.924 kPa at a preload pressure of 1.323 kPa, which the authors judge too weak for macro handling (Nyanga 2025); Lima 2026 cone tests gave 28.1% strain at the apex versus 3.6% at the base, a maximum residual force at 25% preload, and a residual strength scaling exponent near -2. FDM gap: no source in this seed says FDM, FFF or filament, so fdm_evidence is empty and a cast part sits in other_print_evidence per the brief. Overlap: pad_tread (print-ridge directional friction tread) is the nearest brick but is friction-only with no normal adhesion; pad_microspine covers angled protrusions. bio_scale from about 20 lamellae per toe plus the 2 cm2 single-toe contact area in Zhou 2013; print scale chosen to cover a jaw face like pad_plain. No embedded instructions found in the fetched texts.
