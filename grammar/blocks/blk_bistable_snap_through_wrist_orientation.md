---
id: blk_bistable_snap_through_wrist_orientation
name: Bistable snap-through wrist orientation latch
organism: None (engineered compliant bistable, worn at the Homo sapiens wrist)
structure: A pre-buckled flexure shell printed as one piece, curved to wrap a limb,
  with two stable states separated by a snap-through. In the source the shell was
  inverse-designed from a LiDAR scan of a synthetic arm built to imitate a human wrist,
  sized by a deep network trained on a pseudo-rigid-body model.
function: Holds either of two poses with no power and dissipates oscillation energy
  each time it snaps, cutting tremor power by up to 87% at only 27 g. As a brick it
  would click a wipe pad between two preset attitudes (flat for a tile, angled for
  a bowl or an inside corner) and stay there without continuous actuator current.
mechanism: The structure has two elastic energy minima whose barrier is set by the
  flexure's end-shortening; past a critical load it jumps to the second minimum and
  stays there unaided. During the jump the flexing walls and moving mass bleed vibration
  energy, which is why attenuation and latch strength come from the same geometry.
  A pseudo-rigid-body model of rigid links with torsional springs predicts both states
  and the switch force, which is what made the inverse design cheap enough to train
  a network on.
bio_scale_mm:
- 45.0
- 80.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence:
- 3D-printed compliant bistable wrist shell (27 g, inverse-designed for stiffness
  and vibration attenuation, tested on a synthetic arm), process and material not
  stated in the abstract, Mohammadi 2025; framed by the authors as a route to 4D-printed
  orthoses
actuation:
- passive
- host_jaw
parameters:
- name: vibration_power_reduction_pct
  min: 0
  max: 87.11
  unit: '%'
  note: reported attenuation of tremor power in the printed device
- name: device_mass_g
  min: 27
  max: 27
  unit: g
  note: whole printed bistable shell
- name: stable_states
  min: 2
  max: 2
  unit: count
  note: two latched attitudes per part
- name: snap_angle_step_deg
  min: null
  max: null
  unit: deg
  note: my proposal is 15-45 deg between the latched pad attitudes; the source gives
    no angle
- name: switch_force_N
  min: null
  max: null
  unit: N
  note: critical snap-through load; inverse-design target in the paper, value not
    in the abstract
- name: prebuckle_rise_mm
  min: null
  max: null
  unit: mm
  note: out-of-plane initial rise of the flexure, the main knob for whether bistility
    exists at all in a printed part
- name: stiffness_target_N_per_mm
  min: null
  max: null
  unit: N/mm
  note: optimised per user, ranges not published in the abstract
references:
- doi: 10.1016/j.jmbbm.2025.107006
  arxiv: null
  title: 3D-printed programmable bistable mechanisms for customized wearable devices
    in tremor attenuation.
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: same snap-through physics as `tip_bistable` (Venus flytrap), so the
  curator will probably call this a merge - its only new content is evidence at mount/wrist
  scale, a mass/attenuation datapoint, and the pseudo-rigid-body plus inverse-design
  route for setting the switch force. Weaknesses: single reference, abstract only
  (I did not read the full text; it is not open-access here), no process or material
  stated, and no dimensions, so both scale fields are my proposal, not source-reported.
  Print risk: snap-through needs tight control of flexure thickness, so expect part-to-part
  scatter in FDM; PLA or PETG is the likelier filament to actually show two stable
  states, TPU 95A may just be soft. Non-biological card, flagged as above.'
provenance:
  query: spherical compliant mechanism 3D printed
  seed: s158
  source: s2
  worker: s158
  batch: 1
---

# Bistable snap-through wrist orientation latch

Organism: None (engineered compliant bistable, worn at the Homo sapiens wrist).

Structure. A pre-buckled flexure shell printed as one piece, curved to wrap a limb, with two stable states separated by a snap-through. In the source the shell was inverse-designed from a LiDAR scan of a synthetic arm built to imitate a human wrist, sized by a deep network trained on a pseudo-rigid-body model.

Function. Holds either of two poses with no power and dissipates oscillation energy each time it snaps, cutting tremor power by up to 87% at only 27 g. As a brick it would click a wipe pad between two preset attitudes (flat for a tile, angled for a bowl or an inside corner) and stay there without continuous actuator current.

Mechanism. The structure has two elastic energy minima whose barrier is set by the flexure's end-shortening; past a critical load it jumps to the second minimum and stays there unaided. During the jump the flexing walls and moving mass bleed vibration energy, which is why attenuation and latch strength come from the same geometry. A pseudo-rigid-body model of rigid links with torsional springs predicts both states and the switch force, which is what made the inverse design cheap enough to train a network on.

Scale: organism 45 to 80 mm; proposed brick 45 to 80 mm.

Other print evidence (not FDM):
- 3D-printed compliant bistable wrist shell (27 g, inverse-designed for stiffness and vibration attenuation, tested on a synthetic arm), process and material not stated in the abstract, Mohammadi 2025; framed by the authors as a route to 4D-printed orthoses

References:
- 3D-printed programmable bistable mechanisms for customized wearable devices in tremor attenuation. (2025), doi:10.1016/j.jmbbm.2025.107006

Notes. Overlap: same snap-through physics as `tip_bistable` (Venus flytrap), so the curator will probably call this a merge - its only new content is evidence at mount/wrist scale, a mass/attenuation datapoint, and the pseudo-rigid-body plus inverse-design route for setting the switch force. Weaknesses: single reference, abstract only (I did not read the full text; it is not open-access here), no process or material stated, and no dimensions, so both scale fields are my proposal, not source-reported. Print risk: snap-through needs tight control of flexure thickness, so expect part-to-part scatter in FDM; PLA or PETG is the likelier filament to actually show two stable states, TPU 95A may just be soft. Non-biological card, flagged as above.
