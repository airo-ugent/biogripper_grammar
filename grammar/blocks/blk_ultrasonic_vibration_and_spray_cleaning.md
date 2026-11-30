---
id: blk_ultrasonic_vibration_and_spray_cleaning
name: Ultrasonic vibration and spray cleaning fingertip
organism: none (soft robotic hand of a nursing-bed toilet system, its integrated cleaning
  units)
structure: 'A soft hand that integrates three units on one fingertip envelope: an
  ultrasonic vibration cleaning unit, a water spray unit and a tendon-driven actuation
  mechanism, carried by a robot arm and aimed by an infrared array camera (a companion
  system adds an RGB-D camera feeding a cloud back end).'
function: Performs post-defecation perianal cleaning for bedridden users without a
  caregiver's hands, and locates the soiled region before washing it.
mechanism: The tendon pulls the compliant hand into the working posture; the spray
  wets and floats the soil while the ultrasonic element detaches it at high frequency
  and low shear, so cleaning does not depend on abrasive friction against the surface.
  Aiming closes on the thermal signature of the target, with a maximum positioning
  error of 5 mm in static and dynamic tests on a plastic model carrying a heated circuit.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- other
- passive
parameters:
- name: positioning_error_mm
  min: 0
  max: 5
  unit: mm
  note: maximum reported aiming error of the thermal system; the printed tip must
    present its face inside this band
- name: thermal_setpoint_C
  min: null
  max: 37.1
  unit: degC
  note: average temperature measured in 17 male participants, used as the detection
    target; reproduced in tests by a heating circuit
- name: cloud_roundtrip_s
  min: null
  max: 2.853
  unit: s
  note: stool data to the cloud and back in the 2025 companion paper; bounds the spray/scrub
    duty cycle
- name: spray_lumen_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; no bore reported by either source
- name: driver_pocket_mm
  min: 12
  max: 25
  unit: mm
  note: proposed pocket to pot an ultrasonic puck into a TPU tip; no transducer size
    reported
- name: ultrasonic_freq_kHz
  min: null
  max: null
  unit: kHz
  note: not reported in either abstract
references:
- doi: 10.1080/17483107.2026.2689118
  arxiv: null
  title: Design of a self-positioning cleaning nursing bed toilet with a robotic hand
    based on infrared thermal imaging
  year: 2026
  resolved: true
- doi: 10.1109/raai67517.2025.11423398
  arxiv: null
  title: Cloud-Based Smart Toilet System with an Integrated Soft Robotic Hand for
    Post-Defecation Anus Cleaning in Elderly Nursing Bed
  year: 2025
  resolved: true
tags:
- clean
- wipe
- conform
- grasp
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'Abstract-only: no full text was available for either paper, so no geometry,
  material or print statement is verifiable and the parameter list is mostly proposed.
  The interesting transfer is that vibration plus fluid replaces friction, which is
  the opposite solution to card 1''s smear failure and the reason both are worth keeping.
  Overlaps pad_pocket (an enclosed driver/sensor pocket in a TPU tip) and pad_core.
  Organism is ''none'' even though the source measures human anatomy, because the
  mechanism is an engineered cleaning head, not a body-part model. No FDM evidence.'
provenance:
  query: toilet cleaning robot
  seed: k014
  source: openalex
  worker: k014
  batch: 4
---

# Ultrasonic vibration and spray cleaning fingertip

Organism: none (soft robotic hand of a nursing-bed toilet system, its integrated cleaning units).

Structure. A soft hand that integrates three units on one fingertip envelope: an ultrasonic vibration cleaning unit, a water spray unit and a tendon-driven actuation mechanism, carried by a robot arm and aimed by an infrared array camera (a companion system adds an RGB-D camera feeding a cloud back end).

Function. Performs post-defecation perianal cleaning for bedridden users without a caregiver's hands, and locates the soiled region before washing it.

Mechanism. The tendon pulls the compliant hand into the working posture; the spray wets and floats the soil while the ultrasonic element detaches it at high frequency and low shear, so cleaning does not depend on abrasive friction against the surface. Aiming closes on the thermal signature of the target, with a maximum positioning error of 5 mm in static and dynamic tests on a plastic model carrying a heated circuit.

Scale: organism 0 to 0 mm; proposed brick 30 to 70 mm.

References:
- Design of a self-positioning cleaning nursing bed toilet with a robotic hand based on infrared thermal imaging (2026), doi:10.1080/17483107.2026.2689118
- Cloud-Based Smart Toilet System with an Integrated Soft Robotic Hand for Post-Defecation Anus Cleaning in Elderly Nursing Bed (2025), doi:10.1109/raai67517.2025.11423398

Notes. Abstract-only: no full text was available for either paper, so no geometry, material or print statement is verifiable and the parameter list is mostly proposed. The interesting transfer is that vibration plus fluid replaces friction, which is the opposite solution to card 1's smear failure and the reason both are worth keeping. Overlaps pad_pocket (an enclosed driver/sensor pocket in a TPU tip) and pad_core. Organism is 'none' even though the source measures human anatomy, because the mechanism is an engineered cleaning head, not a body-part model. No FDM evidence.
