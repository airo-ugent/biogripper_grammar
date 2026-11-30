---
id: blk_tension_adaptive_elastomeric_spool
name: Tension-adaptive elastomeric spool
organism: None in source (robotic elastomeric transmission; O'Brien 2018 names no
  organism)
structure: A short compliant cylinder (polyurethane composite) acting as the drum
  of a tendon capstan, with the drive wire wound around it so the wire's own hoop
  load bears on the elastomeric shell. Six of them sit one per digit in a prosthetic
  hand, replacing a gear stage between motor and tendon.
function: 'No organism is claimed: the device gives a printed prosthetic finger fast
  low-force closing when unloaded and roughly three times the grip force once the
  tendon is loaded, with no sensor, valve, clutch or gear switching.'
mechanism: Load tension in the wound wire deforms the elastomeric drum, so the effective
  winding radius - and therefore the transmission ratio, since cable force equals
  motor torque divided by radius - shifts continuously with grasp force. The shift
  is autonomous and self-clocked by the load itself, which is why the ~3x force gain
  came without slowing flexion (0.5 s finger closure, about 180 degrees/s radial,
  ~32 N peak per fingertip). The abstract read here does not state whether the radius
  grows or shrinks under load, only that it depends on tension.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 10.0
- 25.0
fdm_evidence: []
other_print_evidence:
- Elastomeric passive transmission cylinders, polyurethane composite, projection stereolithography
  (resin), O'Brien 2018
- Soft prosthetic hand with six active DOF, three-dimensionally printed, process not
  stated, O'Brien 2018
actuation:
- tendon
- servo
- passive
parameters:
- name: drum_core_diameter
  min: 8
  max: 20
  unit: mm
  note: proposed; source fits six transmissions in a human-scale prosthetic hand but
    reports no diameter
- name: elastomer_wall_thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed compliant layer carrying the wound wire; sets how far the radius
    can shift
- name: wire_turns_on_drum
  min: 3
  max: 8
  unit: turns
  note: proposed; turns are both the capstan wrap and the load that deforms the drum
- name: wire_diameter
  min: 0.2
  max: 0.6
  unit: mm
  note: proposed prosthetic tendon wire; 0.46 mm Spectra cable is what a comparable
    printed hand used (Adejumo 2023)
- name: force_gain
  min: 2
  max: 3
  unit: x
  note: 'source: about three times increase in grip force'
- name: finger_close_time
  min: 0.5
  max: 0.5
  unit: s
  note: source value
- name: peak_fingertip_force
  min: 20
  max: 32
  unit: N
  note: 'source: about 32 N per finger'
references:
- doi: 10.1126/scirobotics.aau5543
  arxiv: null
  title: Elastomeric passive transmission for autonomous force-velocity adaptation
    applied to 3D-printed prosthetics
  year: 2018
  resolved: true
- doi: 10.18280/jesa.560412
  arxiv: null
  title: 'A Low-Cost, Modular, Cable-Driven, Anthropomorphic Robotic Hand: A Conceptual
    Design and Application in Biomimetic Study'
  year: 2023
  resolved: true
tags:
- grasp
- stiffen
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_spiral_variable_moment_arm_tendon_pulley (radius/moment arm varying
  with tendon load) and the plain spool brick; value added here is a printed load-adaptive
  drum with hard numbers (3x force, 0.5 s, 32 N) and the fact that it was printed,
  in resin rather than filament. Doubt on confidence: the radius change depends on
  an elastomer cylinder sheathed over a wound wire, which single-nozzle FDM cannot
  make directly; a TPU drum with a printed-in wire groove or a cast elastomer over-mould
  is the likely route, and the achievable gain is probably well under 3x. bio_scale_mm
  is the human-scale finger this transmission drove, not a measurement of an organism
  - the source names none. print_scale_mm chosen so six units fit a cobot finger/wrist
  envelope and stay above the 5 mm FDM floor. Also adjacent in spirit to blk_clutch_spool_soft_synergy_drive
  (one motor, load-dependent distribution).'
provenance:
  query: tendon-driven hand Dynamixel spool pulley 3D printed
  seed: v023
  source: s2
  worker: v023
  batch: 2
---

# Tension-adaptive elastomeric spool

Organism: None in source (robotic elastomeric transmission; O'Brien 2018 names no organism).

Structure. A short compliant cylinder (polyurethane composite) acting as the drum of a tendon capstan, with the drive wire wound around it so the wire's own hoop load bears on the elastomeric shell. Six of them sit one per digit in a prosthetic hand, replacing a gear stage between motor and tendon.

Function. No organism is claimed: the device gives a printed prosthetic finger fast low-force closing when unloaded and roughly three times the grip force once the tendon is loaded, with no sensor, valve, clutch or gear switching.

Mechanism. Load tension in the wound wire deforms the elastomeric drum, so the effective winding radius - and therefore the transmission ratio, since cable force equals motor torque divided by radius - shifts continuously with grasp force. The shift is autonomous and self-clocked by the load itself, which is why the ~3x force gain came without slowing flexion (0.5 s finger closure, about 180 degrees/s radial, ~32 N peak per fingertip). The abstract read here does not state whether the radius grows or shrinks under load, only that it depends on tension.

Scale: organism 20 to 45 mm; proposed brick 10 to 25 mm.

Other print evidence (not FDM):
- Elastomeric passive transmission cylinders, polyurethane composite, projection stereolithography (resin), O'Brien 2018
- Soft prosthetic hand with six active DOF, three-dimensionally printed, process not stated, O'Brien 2018

References:
- Elastomeric passive transmission for autonomous force-velocity adaptation applied to 3D-printed prosthetics (2018), doi:10.1126/scirobotics.aau5543
- A Low-Cost, Modular, Cable-Driven, Anthropomorphic Robotic Hand: A Conceptual Design and Application in Biomimetic Study (2023), doi:10.18280/jesa.560412

Notes. Overlaps blk_spiral_variable_moment_arm_tendon_pulley (radius/moment arm varying with tendon load) and the plain spool brick; value added here is a printed load-adaptive drum with hard numbers (3x force, 0.5 s, 32 N) and the fact that it was printed, in resin rather than filament. Doubt on confidence: the radius change depends on an elastomer cylinder sheathed over a wound wire, which single-nozzle FDM cannot make directly; a TPU drum with a printed-in wire groove or a cast elastomer over-mould is the likely route, and the achievable gain is probably well under 3x. bio_scale_mm is the human-scale finger this transmission drove, not a measurement of an organism - the source names none. print_scale_mm chosen so six units fit a cobot finger/wrist envelope and stay above the 5 mm FDM floor. Also adjacent in spirit to blk_clutch_spool_soft_synergy_drive (one motor, load-dependent distribution).
