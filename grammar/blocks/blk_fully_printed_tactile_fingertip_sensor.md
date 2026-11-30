---
id: blk_fully_printed_tactile_fingertip_sensor
name: Fully printed tactile fingertip sensor
organism: Homo sapiens (fingertip pad carrying contact and slip information)
structure: 'A soft fingertip dome with a marker pattern, printed as part of the phalange
  itself, with an opaque body and a compliant face viewed from inside the finger by
  a camera. Nothing has to be bolted on: the compliant skin, the markers and the rigid
  housing are produced in one print, mixing clear support material with the other
  materials to tune softness.'
function: Gives the fingertip its own contact signal, so the hand can say where it
  is being touched and detect a held object starting to slip. That is what lets an
  antagonistic tendon hand react during wiping or in-hand re-orientation instead of
  replaying a fixed grip gesture.
mechanism: Contact displaces and rotates the printed markers; the camera image is
  compared against a marker displacement density map, from which contact location
  and slip are extracted analytically. Because the sensor is the fingertip's own structure,
  the load path from object to marker is the print itself, with no bonded interlayer
  to delaminate.
bio_scale_mm:
- 18.0
- 23.0
print_scale_mm:
- 18.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Vision-based tactile fingertip printed directly inside the phalange, multi-material
  and multi-hardness, clear support blended with other material to soften it; process
  stated only as 3D-printing, Li 2024
actuation:
- passive
parameters:
- name: fingertip section width
  min: 20
  max: 20
  unit: mm
  note: printed finger that houses the tip
- name: fingertip section height
  min: 23
  max: 23
  unit: mm
  note: printed finger that houses the tip
- name: finger length carrying the tip
  min: 115
  max: 115
  unit: mm
  note: null
- name: extra sensor assembly steps
  min: 0
  max: 0
  unit: null
  note: sensor printed within the fingertip, minimal hand assembly
- name: material blends per tip
  min: 2
  max: 3
  unit: null
  note: multi-material, multi-hardness plus blended clear support; blend fractions
    not reported in the excerpt read
- name: tactile outputs
  min: 2
  max: 2
  unit: null
  note: contact location and slip, from a marker displacement density map
references:
- doi: 10.1177/02783649251379516
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic
    robot hand with an antagonistic tendon mechanism'
  year: 2024
  resolved: true
tags:
- grasp
- wipe
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'Overlap: sits beside blk_sensorised_soft_fingertip_dome and the library pad_pocket
  brick (Hall taxel pocket); the new route is an entirely printed optical tip with
  no separate assembly, and a printed readout that yields slip, which matters for
  wet or soapy objects. Only the printed finger envelope is reported, so no organism
  measurement is quoted and bio_scale_mm is that proxy. Confidence is capped by the
  optics: a clear FDM window (PETG / clear PLA) is the weak link, and the paper softens
  its elastomer by blending clear support, a multi-material extrusion trick rather
  than a stated filament.'
provenance:
  query: open-source robot hand Dynamixel XC330 3D printed
  seed: v019
  source: s2
  worker: v019
  batch: 2
---

# Fully printed tactile fingertip sensor

Organism: Homo sapiens (fingertip pad carrying contact and slip information).

Structure. A soft fingertip dome with a marker pattern, printed as part of the phalange itself, with an opaque body and a compliant face viewed from inside the finger by a camera. Nothing has to be bolted on: the compliant skin, the markers and the rigid housing are produced in one print, mixing clear support material with the other materials to tune softness.

Function. Gives the fingertip its own contact signal, so the hand can say where it is being touched and detect a held object starting to slip. That is what lets an antagonistic tendon hand react during wiping or in-hand re-orientation instead of replaying a fixed grip gesture.

Mechanism. Contact displaces and rotates the printed markers; the camera image is compared against a marker displacement density map, from which contact location and slip are extracted analytically. Because the sensor is the fingertip's own structure, the load path from object to marker is the print itself, with no bonded interlayer to delaminate.

Scale: organism 18 to 23 mm; proposed brick 18 to 30 mm.

Other print evidence (not FDM):
- Vision-based tactile fingertip printed directly inside the phalange, multi-material and multi-hardness, clear support blended with other material to soften it; process stated only as 3D-printing, Li 2024

References:
- Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic robot hand with an antagonistic tendon mechanism (2024), doi:10.1177/02783649251379516

Notes. Overlap: sits beside blk_sensorised_soft_fingertip_dome and the library pad_pocket brick (Hall taxel pocket); the new route is an entirely printed optical tip with no separate assembly, and a printed readout that yields slip, which matters for wet or soapy objects. Only the printed finger envelope is reported, so no organism measurement is quoted and bio_scale_mm is that proxy. Confidence is capped by the optics: a clear FDM window (PETG / clear PLA) is the weak link, and the paper softens its elastomer by blending clear support, a multi-material extrusion trick rather than a stated filament.
