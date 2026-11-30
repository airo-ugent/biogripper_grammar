---
id: blk_double_hook_soft_hard_printed_interface
name: Double-hook soft-hard printed interface
organism: 'none (engineered soft-hard interface; device part: 2.5D polylactide hook
  grid keyed into a printed hydrogel layer)'
structure: An array of interlocking cells printed in rigid polylactide in two 2.5D
  shapes - anti-trapezoidal (AT) and double-hook (DH) - with a very soft hydrogel
  phase deposited around them so the gel flows between the cells. The hooked geometry
  is the only thing joining the soft layer to the hard body; flat, inset and 90-degree
  interfaces were the baselines.
function: Keeps an extremely soft layer attached to a hard body under tension despite
  the two having almost nothing in common mechanically - the same problem as holding
  a soft wiping skin on a rigid printed fingertip with no primer or adhesive. The
  geometries were chosen with computational analysis and then validated, performing
  close to prediction.
mechanism: Pull-out loads put the soft phase into bearing against the cell shoulders,
  so separating the two requires the soft material to yield or tear around a cell
  rather than slide off a plane. The DH cells are deeper and doubly shouldered, and
  they beat the AT cells by 190% in maximum force and 340% in fracture toughness,
  and the flat, inset and 90-degree controls by 500-990% and 350-1200% respectively.
  Finite-element analysis, uniaxial tension and digital image correlation were used
  to find which parameters dominate, so the strength is a designable geometric quantity
  rather than a bond-line property.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Anti-trapezoidal and double-hook interlock geometries in polylactide (PLA) printed
  by fused deposition modelling within a hybrid hydrogel/PLA interface, Kunkels 2025
other_print_evidence:
- Hydrogel soft phase deposited by pneumatic extrusion in the same hybrid build (not
  a filament process), Kunkels 2025
actuation:
- passive
parameters:
- name: interlock_geometry
  min: null
  max: null
  unit: '-'
  note: anti-trapezoidal (AT) vs double-hook (DH); DH is the stronger of the two
- name: control_interface
  min: null
  max: null
  unit: '-'
  note: flat, inset and 90-degree interfaces were the baselines that the hooks beat
- name: hook_cell_pitch
  min: 1.5
  max: 8
  unit: mm
  note: my proposal; cell size is not in the abstract (abstract-only hit, no text
    file)
- name: hook_penetration_depth
  min: 0.8
  max: 5
  unit: mm
  note: my proposal; not reported in the abstract
- name: hook_shoulder_undercut
  min: 30
  max: 90
  unit: deg
  note: my proposal; AT vs DH differ mainly in shoulder/undercut shape
- name: printed_wall_line_width
  min: 0.4
  max: 0.6
  unit: mm
  note: my proposal for a 0.4 mm nozzle on the hard PLA/PETG phase
- name: interface_area_fraction
  min: 0.3
  max: 1
  unit: fraction
  note: proportion of the pad face covered by cells; not reported by the source
references:
- doi: 10.1002/admt.202401081
  arxiv: null
  title: High‐Performance 3D Printed Mechanically Interlocked Soft–Hard Interfaces
    of Hydrogels and Polylactide
  year: 2025
  resolved: true
tags:
- lock
- adhere
- conform
- clean
confidence: 0.85
status: merged
restricted: false
notes: 'Measured values reported (all relative, no absolute N or kPa in the abstract):
  DH vs AT = +190% maximum force F_max and +340% fracture toughness W; DH vs flat/inset/90-degree
  controls = +500-990% F_max and +350-1200% W. Characterised by FEA, uniaxial tensile
  tests and digital image correlation. This hit has no text_file, so everything above
  is from the abstract and the geometric parameter ranges are my proposals, flagged
  as such. print_scale_mm is my proposal for a 20-60 mm fingertip pad interface, inside
  the 5-150 mm brick window; bio_scale_mm is the engineered interface patch, not an
  organism. Overlap: same build idea as pad_core (blk_printed_tpu_pad_over_pla_jaw)
  and pad_plain (printed foam-TPU pad with taped friction skin) - the contribution
  here is a measured strength multiplier for hook vs trapezoid anchoring, which turns
  ''how do I keep a soft TPU wipe skin on a rigid PLA/PETG tip without glue'' into
  a geometry choice. Doubt: their soft phase is hydrogel, not TPU, and no hook peel
  or shear force on fabric or foam is reported; a printed TPU skin would also have
  to survive co-printing with the PLA hard phase.'
provenance:
  query: mechanical interlocking 3D printed hooks
  seed: h017
  source: openalex
  worker: h017
  batch: 4
---

# Double-hook soft-hard printed interface

Organism: none (engineered soft-hard interface; device part: 2.5D polylactide hook grid keyed into a printed hydrogel layer).

Structure. An array of interlocking cells printed in rigid polylactide in two 2.5D shapes - anti-trapezoidal (AT) and double-hook (DH) - with a very soft hydrogel phase deposited around them so the gel flows between the cells. The hooked geometry is the only thing joining the soft layer to the hard body; flat, inset and 90-degree interfaces were the baselines.

Function. Keeps an extremely soft layer attached to a hard body under tension despite the two having almost nothing in common mechanically - the same problem as holding a soft wiping skin on a rigid printed fingertip with no primer or adhesive. The geometries were chosen with computational analysis and then validated, performing close to prediction.

Mechanism. Pull-out loads put the soft phase into bearing against the cell shoulders, so separating the two requires the soft material to yield or tear around a cell rather than slide off a plane. The DH cells are deeper and doubly shouldered, and they beat the AT cells by 190% in maximum force and 340% in fracture toughness, and the flat, inset and 90-degree controls by 500-990% and 350-1200% respectively. Finite-element analysis, uniaxial tension and digital image correlation were used to find which parameters dominate, so the strength is a designable geometric quantity rather than a bond-line property.

Scale: organism 5 to 60 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Anti-trapezoidal and double-hook interlock geometries in polylactide (PLA) printed by fused deposition modelling within a hybrid hydrogel/PLA interface, Kunkels 2025

Other print evidence (not FDM):
- Hydrogel soft phase deposited by pneumatic extrusion in the same hybrid build (not a filament process), Kunkels 2025

References:
- High‐Performance 3D Printed Mechanically Interlocked Soft–Hard Interfaces of Hydrogels and Polylactide (2025), doi:10.1002/admt.202401081

Notes. Measured values reported (all relative, no absolute N or kPa in the abstract): DH vs AT = +190% maximum force F_max and +340% fracture toughness W; DH vs flat/inset/90-degree controls = +500-990% F_max and +350-1200% W. Characterised by FEA, uniaxial tensile tests and digital image correlation. This hit has no text_file, so everything above is from the abstract and the geometric parameter ranges are my proposals, flagged as such. print_scale_mm is my proposal for a 20-60 mm fingertip pad interface, inside the 5-150 mm brick window; bio_scale_mm is the engineered interface patch, not an organism. Overlap: same build idea as pad_core (blk_printed_tpu_pad_over_pla_jaw) and pad_plain (printed foam-TPU pad with taped friction skin) - the contribution here is a measured strength multiplier for hook vs trapezoid anchoring, which turns 'how do I keep a soft TPU wipe skin on a rigid PLA/PETG tip without glue' into a geometry choice. Doubt: their soft phase is hydrogel, not TPU, and no hook peel or shear force on fabric or foam is reported; a printed TPU skin would also have to survive co-printing with the PLA hard phase.
