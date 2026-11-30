---
id: blk_wedge_adaptive_fin_ray_harvesting
name: Wedge-adaptive Fin Ray harvesting fingertip
organism: 'none (device part: single-degree-of-freedom slider-crank plus wedge fingertip
  drive carrying compliant Fin Ray TPU fingers)'
structure: A two-finger end-effector whose jaws are driven through one slider-crank
  and wedge stage, so a single actuator input sweeps a trapezoidal fingertip workspace
  that opens to 158 mm, with a printed TPU compliant finger on each side inside a
  printed PLA housing and an onboard segmentation camera plus ultrasonic range check
  to trigger the cycle.
function: 'Adapts passively to a wide range of fruit diameters while keeping contact
  force under the bruising threshold, carrying 1 kg with a 950 g end-effector in a
  12 s cycle. The transferable idea for our library is the wedge stage: one stroke,
  very wide size acceptance, force limited by compliance rather than by position accuracy.'
mechanism: 'The wedge converts slider motion into jaw travel at a fixed mechanical-advantage
  ratio, and all the compliance sits in the Fin Ray fingers, whose ribs close together
  under lateral load so the finger curls around the fruit instead of crushing it.
  Contact force is therefore set by rib stiffness rather than by servo accuracy, which
  is why the measured 3.91 N peak sits within 6.56% of the 4.18 N static finite-element
  prediction. Adaptivity is purely geometric: the trapezoidal workspace absorbs the
  size spread while the mechanism keeps a single degree of freedom.'
bio_scale_mm:
- 55.0
- 158.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Prototype end-effector fabricated by additive manufacturing with TPU fingers and
  a PLA housing, process unstated in the abstract, Das 2026
actuation:
- servo
- passive
parameters:
- name: fingertip_workspace_mm
  min: 0.0
  max: 158.0
  unit: mm
  note: variable trapezoidal workspace at the fingertip, produced by the wedge and
    slider-crank stage
- name: peak_contact_force_n
  min: 3.91
  max: 4.18
  unit: N
  note: measured peak from a force-sensitive resistor versus static simulation, 6.56%
    relative deviation
- name: load_capacity_kg
  min: 1.0
  max: 1.0
  unit: kg
  note: carried load, above typical apple mass
- name: effector_mass_g
  min: 950.0
  max: 950.0
  unit: g
  note: prototype mass, so a 1 kg payload on a 950 g structure
- name: cycle_time_s
  min: 12.0
  max: 12.0
  unit: s
  note: full operational cycle including a 5 s holding delay
- name: peak_power_w
  min: 7.32
  max: 7.32
  unit: W
  note: peak consumption during loading
- name: wedge_mechanical_advantage
  min: null
  max: null
  unit: '-'
  note: not reported; record it when the geometry is drawn, since it is what fixes
    the 4 N force band
- name: finger_rib_count
  min: null
  max: null
  unit: count
  note: not reported (abstract only read); reuse the fin_ray brick band of 4-12
references:
- doi: 10.1016/j.fraope.2026.100716
  arxiv: null
  title: Design and development of a vision-guided adaptive and adjustable robotic
    gripper for harvesting apples
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Abstract only - this hit has no text_file, so no section of the paper was
  read and every number above is quoted from the abstract. CLASS GATE NOT MET: the
  source says additive manufacturing with TPU fingers and a PLA housing but never
  names FDM, FFF, fused filament or a filament printer, so under the batch rule the
  build goes to other_print_evidence; confidence is still high because parts of this
  size in TPU and PLA are ordinary prints. bio_scale_mm [55, 158] is the object-size
  band the fingertip set actually accommodates, since there is no organism. print_scale_mm
  50-120 mm is one compliant finger with its wedge seat, matching the fin_ray brick''s
  40-120 mm length. OVERLAPS fin_ray directly and adds only a single-degree-of-freedom
  wedge adaptivity stage, a force figure (3.91 N measured, 4.18 N predicted, 6.56%
  deviation) and a 0-158 mm workspace; the brick value here is the wedge drive, not
  the Fin Ray finger. The force-limited pinch is the useful pattern for wiping onto
  soft curved surfaces without denting them.'
provenance:
  query: wedge fingertip gripper
  seed: rp028a
  source: openalex
  worker: rp028a
  batch: 4
---

# Wedge-adaptive Fin Ray harvesting fingertip

Organism: none (device part: single-degree-of-freedom slider-crank plus wedge fingertip drive carrying compliant Fin Ray TPU fingers).

Structure. A two-finger end-effector whose jaws are driven through one slider-crank and wedge stage, so a single actuator input sweeps a trapezoidal fingertip workspace that opens to 158 mm, with a printed TPU compliant finger on each side inside a printed PLA housing and an onboard segmentation camera plus ultrasonic range check to trigger the cycle.

Function. Adapts passively to a wide range of fruit diameters while keeping contact force under the bruising threshold, carrying 1 kg with a 950 g end-effector in a 12 s cycle. The transferable idea for our library is the wedge stage: one stroke, very wide size acceptance, force limited by compliance rather than by position accuracy.

Mechanism. The wedge converts slider motion into jaw travel at a fixed mechanical-advantage ratio, and all the compliance sits in the Fin Ray fingers, whose ribs close together under lateral load so the finger curls around the fruit instead of crushing it. Contact force is therefore set by rib stiffness rather than by servo accuracy, which is why the measured 3.91 N peak sits within 6.56% of the 4.18 N static finite-element prediction. Adaptivity is purely geometric: the trapezoidal workspace absorbs the size spread while the mechanism keeps a single degree of freedom.

Scale: organism 55 to 158 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Prototype end-effector fabricated by additive manufacturing with TPU fingers and a PLA housing, process unstated in the abstract, Das 2026

References:
- Design and development of a vision-guided adaptive and adjustable robotic gripper for harvesting apples (2026), doi:10.1016/j.fraope.2026.100716

Notes. Abstract only - this hit has no text_file, so no section of the paper was read and every number above is quoted from the abstract. CLASS GATE NOT MET: the source says additive manufacturing with TPU fingers and a PLA housing but never names FDM, FFF, fused filament or a filament printer, so under the batch rule the build goes to other_print_evidence; confidence is still high because parts of this size in TPU and PLA are ordinary prints. bio_scale_mm [55, 158] is the object-size band the fingertip set actually accommodates, since there is no organism. print_scale_mm 50-120 mm is one compliant finger with its wedge seat, matching the fin_ray brick's 40-120 mm length. OVERLAPS fin_ray directly and adds only a single-degree-of-freedom wedge adaptivity stage, a force figure (3.91 N measured, 4.18 N predicted, 6.56% deviation) and a 0-158 mm workspace; the brick value here is the wedge drive, not the Fin Ray finger. The force-limited pinch is the useful pattern for wiping onto soft curved surfaces without denting them.
