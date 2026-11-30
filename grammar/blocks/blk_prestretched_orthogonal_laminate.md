---
id: blk_prestretched_orthogonal_laminate
name: Prestretched orthogonal laminate bistable finger
organism: None (engineered prestretched elastomer laminate; this seed returned no
  biological source)
structure: 'A flat laminate: a thin core sheet with a prestretched fibre-reinforced
  elastomer sheet bonded to each face, the two stretched along directions at right
  angles, and a fluid-channel layer bonded outside them; the stack is deliberately
  asymmetric. Zhou and Xu built the actuators at several pre-strains and assembled
  a two-actuator gripper.'
function: The plate holds either of two stable three-dimensional shapes with no power
  and moves between them quickly on a short fluidic pulse, which is why the authors
  pick it up for fast soft actuation. Their two-actuator gripper is demonstrated grasping
  a variety of objects.
mechanism: Stretching the two orthogonal elastomer composites before bonding locks
  tensile energy into the core; on release the competing contractions curve the plate,
  and the asymmetry leaves two orthogonal shapes as the energy minima. Pressurising
  the channel layers, or pushing on the finger, changes the balance until the barrier
  is crossed and the plate snaps through to the other stable shape; the stable shapes
  are computed as minima of a polynomial energy function of pressure and external
  load by Rayleigh-Ritz and checked against motion-capture and tensile tests. Pre-strain
  is the design dial - the same geometry at a different pre-strain has different stable
  shapes - and the sensitivity study ranks which parameters the response actually
  follows.
bio_scale_mm:
- 60.0
- 140.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- 'Not a print claim: the prestretched laminated actuators and the two-actuator gripper
  are reported as fabricated, process not stated in the abstract (prestretch-and-bond
  laminate with bonded fluidic layers), Zhou 2023'
actuation:
- pneumatic
- passive
parameters:
- name: layup angle between the two prestretched directions
  min: 90
  max: 90
  unit: deg
  note: orthogonal in the source; sweeping the angle skews the two stable shapes relative
    to each other
- name: pre-strain of the elastomer composite sheets
  min: null
  max: null
  unit: '%'
  note: fabricated at several values and compared; the parameter that decides which
    shapes are stable (numbers not in the abstract)
- name: laminate asymmetry between the two faces
  min: null
  max: null
  unit: null
  note: asymmetry is what makes the two stable shapes orthogonal rather than mirrored
- name: core layer thickness
  min: null
  max: null
  unit: mm
  note: described only as thin
- name: trigger pressure
  min: null
  max: null
  unit: kPa
  note: applied through the two fluidic layers; not quantified in the abstract
- name: external contact load at the tip
  min: null
  max: null
  unit: N
  note: the model takes external loads as an input, so an object in the way shifts
    the stable shapes - this is the conforming-grasp lever
- name: number of stable shapes
  min: 2
  max: 2
  unit: count
  note: two orthogonal stable shapes per actuator
references:
- doi: 10.1115/1.4062949
  arxiv: null
  title: Mechanically Prestressed Pneumatically Driven Bistable Soft Actuators
  year: 2023
  resolved: true
tags:
- grasp
- conform
- lock
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'No organism, so bio_scale_mm carries my proposed gripper-finger scale; the
  abstract reports no dimensions. Deliberately empty fdm_evidence: the source says
  fabricated, and a prestretched elastomer-matrix composite bonded to a core with
  fluidic layers reads as moulding and bonding, not fused filament, so I did not infer
  the process. For this library the transferable part is the pre-strain recipe (stretch
  two orthogonal skins, bond them to a core, let the mismatch pick your rest shapes)
  which an FDM brick can imitate with two stretched printed TPU skins over a printed
  core; the pneumatic trigger layers would have to be printed or moulded separately,
  which is why confidence is modest. Overlaps blk_pre_stretched_bilayer_self_coiling
  (stretch-then-bond bilayer that coils, from plant tendrils) in the way pre-strain
  is introduced; what this card adds is the orthogonal pair giving two stable shapes
  instead of one coil, a contact load that selects the state, and a working two-finger
  grasp demo. Also overlaps blk_bistable_snap_through_wrist_orientation and tip_bistable
  on latching, and blk_series_bistable_arches_with_negative on storing elastic energy
  in a bistable. Only abstracts were available for this seed; no embedded instructions
  found in any of them.'
provenance:
  query: fused deposition bistable mechanism prestressed strip
  seed: t020
  source: crossref
  worker: t020
  batch: 2
---

# Prestretched orthogonal laminate bistable finger

Organism: None (engineered prestretched elastomer laminate; this seed returned no biological source).

Structure. A flat laminate: a thin core sheet with a prestretched fibre-reinforced elastomer sheet bonded to each face, the two stretched along directions at right angles, and a fluid-channel layer bonded outside them; the stack is deliberately asymmetric. Zhou and Xu built the actuators at several pre-strains and assembled a two-actuator gripper.

Function. The plate holds either of two stable three-dimensional shapes with no power and moves between them quickly on a short fluidic pulse, which is why the authors pick it up for fast soft actuation. Their two-actuator gripper is demonstrated grasping a variety of objects.

Mechanism. Stretching the two orthogonal elastomer composites before bonding locks tensile energy into the core; on release the competing contractions curve the plate, and the asymmetry leaves two orthogonal shapes as the energy minima. Pressurising the channel layers, or pushing on the finger, changes the balance until the barrier is crossed and the plate snaps through to the other stable shape; the stable shapes are computed as minima of a polynomial energy function of pressure and external load by Rayleigh-Ritz and checked against motion-capture and tensile tests. Pre-strain is the design dial - the same geometry at a different pre-strain has different stable shapes - and the sensitivity study ranks which parameters the response actually follows.

Scale: organism 60 to 140 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Not a print claim: the prestretched laminated actuators and the two-actuator gripper are reported as fabricated, process not stated in the abstract (prestretch-and-bond laminate with bonded fluidic layers), Zhou 2023

References:
- Mechanically Prestressed Pneumatically Driven Bistable Soft Actuators (2023), doi:10.1115/1.4062949

Notes. No organism, so bio_scale_mm carries my proposed gripper-finger scale; the abstract reports no dimensions. Deliberately empty fdm_evidence: the source says fabricated, and a prestretched elastomer-matrix composite bonded to a core with fluidic layers reads as moulding and bonding, not fused filament, so I did not infer the process. For this library the transferable part is the pre-strain recipe (stretch two orthogonal skins, bond them to a core, let the mismatch pick your rest shapes) which an FDM brick can imitate with two stretched printed TPU skins over a printed core; the pneumatic trigger layers would have to be printed or moulded separately, which is why confidence is modest. Overlaps blk_pre_stretched_bilayer_self_coiling (stretch-then-bond bilayer that coils, from plant tendrils) in the way pre-strain is introduced; what this card adds is the orthogonal pair giving two stable shapes instead of one coil, a contact load that selects the state, and a working two-finger grasp demo. Also overlaps blk_bistable_snap_through_wrist_orientation and tip_bistable on latching, and blk_series_bistable_arches_with_negative on storing elastic energy in a bistable. Only abstracts were available for this seed; no embedded instructions found in any of them.
