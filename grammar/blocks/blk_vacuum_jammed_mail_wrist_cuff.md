---
id: blk_vacuum_jammed_mail_wrist_cuff
name: Vacuum-jammed mail wrist cuff
organism: Homo sapiens (the radiocarpal joint the glove braces, in Parkinson's disease
  and essential tremor)
structure: A sleeve of tunable-stiffness chain mail fabric wrapped around a joint
  and sealed inside its own bag, light enough to be worn - 92 g for the whole glove.
  Mail is the same interlocked 3D-printed grain family as the flat sheet version,
  laid circumferentially so the cuff spans the joint it controls.
function: 'In the soft state the wearer moves the wrist freely; pumping the bag to
  a jammed state suppresses tremor in two directions, 74.86 +/- 5.52% in flexion-extension
  and 66.80 +/- 15.47% in adduction-abduction. For the library this is the stiffness-switching
  version of a wrist brick: free compliance while positioning, a rigid coupler while
  loading.'
mechanism: Negative pressure in the bag loads the interlocked grains together, and
  geometric interlocking plus contact friction between non-convex links converts a
  drapable sleeve into a beam that resists bending about either wrist axis. The transition
  is reversible and holds its stiff state with the pump off, so only the switch costs
  energy. A tunable-stiffness cuff is the same element as the mail skin, only rolled
  into a cylinder over a joint.
bio_scale_mm:
- 140.0
- 190.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- tunable stiffness glove structured fabrics, 3D printed, process and material not
  stated in the abstract, Chen 2024
actuation:
- pneumatic
- passive
parameters:
- name: cuff band length
  min: null
  max: null
  unit: mm
  note: Chen 2024 gives no cuff dimension; only the 92 g glove mass is reported
- name: device mass
  min: 92
  max: 92
  unit: g
  note: whole glove, Chen 2024 abstract - the mass budget a gripper cuff must stay
    inside
- name: grain size adopted from the same fabric family
  min: 6
  max: 10
  unit: mm
  note: not stated by Chen 2024; 6-10 mm is what Rustighi 2025 prints for this mail
- name: confinement vacuum pressure
  min: 5
  max: 80
  unit: kPa
  note: range used for this fabric family (Rustighi 2025); Chen 2024 says negative
    pressure without a level
- name: mail plies in the cuff wall
  min: 2
  max: 2
  unit: layers
  note: 'inferred: Zhao & Wang 2023 place two fabric pieces per palm; Chen 2024 does
    not state a count'
- name: directions stiffened
  min: 2
  max: 2
  unit: dof
  note: flexion-extension and adduction-abduction, i.e. the two axes of a cross-axis
    flexure wrist
- name: attenuation, flexion-extension
  min: 69.3
  max: 80.4
  unit: '%'
  note: 74.86 +/- 5.52% from Chen 2024, min/max = mean +/- sd
- name: attenuation, adduction-abduction
  min: 51.3
  max: 82.3
  unit: '%'
  note: 66.80 +/- 15.47% from Chen 2024, min/max = mean +/- sd
references:
- doi: 10.1109/iros58592.2024.10801707
  arxiv: null
  title: Tunable Stiffness Glove for Tremor Suppression Based on 3D Printed Structured
    Fabrics
  year: 2024
  resolved: true
- doi: 10.7712/150125.13712.303005
  arxiv: null
  title: A MODELING STUDY OF ELASTIC PROPERTIES OF STRUCTURED FABRICS UNDER VACUUM
    PRESSURE
  year: 2025
  resolved: true
- doi: 10.1109/lra.2023.3266667
  arxiv: null
  title: A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- lock
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: mechanism is the mail jamming of blk_vacuum_jammed_interlocked_printed_fabric,
  but the geometry is a closed cuff over a two-axis joint rather than a flat palm
  shell, so it competes with the wrist family instead - relevant to wrist, wrist_cross_flexure
  and wrist_waterbomb, and to jamming_string for a lockable joint. Chen 2024 was read
  from its abstract only; the grain geometry, layer count, bag and print process are
  not in it, so those fields borrow from Zhao & Wang 2023 and Rustighi 2025 and say
  so. bio_scale_mm 140-190 mm is my own estimate of an adult wrist band circumference
  - the paper reports human trials but no dimension; print_scale_mm 60-120 mm is the
  printed-cuff proposal for a cobot wrist. Verified by three-point bending plus IMU
  and EMG in the source, which is the test rig I would reuse.'
provenance:
  query: 3D printed chain mail structured fabric tunable stiffness
  seed: r039
  source: openalex
  worker: r039
  batch: 2
---

# Vacuum-jammed mail wrist cuff

Organism: Homo sapiens (the radiocarpal joint the glove braces, in Parkinson's disease and essential tremor).

Structure. A sleeve of tunable-stiffness chain mail fabric wrapped around a joint and sealed inside its own bag, light enough to be worn - 92 g for the whole glove. Mail is the same interlocked 3D-printed grain family as the flat sheet version, laid circumferentially so the cuff spans the joint it controls.

Function. In the soft state the wearer moves the wrist freely; pumping the bag to a jammed state suppresses tremor in two directions, 74.86 +/- 5.52% in flexion-extension and 66.80 +/- 15.47% in adduction-abduction. For the library this is the stiffness-switching version of a wrist brick: free compliance while positioning, a rigid coupler while loading.

Mechanism. Negative pressure in the bag loads the interlocked grains together, and geometric interlocking plus contact friction between non-convex links converts a drapable sleeve into a beam that resists bending about either wrist axis. The transition is reversible and holds its stiff state with the pump off, so only the switch costs energy. A tunable-stiffness cuff is the same element as the mail skin, only rolled into a cylinder over a joint.

Scale: organism 140 to 190 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- tunable stiffness glove structured fabrics, 3D printed, process and material not stated in the abstract, Chen 2024

References:
- Tunable Stiffness Glove for Tremor Suppression Based on 3D Printed Structured Fabrics (2024), doi:10.1109/iros58592.2024.10801707
- A MODELING STUDY OF ELASTIC PROPERTIES OF STRUCTURED FABRICS UNDER VACUUM PRESSURE (2025), doi:10.7712/150125.13712.303005
- A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667

Notes. OVERLAP: mechanism is the mail jamming of blk_vacuum_jammed_interlocked_printed_fabric, but the geometry is a closed cuff over a two-axis joint rather than a flat palm shell, so it competes with the wrist family instead - relevant to wrist, wrist_cross_flexure and wrist_waterbomb, and to jamming_string for a lockable joint. Chen 2024 was read from its abstract only; the grain geometry, layer count, bag and print process are not in it, so those fields borrow from Zhao & Wang 2023 and Rustighi 2025 and say so. bio_scale_mm 140-190 mm is my own estimate of an adult wrist band circumference - the paper reports human trials but no dimension; print_scale_mm 60-120 mm is the printed-cuff proposal for a cobot wrist. Verified by three-point bending plus IMU and EMG in the source, which is the test rig I would reuse.
