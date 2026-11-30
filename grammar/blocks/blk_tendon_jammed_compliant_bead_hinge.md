---
id: blk_tendon_jammed_compliant_bead_hinge
name: Tendon-jammed compliant bead hinge
organism: Homo sapiens (finger interphalangeal joint; the source sizes its beads from
  human hand anatomy)
structure: Each phalanx is a rigid PLA body carrying two compliant TPU knuckle halves
  that mesh with the halves of the neighbouring phalanx over a spherical radius, with
  a notch cut in the top to widen free travel. A single 1 mm steel tendon runs through
  a channel bored along the centre of every phalanx and is anchored at the fingertip
  by a ferrule, so the whole finger is one tensioned chain.
function: 'It lets one joint hold a wide range of torques without losing elastic give:
  unloaded the finger flexes freely, and under load the joint bends a little but resists,
  so a grasp can settle an misaligned part instead of fighting it.'
mechanism: 'Tendon tension is converted to compression across the mating bead faces;
  below the static-friction limit the joint behaves as an elastically bending beam
  rather than a locked hinge, so stiffness rises smoothly with tension (0.48 to 1.95
  Nm/rad over 1 to 80 N) while residual compliance is kept. The same tension also
  squeezes the TPU knuckles axially, making them bulge sideways, which raises their
  second moment of area and their bending stiffness - the reason holding torque versus
  tension is steep at first and then plateaus, unlike rigid-bead jamming. Keeping
  the joint free of slip also needed tension above about 20 N: residual deformation
  after a load cycle fell from 0.37 deg at 1 N to 0.07 deg at 80 N.'
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Compliant bead top and bottom halves, TPU shore 83A (Recreus Filaflex), 100% infill,
  printed upright on a Creality Ender 3 Plus S1 (Westermann 2025)
- Rigid phalanx bodies, PLA (Polymaker PolyTerra), default Cura 5.6 settings on the
  same filament printer (Westermann 2025)
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: bead radius R
  min: 5
  max: 5
  unit: mm
  note: source value; holding torque scales with this radius
- name: bead length
  min: 20
  max: 20
  unit: mm
  note: sets the bending length of the compliant element
- name: bead height and width
  min: 10
  max: 10
  unit: mm
  note: cross-section of one phalanx bead
- name: free rotation per joint with top notch
  min: 72
  max: 72
  unit: deg
  note: notch cut in the bead top extends the unjammed range toward a human IP joint
- name: jamming tendon tension
  min: 1
  max: 80
  unit: N
  note: applied by a Dynamixel MX-106 in torque control; 0.01 to 1 Nm motor torque
    gave 1 to 71.4 N
- name: rotational stiffness obtained
  min: 0.48
  max: 1.95
  unit: Nm/rad
  note: 4x range; sample-to-sample standard deviation 0.067 Nm/rad
- name: jamming tendon diameter
  min: 1
  max: 1
  unit: mm
  note: steel; its stiffness and minimum bend radius set the joint base stiffness
    and the maximum jamming force
- name: moment arm used to calibrate holding torque
  min: 48
  max: 48
  unit: mm
  note: weights hung from the phalanx tip
references:
- doi: 10.1109/robosoft63089.2025.11020832
  arxiv: '2502.04190'
  title: Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: same paper as brick jamming_string and card blk_compliant_bead_jamming_hinge
  (already promoted/verified in bricks.json), so this card''s value is the printed
  evidence and the calibration numbers the summary does not carry. Printing guidance
  worth keeping: TPU 83A was the compromise - 60A printed badly (poor surface and
  geometry) and its low modulus saturated the stiffness range at low tension, while
  95A printed easily but needed large jamming forces for any visible change; beads
  were printed upright at 100% infill so the infill pattern did not bias the bending
  and the layer ridges added interfacial friction, raising holding torque at a given
  tension. Related joint-level tendon stiffening in the library: blk_tendon_driven_finger_with_jamming_sheath,
  blk_balanced_two_tendon_stiffness_control. print_scale_mm: 20 mm is the printed
  bead length, 60 mm is a two-phalanx finger at the human-anatomy scale the source
  adopts. Fetched arXiv HTML contained only site boilerplate, no instructions.'
provenance:
  query: variable stiffness soft finger mechanical jamming
  seed: j021
  source: openalex
  worker: j021
  batch: 3
---

# Tendon-jammed compliant bead hinge

Organism: Homo sapiens (finger interphalangeal joint; the source sizes its beads from human hand anatomy).

Structure. Each phalanx is a rigid PLA body carrying two compliant TPU knuckle halves that mesh with the halves of the neighbouring phalanx over a spherical radius, with a notch cut in the top to widen free travel. A single 1 mm steel tendon runs through a channel bored along the centre of every phalanx and is anchored at the fingertip by a ferrule, so the whole finger is one tensioned chain.

Function. It lets one joint hold a wide range of torques without losing elastic give: unloaded the finger flexes freely, and under load the joint bends a little but resists, so a grasp can settle an misaligned part instead of fighting it.

Mechanism. Tendon tension is converted to compression across the mating bead faces; below the static-friction limit the joint behaves as an elastically bending beam rather than a locked hinge, so stiffness rises smoothly with tension (0.48 to 1.95 Nm/rad over 1 to 80 N) while residual compliance is kept. The same tension also squeezes the TPU knuckles axially, making them bulge sideways, which raises their second moment of area and their bending stiffness - the reason holding torque versus tension is steep at first and then plateaus, unlike rigid-bead jamming. Keeping the joint free of slip also needed tension above about 20 N: residual deformation after a load cycle fell from 0.37 deg at 1 N to 0.07 deg at 80 N.

Scale: organism 10 to 20 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Compliant bead top and bottom halves, TPU shore 83A (Recreus Filaflex), 100% infill, printed upright on a Creality Ender 3 Plus S1 (Westermann 2025)
- Rigid phalanx bodies, PLA (Polymaker PolyTerra), default Cura 5.6 settings on the same filament printer (Westermann 2025)

References:
- Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers (2025), doi:10.1109/robosoft63089.2025.11020832

Notes. Overlap: same paper as brick jamming_string and card blk_compliant_bead_jamming_hinge (already promoted/verified in bricks.json), so this card's value is the printed evidence and the calibration numbers the summary does not carry. Printing guidance worth keeping: TPU 83A was the compromise - 60A printed badly (poor surface and geometry) and its low modulus saturated the stiffness range at low tension, while 95A printed easily but needed large jamming forces for any visible change; beads were printed upright at 100% infill so the infill pattern did not bias the bending and the layer ridges added interfacial friction, raising holding torque at a given tension. Related joint-level tendon stiffening in the library: blk_tendon_driven_finger_with_jamming_sheath, blk_balanced_two_tendon_stiffness_control. print_scale_mm: 20 mm is the printed bead length, 60 mm is a two-phalanx finger at the human-anatomy scale the source adopts. Fetched arXiv HTML contained only site boilerplate, no instructions.
