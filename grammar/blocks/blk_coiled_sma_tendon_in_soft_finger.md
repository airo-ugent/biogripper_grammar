---
id: blk_coiled_sma_tendon_in_soft_finger
name: Coiled SMA tendon in soft finger
organism: None reported (coiled shape-memory-alloy cord standing in for a muscle-tendon
  unit; the replicated appendage is a human hand)
structure: A whole soft hand printed as one flexible body, with the joint regions
  left compliant in the same print so the fingers bend there, and custom-wound shape-memory-alloy
  coils threaded as the contractile cords.
function: 'It closes the grasp without a servo, a gearbox or a hinge: the cord shortens
  when current heats it and the fingers grip, then the cord recovers as it cools.
  The published version grasped objects 55-81 mm wide up to 133 g, which is the payload
  class of a loaded cleaning pad.'
mechanism: Joule heating drives the alloy through its martensite-to-austenite transformation
  and the coil contracts, pulling the soft finger around its compliant zone. Recovery
  is by cooling against the load, and with no forced cooling that limits the rate
  to 0.125 Hz at an average 7.82 W. Because the compliant zones are part of the single
  print, no bearings, fasteners or assembly are needed between the actuator and the
  joint.
bio_scale_mm:
- 55.0
- 425.0
print_scale_mm:
- 80.0
- 170.0
fdm_evidence: []
other_print_evidence:
- soft hand body additively manufactured in flexible TPU so the joints flex without
  assembly, process not stated as fused filament in the abstract, Deng & Tadesse 2020
- one-piece soft-printed fingers with membrane-enclosed flexure joints, process not
  stated in the abstract, Mohammadi et al. 2020
actuation:
- sma
- tendon
- passive
parameters:
- name: printed appendage length
  min: 425
  max: 425
  unit: mm
  note: as built; over twice human scale, so the brick should be the scaled-down proof
- name: mass
  min: 235
  max: 235
  unit: g
  note: whole soft hand including coils
- name: graspable object width
  min: 55
  max: 81
  unit: mm
  note: ARAT-kit objects grasped
- name: payload
  min: 133
  max: 133
  unit: g
  note: heaviest object grasped
- name: cycling rate without active cooling
  min: 0.125
  max: 0.125
  unit: Hz
  note: 'the binding constraint: about one grasp every 8 s'
- name: average power
  min: 7.82
  max: 7.82
  unit: W
  note: during grasping, no forced cooling
- name: compliant joint-zone wall thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract; sweep wall thickness and hinge width, this is the brick's
    real design variable
- name: coil current inputs
  min: null
  max: null
  unit: A
  note: source shows time-domain force and displacement against different currents;
    values are in figures I did not have
references:
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
- doi: 10.1371/journal.pone.0232766
  arxiv: null
  title: A practical 3D-printed soft robotic prosthetic hand with multi-articulating
    capabilities
  year: 2020
  resolved: true
- doi: 10.1109/icra57385.2026.11697200
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_nylon_sma_fibre_array_muscle, blk_monolithic_compliant_jointed_soft_finger,
  blk_arthropod_arthrodial_membrane_hinge and the flexure brick. Kept for the numbers
  nobody else in the library carries for a printed soft hand: duty cycle, power, payload
  and object width envelope at hand scale. The TPU print is filed under other_print_evidence,
  not fdm_evidence, because the abstract says only ''additive manufacturing of flexible
  TPU'' and never names fused filament - the process must be confirmed from the full
  text before this becomes an FDM template claim. Main doubt for a cleaning gripper:
  0.125 Hz without active cooling is far too slow for wiping or brushing cycles, so
  the useful transferable part is the assembly-free single-print joint, and Mohammadi
  et al. 2020 (45,000 cycles, 21.5 N) is the stronger evidence for that geometry under
  cord drive. The 80-170 mm print scale is borrowed from the printed human-scale finger
  and palm-to-fingertip figures of Merritt et al. 2026 (third reference), not from
  the 425 mm prototype.'
provenance:
  query: low-cost anthropomorphic hand servo 3D printed
  seed: v046
  source: openalex
  worker: v046
  batch: 2
---

# Coiled SMA tendon in soft finger

Organism: None reported (coiled shape-memory-alloy cord standing in for a muscle-tendon unit; the replicated appendage is a human hand).

Structure. A whole soft hand printed as one flexible body, with the joint regions left compliant in the same print so the fingers bend there, and custom-wound shape-memory-alloy coils threaded as the contractile cords.

Function. It closes the grasp without a servo, a gearbox or a hinge: the cord shortens when current heats it and the fingers grip, then the cord recovers as it cools. The published version grasped objects 55-81 mm wide up to 133 g, which is the payload class of a loaded cleaning pad.

Mechanism. Joule heating drives the alloy through its martensite-to-austenite transformation and the coil contracts, pulling the soft finger around its compliant zone. Recovery is by cooling against the load, and with no forced cooling that limits the rate to 0.125 Hz at an average 7.82 W. Because the compliant zones are part of the single print, no bearings, fasteners or assembly are needed between the actuator and the joint.

Scale: organism 55 to 425 mm; proposed brick 80 to 170 mm.

Other print evidence (not FDM):
- soft hand body additively manufactured in flexible TPU so the joints flex without assembly, process not stated as fused filament in the abstract, Deng & Tadesse 2020
- one-piece soft-printed fingers with membrane-enclosed flexure joints, process not stated in the abstract, Mohammadi et al. 2020

References:
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006
- A practical 3D-printed soft robotic prosthetic hand with multi-articulating capabilities (2020), doi:10.1371/journal.pone.0232766
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), doi:10.1109/icra57385.2026.11697200

Notes. Overlaps blk_nylon_sma_fibre_array_muscle, blk_monolithic_compliant_jointed_soft_finger, blk_arthropod_arthrodial_membrane_hinge and the flexure brick. Kept for the numbers nobody else in the library carries for a printed soft hand: duty cycle, power, payload and object width envelope at hand scale. The TPU print is filed under other_print_evidence, not fdm_evidence, because the abstract says only 'additive manufacturing of flexible TPU' and never names fused filament - the process must be confirmed from the full text before this becomes an FDM template claim. Main doubt for a cleaning gripper: 0.125 Hz without active cooling is far too slow for wiping or brushing cycles, so the useful transferable part is the assembly-free single-print joint, and Mohammadi et al. 2020 (45,000 cycles, 21.5 N) is the stronger evidence for that geometry under cord drive. The 80-170 mm print scale is borrowed from the printed human-scale finger and palm-to-fingertip figures of Merritt et al. 2026 (third reference), not from the 425 mm prototype.
