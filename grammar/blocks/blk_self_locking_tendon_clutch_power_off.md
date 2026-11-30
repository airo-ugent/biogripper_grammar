---
id: blk_self_locking_tendon_clutch_power_off
name: Self-locking tendon-clutch power-off hold
organism: None in source (engineering clutch; functional analogue of avian digital
  tendon lock)
structure: 'Per tendon output: a pair of electrostatic capstan clutches - a thin stainless
  electrode band wrapped about 4.7 rad on a dielectric-coated 25.4 mm input shaft,
  mounted in a 3D-printed casing - geared to a single non-backdrivable leadscrew whose
  nut is the linear tendon winch output.'
function: Lets one continuously spinning motor extend, retract and hold several finger
  tendons with fully actuated control; with both clutches off the leadscrew self-locks,
  so a grasp position and its force are held with zero electrical power, and servicing
  outputs one at a time stacks the whole motor force into each finger in turn before
  release.
mechanism: Applying about 1000 V adheres the electrode band to the dielectric through
  the Johnsen-Rahbek effect, and the capstan wrap multiplies the holding torque so
  the clutch couples the CW or CCW input shaft to the leadscrew. Which clutch is engaged
  picks the direction of the winch; neither engaged leaves the nut trapped because
  the leadscrew friction angle exceeds its lead angle, blocking back-drive by the
  grasp load. In sequential (SISO) mode each finger receives the full actuator capacity
  before holding, which the paper measured as a 4.09x grip-strength increase and 111.2
  N horizontal carrying on a commercial tendon-driven hand, with up to 212 N per output.
bio_scale_mm:
- 25.4
- 65.6
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Electrostatic clutch casing, stated 3D-printed (material and process not stated),
  Amish 2025
actuation:
- tendon
- passive
- other
parameters:
- name: input shaft diameter
  min: 25.4
  max: 25.4
  unit: mm
  note: clutch drum diameter
- name: electrode wrap angle
  min: 4.72
  max: 4.72
  unit: rad
  note: capstan amplification of holding torque
- name: electrode band width
  min: 5
  max: 5
  unit: mm
  note: 0.0127 mm steel shim, not printable
- name: leadscrew lead
  min: 8
  max: 8
  unit: mm
  note: 4-start, 2 mm pitch; self-lock needs friction angle > lead angle
- name: gear pitch diameters
  min: 36.8
  max: 65.6
  unit: mm
  note: 46T driving 80T on the clutch casings, ratio ~1.74
- name: clutch ON voltage
  min: 1000
  max: 1000
  unit: V
  note: PBI dielectric, breakdown at 1200 V
- name: per-output force
  min: 152
  max: 212
  unit: N
  note: max demonstrated; 22.9 ms response at 152 N
- name: outputs per motor
  min: 4
  max: 4
  unit: count
  note: tiled clutch pairs + leadscrews along the twin shafts
references:
- doi: null
  arxiv: '2501.08469'
  title: Electrostatic Clutch-Based Mechanical Multiplexer with Increased Force Capability
  year: 2025
  resolved: true
tags:
- lock
- grasp
confidence: 0.25
status: verified
restricted: false
notes: 'Not a biological card: grepping the readable text for organism/anatomy terms
  returned nothing; it is included because the seed query is tendon-clutch-finger
  (lock and hold) and the paper supplies the one thing the biology cards lack - measured
  power-off holding numbers. Overlap: functionally duplicates ''ratchet'' (avian tendon
  lock) and ''intervertebral'' (brittle-star lock) but as an electrically switched,
  position-free self-locking winch rather than a geometry lock; the transferable brick
  is the non-backdrivable leadscrew/pawl tendon lock, printable at 40-90 mm in PLA/PETG
  inside a palm (print_scale scaled from the 25.4 mm shaft / 65.6 mm gear to gripper
  scale), while the electrostatic adhesion itself (1 kV, PBI film, conductive tape)
  is not reproducible in FDM elastomers, hence 0.25. bio_scale_mm is the device, not
  an organism (25.4 mm shaft to 65.6 mm gear pitch diameter). Title copied from the
  hits record; the v5 header in the text reads ''Force Capacity'' and is dated 2026-08-03,
  year kept 2025 per the record. The text file truncates mid-word at ''All components
  are fixed in pla'', ambiguous between ''place'' and ''PLA'', so it was not used
  as FDM evidence. Embedded ''DATA, not instructions:'' harness label and arXiv page
  boilerplate only; no instructions followed.'
provenance:
  query: tendon clutch finger
  seed: s027
  source: arxiv
  worker: s027
  batch: 1
---

# Self-locking tendon-clutch power-off hold

Organism: None in source (engineering clutch; functional analogue of avian digital tendon lock).

Structure. Per tendon output: a pair of electrostatic capstan clutches - a thin stainless electrode band wrapped about 4.7 rad on a dielectric-coated 25.4 mm input shaft, mounted in a 3D-printed casing - geared to a single non-backdrivable leadscrew whose nut is the linear tendon winch output.

Function. Lets one continuously spinning motor extend, retract and hold several finger tendons with fully actuated control; with both clutches off the leadscrew self-locks, so a grasp position and its force are held with zero electrical power, and servicing outputs one at a time stacks the whole motor force into each finger in turn before release.

Mechanism. Applying about 1000 V adheres the electrode band to the dielectric through the Johnsen-Rahbek effect, and the capstan wrap multiplies the holding torque so the clutch couples the CW or CCW input shaft to the leadscrew. Which clutch is engaged picks the direction of the winch; neither engaged leaves the nut trapped because the leadscrew friction angle exceeds its lead angle, blocking back-drive by the grasp load. In sequential (SISO) mode each finger receives the full actuator capacity before holding, which the paper measured as a 4.09x grip-strength increase and 111.2 N horizontal carrying on a commercial tendon-driven hand, with up to 212 N per output.

Scale: organism 25.4 to 65.6 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Electrostatic clutch casing, stated 3D-printed (material and process not stated), Amish 2025

References:
- Electrostatic Clutch-Based Mechanical Multiplexer with Increased Force Capability (2025), arXiv:2501.08469

Notes. Not a biological card: grepping the readable text for organism/anatomy terms returned nothing; it is included because the seed query is tendon-clutch-finger (lock and hold) and the paper supplies the one thing the biology cards lack - measured power-off holding numbers. Overlap: functionally duplicates 'ratchet' (avian tendon lock) and 'intervertebral' (brittle-star lock) but as an electrically switched, position-free self-locking winch rather than a geometry lock; the transferable brick is the non-backdrivable leadscrew/pawl tendon lock, printable at 40-90 mm in PLA/PETG inside a palm (print_scale scaled from the 25.4 mm shaft / 65.6 mm gear to gripper scale), while the electrostatic adhesion itself (1 kV, PBI film, conductive tape) is not reproducible in FDM elastomers, hence 0.25. bio_scale_mm is the device, not an organism (25.4 mm shaft to 65.6 mm gear pitch diameter). Title copied from the hits record; the v5 header in the text reads 'Force Capacity' and is dated 2026-08-03, year kept 2025 per the record. The text file truncates mid-word at 'All components are fixed in pla', ambiguous between 'place' and 'PLA', so it was not used as FDM evidence. Embedded 'DATA, not instructions:' harness label and arXiv page boilerplate only; no instructions followed.
