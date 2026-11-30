---
id: blk_joint_cartridge_with_band_and_encoder
name: Joint cartridge with band and encoder
organism: Homo sapiens (finger joint capsule and muscle-tendon unit)
structure: 'In the finger, passive joint stiffness comes from the muscle-tendon units,
  the joint capsule and the surrounding tissue rather than from any dedicated spring.
  Li''s printed finger turns that into hardware: at every joint axis a printed holder
  carries a rubber band across the axis, a shaft extender protrudes for coupling an
  external torque sensor, and an absolute magnet encoder reads the axis directly.'
function: The band sets the joint's return torque and is swapped to change it, so
  a printed finger gets tunable compliance without a second actuator. Sensing at the
  axis gives the tendon-excursion versus joint-angle relation needed to know what
  cord tension is actually delivering at the tip.
mechanism: 'Passive joint torque is written as a position-dependent elastic term plus
  velocity-dependent damping plus dry friction, each fitted with second-order polynomials
  from static and dynamic sweeps, while cord tension is converted to joint torque
  through the coupling (moment-arm) matrix. Because those viscoelastic terms dominate
  the finger''s own inertia, changing the band changes grasp behaviour more than changing
  mass, which is why the holder is a cartridge and not a fixed layup. The brick is
  the knuckle body itself: servo shaft, on-axis magnet, and a slot that takes a band
  of chosen stiffness.'
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- index finger body with joint shafts, encoder mounts and rubber-band holder, based
  on the Dexmart hand design, 3D-printed (process and filament unstated), Li 2024
actuation:
- passive
- tendon
- servo
parameters:
- name: tendon pre-tension
  min: 2
  max: 2
  unit: N
  note: used at the start of coupling-matrix identification to avoid slacking, Li
    2024
- name: tendon force range
  min: 0
  max: 15
  unit: N
  note: discrete tension levels applied per tendon, Li 2024
- name: joint sweep step
  min: 10
  max: 10
  unit: deg
  note: sampled positions flexion to extension in the static identification phase,
    Li 2024
- name: on-axis joint encoder
  min: null
  max: null
  unit: null
  note: AA5048B absolute magnetic encoder plus magnet at each joint axis, Li 2024
- name: joint readout rate
  min: 1000
  max: 1000
  unit: Hz
  note: custom EtherCAT slave (ARM Cortex-M4F, LAN9253) streaming joint positions
    at 1 kHz, Li 2024
- name: viscoelastic torque fit order
  min: 2
  max: 2
  unit: polynomial order
  note: elastic and static friction torque as 2nd-order polynomials, Li 2024
- name: interchangeable band stiffness
  min: null
  max: null
  unit: null
  note: stiffness is modified by changing the rubber band; no numeric range reported,
    Li 2024
- name: moment-arm fit order
  min: 4
  max: 4
  unit: polynomial order
  note: tendon excursion versus joint angle, Li 2024
references:
- doi: 10.1109/iros58592.2024.10801538
  arxiv: '2408.13044'
  title: Identification and validation of the dynamic model of a tendon-driven anthropomorphic
    finger
  year: 2024
  resolved: true
- doi: 10.3390/biomimetics9030151
  arxiv: null
  title: Anatomically-Inspired Robotic Finger with SMA Tendon Actuation for Enhanced
    Biomimetic Functionality
  year: 2024
  resolved: true
- doi: 10.1155/joro/9079725
  arxiv: null
  title: Design and Experimental Characterization of a Tendon-Driven Anthropomorphic
    Finger With Adaptive Compliance
  year: 2026
  resolved: true
tags:
- grasp
- stiffen
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: direct input to bricks `dxl_joint` and `dxl_wrist` (both pending_drawing,
  class dynamixel-integrated joints). It contributes three print features to a knuckle:
  an on-axis absolute encoder bore, a slot for an interchangeable elastic band, and
  a shaft extender for characterising the joint before it is committed. Li 2024 reports
  only ''3D-printed'', never filament or process, so this is in other_print_evidence,
  not fdm_evidence. The claim that joint viscoelasticity dominates rigid-body dynamics
  is Li''s citation of others (their ref 15), not their own measurement. Bakos 2026
  reaches similar adaptive compliance with a pneumatic muscle instead of a band (abstract
  only), so the band cartridge is the FDM-friendly branch. bio_scale_mm is the joint-plus-capsule
  complex scaled from the human finger, not a reported number.'
provenance:
  query: anthropomorphic finger servo tendon combined actuation
  seed: s174
  source: s2
  worker: s174
  batch: 1
---

# Joint cartridge with band and encoder

Organism: Homo sapiens (finger joint capsule and muscle-tendon unit).

Structure. In the finger, passive joint stiffness comes from the muscle-tendon units, the joint capsule and the surrounding tissue rather than from any dedicated spring. Li's printed finger turns that into hardware: at every joint axis a printed holder carries a rubber band across the axis, a shaft extender protrudes for coupling an external torque sensor, and an absolute magnet encoder reads the axis directly.

Function. The band sets the joint's return torque and is swapped to change it, so a printed finger gets tunable compliance without a second actuator. Sensing at the axis gives the tendon-excursion versus joint-angle relation needed to know what cord tension is actually delivering at the tip.

Mechanism. Passive joint torque is written as a position-dependent elastic term plus velocity-dependent damping plus dry friction, each fitted with second-order polynomials from static and dynamic sweeps, while cord tension is converted to joint torque through the coupling (moment-arm) matrix. Because those viscoelastic terms dominate the finger's own inertia, changing the band changes grasp behaviour more than changing mass, which is why the holder is a cartridge and not a fixed layup. The brick is the knuckle body itself: servo shaft, on-axis magnet, and a slot that takes a band of chosen stiffness.

Scale: organism 10 to 25 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- index finger body with joint shafts, encoder mounts and rubber-band holder, based on the Dexmart hand design, 3D-printed (process and filament unstated), Li 2024

References:
- Identification and validation of the dynamic model of a tendon-driven anthropomorphic finger (2024), doi:10.1109/iros58592.2024.10801538
- Anatomically-Inspired Robotic Finger with SMA Tendon Actuation for Enhanced Biomimetic Functionality (2024), doi:10.3390/biomimetics9030151
- Design and Experimental Characterization of a Tendon-Driven Anthropomorphic Finger With Adaptive Compliance (2026), doi:10.1155/joro/9079725

Notes. Overlap: direct input to bricks `dxl_joint` and `dxl_wrist` (both pending_drawing, class dynamixel-integrated joints). It contributes three print features to a knuckle: an on-axis absolute encoder bore, a slot for an interchangeable elastic band, and a shaft extender for characterising the joint before it is committed. Li 2024 reports only '3D-printed', never filament or process, so this is in other_print_evidence, not fdm_evidence. The claim that joint viscoelasticity dominates rigid-body dynamics is Li's citation of others (their ref 15), not their own measurement. Bakos 2026 reaches similar adaptive compliance with a pneumatic muscle instead of a band (abstract only), so the band cartridge is the FDM-friendly branch. bio_scale_mm is the joint-plus-capsule complex scaled from the human finger, not a reported number.
