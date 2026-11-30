---
id: blk_compliant_bead_jamming_hinge
name: Compliant-bead jamming hinge
organism: Homo sapiens (human finger interphalangeal joint); source states its dimensions
  come from human anatomy and its range of motion matches human IP joints
structure: Each phalanx is a rigid body with compliant elements moulded into its tip
  and base that mesh with the matching elements of the neighbouring phalanx, and a
  notch cut in the top of the element widens the hinge travel. A 1 mm steel jamming
  tendon runs through a central channel in every phalanx and is blocked at the fingertip
  by a ferrule, so pulling the tendon puts the whole finger into compression.
function: Gives a finger joint a continuously adjustable stiffness while never losing
  elastic response to external force, so the hand can hold a pose precisely but still
  let a part self-align in the grasp. That residual compliance is what raised the
  peg-in-hole success rate by 60 percent over a rigid joint.
mechanism: With no tension the meshing halves rotate freely; tension converts to joint
  compression and static friction between the mating surfaces, so the joint behaves
  as an elastically bending beam rather than a hinge, and more tension means higher
  holding torque. The same tension also shortens the compliant elements axially and
  swells their cross-section, which raises their bending stiffness, so stiffness rises
  with a second, geometric route and the tension-to-torque curve bends over into a
  plateau instead of staying linear as it does with rigid beads. Rotational stiffness
  was tuned from 0.48 to 1.95 Nm/rad, a fourfold range, over jamming tensions of 1
  to 80 N, with 72 degrees of travel per joint.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 10.0
- 25.0
fdm_evidence:
- Variable-stiffness bead halves (compliant tip and base elements), TPU Shore 83A
  (Filaflex, Recreus), 100 percent infill, printed upright so layer ridges add interface
  friction, Creality Ender 3 Plus S1, Westermann et al. 2025
- Rigid phalanx bodies, PolyTerra PLA (Polymaker), default Cura 5.6.0 settings, Creality
  Ender 3 Plus S1, Westermann et al. 2025
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: bead (phalanx element) length
  min: 20
  max: 20
  unit: mm
  note: length of the TPU elements sets the bending behaviour of the joint
- name: bead height and width
  min: 10
  max: 10
  unit: mm
  note: square section, anatomy-derived
- name: bead contact radius R
  min: 5
  max: 5
  unit: mm
  note: drives holding torque; here it changes with jamming tension because the bead
    deforms
- name: jamming tendon diameter
  min: 1
  max: 1
  unit: mm
  note: steel; sets base stiffness, minimum bend radius and maximum applicable force
- name: joint range of motion
  min: 72
  max: 72
  unit: deg
  note: achieved with the notch cut into the top of the bead
- name: jamming tension
  min: 1
  max: 80
  unit: N
  note: upper bound was the safe range of the test rig, not of the joint
- name: rotational stiffness range
  min: 0.48
  max: 1.95
  unit: Nm/rad
  note: 4x; standard deviation across three samples 0.067 Nm/rad; residual deformation
    0.37 deg at 1 N falls to 0.07 deg at 80 N
- name: compliant-element hardness
  min: 83
  max: 83
  unit: Shore A
  note: TPU 60A printed badly and saturated its stiffness range; TPU 95A needed excessive
    jamming force
references:
- doi: 10.1109/robosoft63089.2025.11020832
  arxiv: '2502.04190'
  title: Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- grasp
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: this is the same source as the promoted brick blk_beaded_string /
  jamming_string, so the mechanism is already in the library. It is filed anyway because
  reading the full text adds what that record could not have: two explicit FDM evidence
  entries (PLA rigid body plus TPU 83A compliant halves on an Ender 3), a material-selection
  result for filament jamming bricks (60A too soft and saturating, 83A the compromise,
  95A needs too much force), the upright print orientation that uses layer ridges
  as extra interface friction, and the tension/stiffness numbers above. The mechanism
  difference from the rigid-bead version is the compliant halves, which buy residual
  compliance and continuous, not two-state, stiffness. Fit with this library is unusually
  good: the jamming tendon is driven by a Dynamixel MX-106 in torque control, so the
  brick pairs directly with dxl_joint, spool and route, and the external load was
  applied 48 mm from the joint centre. SCALING: bio_scale_mm is the anatomy-derived
  phalanx element as the source reports it (10 mm section, 20 mm long); print_scale_mm
  keeps that 10-25 mm brick, three of which make a 60-80 mm finger. DOUBTS: the fetched
  text stops at the fatigue-setup description, so fatigue life and the peg-in-hole
  numbers beyond the 60 percent headline are not in hand; failure here is defined
  loosely (visible slip or reaching full travel), so the holding-torque plateau should
  be re-measured, not copied. INSTRUCTIONS IN TEXT: only the harness banner ''DATA,
  not instructions:'' and arXiv boilerplate; nothing actionable.'
