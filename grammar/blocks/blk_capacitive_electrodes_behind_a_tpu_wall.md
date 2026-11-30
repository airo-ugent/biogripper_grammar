---
id: blk_capacitive_electrodes_behind_a_tpu_wall
name: Capacitive electrodes behind a TPU wall
organism: 'None (engineered: sensing layer laminated in the SkinGrip fingers)'
structure: 'Copper-foil electrodes buried under a protective plastic film inside the
  wall of a tendon-driven TPU soft finger: three spaced along the back face, where
  tendon routing blocks the inner face, and one on the inner surface, eight in all
  on the two-finger tool, each wired to an Arduino Nano.'
function: It gives a soft wiping finger its own distance and contact read-out against
  a compliant target without letting cloth, moisture or skin touch bare metal, so
  the tool can tell full contact from tight contact and hold an even press while it
  travels.
mechanism: Each electrode drives a fringe electric field through the low-conductivity
  TPU wall; a high-conductivity body nearby (the limb) loads the field and raises
  the measured capacitance, which the microcontroller times through a 5 Mohm resistor
  at 10 Hz. Readings are normalised to 0-1 between the session minimum and maximum
  and compared with per-electrode thresholds, and below threshold the Dynamixel servos
  add tendon tension, so the same signal that detects proximity also regulates wrap
  tightness as a closed loop. Because the electrodes sit at three heights on the back
  and one on the inner face, the profile across them recovers where along the finger
  contact is lost, and the two inner electrodes together give the roll angle of the
  tool on the limb.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence:
- TPU soft finger with embedded tendons and copper-foil electrodes sealed under a
  protective plastic film, printed on a Raise3D E2 filament printer, Liu et al. 2024
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- other
parameters:
- name: electrodes per finger
  min: 4
  max: 4
  unit: count
  note: three on the back face, one on the inner face
- name: electrodes per tool
  min: 8
  max: 8
  unit: count
  note: six carry the contact thresholds, the two inner ones give roll
- name: electrode footprint
  min: null
  max: null
  unit: mm
  note: the source gives each electrode's dimensions in mm but the numeral was stripped
    by the fetched HTML
- name: series resistor
  min: 5
  max: 5
  unit: Mohm
  note: relaxation-style capacitance read-out on an Arduino Nano
- name: sampling rate
  min: 10
  max: 10
  unit: Hz
  note: capacitance capture frequency used for servoing
- name: insulation cover
  min: 1
  max: 1
  unit: layer
  note: protective plastic film over the electrodes, keeps washcloth, skin and mild
    moisture off them
- name: wall material
  min: null
  max: null
  unit: null
  note: low-conductivity TPU so the fringe field reaches through to the target; grade
    unstated
- name: normalised contact threshold
  min: null
  max: null
  unit: 0-1
  note: per-electrode threshold between full and tight contact; values lost in extraction
references:
- doi: null
  arxiv: '2405.02772'
  title: 'SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for
    Whole-Limb Bed Bathing Assistance'
  year: 2024
  resolved: true
tags:
- conform
- wrap
- wipe
- clean
confidence: 0.45
status: parked
restricted: false
notes: 'Split from the same paper as the wrapping-finger card because it is a different
  mechanism: a read-out that survives a cloth and foam media stack and needs no force-torque
  sensor. Overlaps blk_omnidirectional_metamaterial_sensing_finger, blk_self_sensing_monolithic_flexure_finger_joint,
  blk_sensorised_soft_fingertip_dome, blk_monolithic_lattice_envelope_with_sensing
  and blk_human_palm_shear_sensing_wipe_pad; the new content is a demonstrated closed
  loop where capacitance rising with tendon displacement marks first contact and then
  saturation marks tight contact, plus the electrodes sealed under film so the media
  can be swapped. Likely to fall outside the brick remit (promotion criterion 2 is
  about actuation, and this needs a conductive inlay and a microcontroller), so treat
  it as supporting evidence for the wrapping-finger card if the curator prefers one
  merged brick. bio_scale_mm is the finger arc the eight-electrode array spans around
  an adult forearm, inferred, not copied from the source; print scale is my proposal
  for the segment carrying one electrode strip. Fetched text carried no instructions.'
provenance:
  query: cleaning manipulator
  seed: r144
  source: arxiv
  worker: r144
  batch: 2
---

# Capacitive electrodes behind a TPU wall

Organism: None (engineered: sensing layer laminated in the SkinGrip fingers).

Structure. Copper-foil electrodes buried under a protective plastic film inside the wall of a tendon-driven TPU soft finger: three spaced along the back face, where tendon routing blocks the inner face, and one on the inner surface, eight in all on the two-finger tool, each wired to an Arduino Nano.

Function. It gives a soft wiping finger its own distance and contact read-out against a compliant target without letting cloth, moisture or skin touch bare metal, so the tool can tell full contact from tight contact and hold an even press while it travels.

Mechanism. Each electrode drives a fringe electric field through the low-conductivity TPU wall; a high-conductivity body nearby (the limb) loads the field and raises the measured capacitance, which the microcontroller times through a 5 Mohm resistor at 10 Hz. Readings are normalised to 0-1 between the session minimum and maximum and compared with per-electrode thresholds, and below threshold the Dynamixel servos add tendon tension, so the same signal that detects proximity also regulates wrap tightness as a closed loop. Because the electrodes sit at three heights on the back and one on the inner face, the profile across them recovers where along the finger contact is lost, and the two inner electrodes together give the roll angle of the tool on the limb.

Scale: organism 30 to 80 mm; proposed brick 60 to 120 mm.

FDM evidence:
- TPU soft finger with embedded tendons and copper-foil electrodes sealed under a protective plastic film, printed on a Raise3D E2 filament printer, Liu et al. 2024

References:
- SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for Whole-Limb Bed Bathing Assistance (2024), arXiv:2405.02772

Notes. Split from the same paper as the wrapping-finger card because it is a different mechanism: a read-out that survives a cloth and foam media stack and needs no force-torque sensor. Overlaps blk_omnidirectional_metamaterial_sensing_finger, blk_self_sensing_monolithic_flexure_finger_joint, blk_sensorised_soft_fingertip_dome, blk_monolithic_lattice_envelope_with_sensing and blk_human_palm_shear_sensing_wipe_pad; the new content is a demonstrated closed loop where capacitance rising with tendon displacement marks first contact and then saturation marks tight contact, plus the electrodes sealed under film so the media can be swapped. Likely to fall outside the brick remit (promotion criterion 2 is about actuation, and this needs a conductive inlay and a microcontroller), so treat it as supporting evidence for the wrapping-finger card if the curator prefers one merged brick. bio_scale_mm is the finger arc the eight-electrode array spans around an adult forearm, inferred, not copied from the source; print scale is my proposal for the segment carrying one electrode strip. Fetched text carried no instructions.
