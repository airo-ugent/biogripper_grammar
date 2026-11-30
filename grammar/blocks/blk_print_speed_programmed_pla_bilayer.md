---
id: blk_print_speed_programmed_pla_bilayer
name: Print-speed-programmed PLA bilayer finger
organism: none (4D-printed PLA bilayer; no organism named)
structure: A tweezer-like gripper of a printed housing that holds interchangeable
  actuator strips, each strip a PLA bilayer 30 mm long, 5 mm wide and 0.8 mm thick,
  the two layers printed with different pre-induced strain.
function: Heating in water releases the stored strain so the strips curl and the pair
  closes into a tweezer; as proof of concept it gripped and held a 2214.3 mg clip,
  about 2.94 times the mass of the gripper itself.
mechanism: 'Strain is written in during deposition by choosing the print speed of
  the active layer, so the two layers want different lengths and the strip bends when
  heating lets them relax unevenly through its thickness. Bending angle follows print
  speed rather than geometry: the active layers printed at 80 mm/s reached 87.56 degrees
  while 20 mm/s reached only 23.32 degrees, measured from video. The housing decouples
  shape from tool, so swapping a 30 mm strip re-sizes the gripper without reprinting
  it.'
bio_scale_mm:
- 0.8
- 30.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- Modular tweezer gripper housing and PLA bilayer actuators 30 by 5 by 0.8 mm printed
  by FDM with strain programmed by print speed, PLA, Chong et al. 2025
- Water-activated printed gripper holding a 2214.3 mg clip (about 2.94 times its own
  mass), PLA FDM, Chong et al. 2025
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: actuator strip length
  min: 30
  max: 30
  unit: mm
  note: designed length of the interchangeable actuator
- name: actuator strip width
  min: 5
  max: 5
  unit: mm
  note: as designed
- name: actuator strip thickness
  min: 0.8
  max: 0.8
  unit: mm
  note: bilayer total, each layer therefore sub-millimetre
- name: active layer print speed
  min: 20
  max: 80
  unit: mm/s
  note: 'the programming knob: speed sets frozen-in strain'
- name: bending angle after water activation
  min: 23.32
  max: 87.56
  unit: degrees
  note: 20 mm/s versus 80 mm/s active layers, measured in Kinovea
- name: held payload
  min: 2214.3
  max: 2214.3
  unit: mg
  note: a clip held by the gripper
- name: payload to gripper mass ratio
  min: 2.94
  max: 2.94
  unit: '-'
  note: as reported
- name: activation temperature
  min: null
  max: null
  unit: C
  note: heating in water releases the strain; the water temperature is not given in
    the abstract
references:
- doi: 10.1109/cspa64953.2025.10933036
  arxiv: null
  title: 4D Printing of a Modular Tweezer-Like Gripper
  year: 2025
  resolved: true
tags:
- grasp
- capture
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: blk_printed_pre_coiled_bilayer_strip and blk_pre_stretched_bilayer_self_coiling_tendril
  already hold the pre-strained bilayer mechanism, so this is a reference card, not
  a new brick; what it adds is a print-speed to bend-angle calibration pair (20 mm/s
  to 23.32 degrees, 80 mm/s to 87.56 degrees), the strip cross-section, and the interchangeable-actuator
  housing that this seed''s query was about. It is not a servo card: activation is
  one-shot thermal programming, so the brick value is the housing and strip split
  plus the strain-programming recipe, not cyclic grasping. Residual risk: frozen-in
  strain depends on slicer and hardware (nozzle temperature, cooling, flow), so the
  two angle points will not transfer between machines, and only PLA is evidenced -
  not TPU 95A or PETG. Abstract only; no full text was supplied for this hit.'
provenance:
  query: interchangeable printed fingers servo gripper modular
  seed: v029
  source: s2
  worker: v029
  batch: 2
---

# Print-speed-programmed PLA bilayer finger

Organism: none (4D-printed PLA bilayer; no organism named).

Structure. A tweezer-like gripper of a printed housing that holds interchangeable actuator strips, each strip a PLA bilayer 30 mm long, 5 mm wide and 0.8 mm thick, the two layers printed with different pre-induced strain.

Function. Heating in water releases the stored strain so the strips curl and the pair closes into a tweezer; as proof of concept it gripped and held a 2214.3 mg clip, about 2.94 times the mass of the gripper itself.

Mechanism. Strain is written in during deposition by choosing the print speed of the active layer, so the two layers want different lengths and the strip bends when heating lets them relax unevenly through its thickness. Bending angle follows print speed rather than geometry: the active layers printed at 80 mm/s reached 87.56 degrees while 20 mm/s reached only 23.32 degrees, measured from video. The housing decouples shape from tool, so swapping a 30 mm strip re-sizes the gripper without reprinting it.

Scale: organism 0.8 to 30 mm; proposed brick 30 to 60 mm.

FDM evidence:
- Modular tweezer gripper housing and PLA bilayer actuators 30 by 5 by 0.8 mm printed by FDM with strain programmed by print speed, PLA, Chong et al. 2025
- Water-activated printed gripper holding a 2214.3 mg clip (about 2.94 times its own mass), PLA FDM, Chong et al. 2025

References:
- 4D Printing of a Modular Tweezer-Like Gripper (2025), doi:10.1109/cspa64953.2025.10933036

Notes. Overlap: blk_printed_pre_coiled_bilayer_strip and blk_pre_stretched_bilayer_self_coiling_tendril already hold the pre-strained bilayer mechanism, so this is a reference card, not a new brick; what it adds is a print-speed to bend-angle calibration pair (20 mm/s to 23.32 degrees, 80 mm/s to 87.56 degrees), the strip cross-section, and the interchangeable-actuator housing that this seed's query was about. It is not a servo card: activation is one-shot thermal programming, so the brick value is the housing and strip split plus the strain-programming recipe, not cyclic grasping. Residual risk: frozen-in strain depends on slicer and hardware (nozzle temperature, cooling, flow), so the two angle points will not transfer between machines, and only PLA is evidenced - not TPU 95A or PETG. Abstract only; no full text was supplied for this hit.
