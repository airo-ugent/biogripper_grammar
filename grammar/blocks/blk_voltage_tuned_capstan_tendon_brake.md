---
id: blk_voltage_tuned_capstan_tendon_brake
name: Voltage-tuned capstan tendon brake
organism: No organism in the source; capstan/belt friction, nearest biological analogue
  a finger flexor tendon held against a phalanx by an annular pulley (Homo sapiens
  digital sheath)
structure: 'The same wound strip read as a brake rather than as a wall: a tensioned
  strip held against a cylindrical core over a fixed wrap angle, dielectric on both
  mating faces, conductor on the core and conductor in the strip, with the free end
  running off tangentially to the tendon it brakes.'
function: 'A normally open brake for a tendon-driven finger: unpowered the tendon
  pays out and the finger stays back-drivable and compliant, powered it is held with
  a wrap-amplified force, so a grasp or a sustained scraping push is maintained with
  no continuous motor torque and no spring preload held overnight.'
mechanism: 'Electrostatic attraction loads the strip normally onto the core, and capstan
  action multiplies that friction exponentially along the wrap angle, so holding force
  scales with turns rather than with strip area. The source tested 450 deg of wrap
  with measured polyimide-on-polyimide friction of 0.22, which by the capstan relation
  is a tension ratio of about 5.6 - my arithmetic from those two source values, not
  a figure the paper reports. Preload is not optional: the tests sit on top of 0.25
  to 1.0 N of end tension, so a spring or take-up is needed to keep the strip seated
  while the voltage does the locking.'
bio_scale_mm:
- 7.0
- 10.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 3D printed grooved cylinder that the electrode strip is wound on (process not stated),
  Bai, Du and Bai 2025
actuation:
- tendon
- servo
- other
parameters:
- name: wrap angle
  min: 450
  max: 1440
  unit: deg
  note: 450 deg is the tested value; the exponential term means 2 to 4 turns is where
    a brake becomes useful - upper bound is the scout's extrapolation, not a source
    value
- name: strip width
  min: 7
  max: 9
  unit: mm
  note: 'winding electrode: 7 mm copper on a 9 mm polyimide carrier'
- name: interfacial static friction coefficient
  min: 0.22
  max: 0.22
  unit: dimensionless
  note: polyimide on polyimide, measured by the source
- name: preload at the free end
  min: 0.25
  max: 1.0
  unit: N
  note: 25/50/100 g weights in the validation rig
- name: dielectric relative permittivity
  min: 7
  max: 7
  unit: dimensionless
  note: value in Table I of the source; the column is labelled F/m but 7 is the relative
    permittivity of polyimide, so the label looks garbled in the extracted text
- name: number of starts on the guiding helix
  min: 1
  max: 1
  unit: count
  note: single-start winding with non-overlapping pitch in the tested specimens
- name: core radius R
  min: null
  max: null
  unit: mm
  note: symbol in the model, never given numerically; sets turn count for a given
    strip length
- name: dielectric film thickness per face
  min: null
  max: null
  unit: mm
  note: modelled as the sum of the two film thicknesses; no value in the available
    text - thinner films raise electrostatic pressure at fixed voltage
references:
- doi: null
  arxiv: '2512.21534'
  title: A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured
    Electrostatic Layer Jamming
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- grasp
- wrap
confidence: 0.4
status: verified
restricted: false
notes: 'Separate brick role drawn from the same paper rather than a separate mechanism:
  the source frames the effect as terminal tension of a wound strip (a capstan quantity)
  and its own rig reads it that way against a force sensor, so the brake is the tendon-side
  use of the shared physics. Overlaps blk_ratchet / blk_bird_tendon_lock in function
  (a passive hold that removes steady-state motor torque) and blk_tendon_driven_finger_with_jamming_sheath
  in routing, and overlaps blk_helical_electrostatic_layer_jamming in physics - keep
  this one only if the library wants a palm-side brake brick rather than a finger-wall
  sleeve. The 1440 deg upper bound and the 5.6x capstan ratio are scout extrapolations
  flagged as such above; everything else is source-reported. No FDM evidence: the
  printed part is the mandrel and its process is unstated. print_scale_mm 20-45 mm
  is a drum or spool sized to a palm or finger base. Confidence 0.4: the geometry
  prints easily but the lock is electrostatic, needing high voltage and a dielectric
  pair, which is not a TPU/PETG/PLA-only reproduction.'
provenance:
  query: layer jamming finger
  seed: j001
  source: arxiv
  worker: j001
  batch: 3
---

# Voltage-tuned capstan tendon brake

Organism: No organism in the source; capstan/belt friction, nearest biological analogue a finger flexor tendon held against a phalanx by an annular pulley (Homo sapiens digital sheath).

Structure. The same wound strip read as a brake rather than as a wall: a tensioned strip held against a cylindrical core over a fixed wrap angle, dielectric on both mating faces, conductor on the core and conductor in the strip, with the free end running off tangentially to the tendon it brakes.

Function. A normally open brake for a tendon-driven finger: unpowered the tendon pays out and the finger stays back-drivable and compliant, powered it is held with a wrap-amplified force, so a grasp or a sustained scraping push is maintained with no continuous motor torque and no spring preload held overnight.

Mechanism. Electrostatic attraction loads the strip normally onto the core, and capstan action multiplies that friction exponentially along the wrap angle, so holding force scales with turns rather than with strip area. The source tested 450 deg of wrap with measured polyimide-on-polyimide friction of 0.22, which by the capstan relation is a tension ratio of about 5.6 - my arithmetic from those two source values, not a figure the paper reports. Preload is not optional: the tests sit on top of 0.25 to 1.0 N of end tension, so a spring or take-up is needed to keep the strip seated while the voltage does the locking.

Scale: organism 7 to 10 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- 3D printed grooved cylinder that the electrode strip is wound on (process not stated), Bai, Du and Bai 2025

References:
- A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured Electrostatic Layer Jamming (2025), arXiv:2512.21534

Notes. Separate brick role drawn from the same paper rather than a separate mechanism: the source frames the effect as terminal tension of a wound strip (a capstan quantity) and its own rig reads it that way against a force sensor, so the brake is the tendon-side use of the shared physics. Overlaps blk_ratchet / blk_bird_tendon_lock in function (a passive hold that removes steady-state motor torque) and blk_tendon_driven_finger_with_jamming_sheath in routing, and overlaps blk_helical_electrostatic_layer_jamming in physics - keep this one only if the library wants a palm-side brake brick rather than a finger-wall sleeve. The 1440 deg upper bound and the 5.6x capstan ratio are scout extrapolations flagged as such above; everything else is source-reported. No FDM evidence: the printed part is the mandrel and its process is unstated. print_scale_mm 20-45 mm is a drum or spool sized to a palm or finger base. Confidence 0.4: the geometry prints easily but the lock is electrostatic, needing high voltage and a dielectric pair, which is not a TPU/PETG/PLA-only reproduction.