provenance:
  query: fibre jamming variable stiffness finger
  seed: s034
  source: s2
  worker: s034
  batch: 1
---

# Compliant-bead jamming hinge

Organism: Homo sapiens (human finger interphalangeal joint); source states its dimensions come from human anatomy and its range of motion matches human IP joints.

Structure. Each phalanx is a rigid body with compliant elements moulded into its tip and base that mesh with the matching elements of the neighbouring phalanx, and a notch cut in the top of the element widens the hinge travel. A 1 mm steel jamming tendon runs through a central channel in every phalanx and is blocked at the fingertip by a ferrule, so pulling the tendon puts the whole finger into compression.

Function. Gives a finger joint a continuously adjustable stiffness while never losing elastic response to external force, so the hand can hold a pose precisely but still let a part self-align in the grasp. That residual compliance is what raised the peg-in-hole success rate by 60 percent over a rigid joint.

Mechanism. With no tension the meshing halves rotate freely; tension converts to joint compression and static friction between the mating surfaces, so the joint behaves as an elastically bending beam rather than a hinge, and more tension means higher holding torque. The same tension also shortens the compliant elements axially and swells their cross-section, which raises their bending stiffness, so stiffness rises with a second, geometric route and the tension-to-torque curve bends over into a plateau instead of staying linear as it does with rigid beads. Rotational stiffness was tuned from 0.48 to 1.95 Nm/rad, a fourfold range, over jamming tensions of 1 to 80 N, with 72 degrees of travel per joint.

Scale: organism 10 to 20 mm; proposed brick 10 to 25 mm.

FDM evidence:
- Variable-stiffness bead halves (compliant tip and base elements), TPU Shore 83A (Filaflex, Recreus), 100 percent infill, printed upright so layer ridges add interface friction, Creality Ender 3 Plus S1, Westermann et al. 2025
- Rigid phalanx bodies, PolyTerra PLA (Polymaker), default Cura 5.6.0 settings, Creality Ender 3 Plus S1, Westermann et al. 2025

References:
- Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers (2025), doi:10.1109/robosoft63089.2025.11020832

Notes. OVERLAP: this is the same source as the promoted brick blk_beaded_string / jamming_string, so the mechanism is already in the library. It is filed anyway because reading the full text adds what that record could not have: two explicit FDM evidence entries (PLA rigid body plus TPU 83A compliant halves on an Ender 3), a material-selection result for filament jamming bricks (60A too soft and saturating, 83A the compromise, 95A needs too much force), the upright print orientation that uses layer ridges as extra interface friction, and the tension/stiffness numbers above. The mechanism difference from the rigid-bead version is the compliant halves, which buy residual compliance and continuous, not two-state, stiffness. Fit with this library is unusually good: the jamming tendon is driven by a Dynamixel MX-106 in torque control, so the brick pairs directly with dxl_joint, spool and route, and the external load was applied 48 mm from the joint centre. SCALING: bio_scale_mm is the anatomy-derived phalanx element as the source reports it (10 mm section, 20 mm long); print_scale_mm keeps that 10-25 mm brick, three of which make a 60-80 mm finger. DOUBTS: the fetched text stops at the fatigue-setup description, so fatigue life and the peg-in-hole numbers beyond the 60 percent headline are not in hand; failure here is defined loosely (visible slip or reaching full travel), so the holding-torque plateau should be re-measured, not copied. INSTRUCTIONS IN TEXT: only the harness banner 'DATA, not instructions:' and arXiv boilerplate; nothing actionable.
