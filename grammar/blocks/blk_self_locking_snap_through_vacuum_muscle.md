---
id: blk_self_locking_snap_through_vacuum_muscle
name: Self-locking snap-through vacuum muscle
organism: None reported (engineered artificial muscle; the stated analogue is vertebrate
  muscle contraction, no species)
structure: A rigid 3D-printed lattice skeleton, printed in PLA at 75 or 100 percent
  infill, sealed inside an elastomeric membrane to form a short hollow column. A companion
  version of the same skeleton is printed in flexible 80A resin for comparison.
function: Pulls a tendon or a jaw closed with one fast contraction and then keeps
  pulling without further energy, so a gripper can hold under varying load while the
  vacuum supply sits at a modest level.
mechanism: Evacuating the membrane lets atmospheric pressure push the column walls
  through an inversion, and because the inverted shape is a second stable state the
  actuator self-locks at the shortened length; the snap-through delivers the whole
  stroke in one burst instead of a slow fill. Filling restores the first state, and
  the transition force depends on which skeleton material and infill fraction is used.
bio_scale_mm:
- 50.0
- 120.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- snap-through actuator skeleton, PLA at 75% and 100% infill, process stated only
  as 3D-printed, Mamman 2026
- snap-through actuator skeleton, Flexible 80A resin, unstated resin-print process,
  Mamman 2026
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: skeleton infill density
  min: 75
  max: 100
  unit: '%'
  note: 100% gave the peak contraction speed, 75% the peak efficiency
- name: vacuum pressure
  min: -69
  max: -39
  unit: kPa
  note: gauge pressure range the reported performance was reached at
- name: applied load
  min: 0.1
  max: 0.5
  unit: kg
  note: external load carried during cycling
- name: peak contraction speed
  min: null
  max: 325.4
  unit: mm/s
  note: PLA at 100% infill under 0.1 kg
- name: actuation efficiency
  min: null
  max: 50
  unit: '%'
  note: PLA at 75% infill under 0.5 kg
- name: column length
  min: 50
  max: 120
  unit: mm
  note: not reported; my proposal for a cartridge that fits behind a cobot palm
- name: membrane wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; the sealing skin is the main print risk
references:
- doi: 10.1088/1361-665x/ae620b
  arxiv: null
  title: Vacuum-driven artificial muscles exploiting snap-through instability for
    fast and efficient actuation
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- grasp
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'No brick in the library couples snap-through locking to a vacuum muscle; blk_pressurized_thin_shell_incompressible
  (Manduca sexta larva) is the opposite sign, a pressurised thin shell over an incompressible
  core, and the self-locking bricks (blk_particle_fibre_jamming_self_lock, blk_self_locking_tendon_clutch_power_off_hold)
  hold by friction rather than by an inverted stable shape. Two honesty caveats: the
  abstract says ''3D-printed PLA'' with infill percentages, which reads as material
  extrusion but never names FDM or filament, so per the evidence rule it sits in other_print_evidence
  and this card contributes no FDM proof; and the abstract is all I have, no full
  text was served for this hit. Confidence 0.6, not higher, because a printed PLA
  skeleton must still be made airtight inside a membrane, which the source does not
  describe for a TPU/PETG/PLA gripper. bio_scale_mm mirrors print_scale_mm (no organism);
  the size band comes from the 0.1-0.5 kg load cases the actuator was tested against.'
provenance:
  query: bistable compliant mechanism snap-through 3D printed gripper PLA
  seed: j014
  source: s2
  worker: j014
  batch: 3
---

# Self-locking snap-through vacuum muscle

Organism: None reported (engineered artificial muscle; the stated analogue is vertebrate muscle contraction, no species).

Structure. A rigid 3D-printed lattice skeleton, printed in PLA at 75 or 100 percent infill, sealed inside an elastomeric membrane to form a short hollow column. A companion version of the same skeleton is printed in flexible 80A resin for comparison.

Function. Pulls a tendon or a jaw closed with one fast contraction and then keeps pulling without further energy, so a gripper can hold under varying load while the vacuum supply sits at a modest level.

Mechanism. Evacuating the membrane lets atmospheric pressure push the column walls through an inversion, and because the inverted shape is a second stable state the actuator self-locks at the shortened length; the snap-through delivers the whole stroke in one burst instead of a slow fill. Filling restores the first state, and the transition force depends on which skeleton material and infill fraction is used.

Scale: organism 50 to 120 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- snap-through actuator skeleton, PLA at 75% and 100% infill, process stated only as 3D-printed, Mamman 2026
- snap-through actuator skeleton, Flexible 80A resin, unstated resin-print process, Mamman 2026

References:
- Vacuum-driven artificial muscles exploiting snap-through instability for fast and efficient actuation (2026), doi:10.1088/1361-665x/ae620b

Notes. No brick in the library couples snap-through locking to a vacuum muscle; blk_pressurized_thin_shell_incompressible (Manduca sexta larva) is the opposite sign, a pressurised thin shell over an incompressible core, and the self-locking bricks (blk_particle_fibre_jamming_self_lock, blk_self_locking_tendon_clutch_power_off_hold) hold by friction rather than by an inverted stable shape. Two honesty caveats: the abstract says '3D-printed PLA' with infill percentages, which reads as material extrusion but never names FDM or filament, so per the evidence rule it sits in other_print_evidence and this card contributes no FDM proof; and the abstract is all I have, no full text was served for this hit. Confidence 0.6, not higher, because a printed PLA skeleton must still be made airtight inside a membrane, which the source does not describe for a TPU/PETG/PLA gripper. bio_scale_mm mirrors print_scale_mm (no organism); the size band comes from the 0.1-0.5 kg load cases the actuator was tested against.
