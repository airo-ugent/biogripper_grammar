---
id: blk_heated_coil_contractile_element_per
name: Heated coil contractile element per finger
organism: None named by the sources - resistively heated coil actuators (custom coiled
  shape-memory alloy, twisted-and-coiled polymer) driving a printed hand (engineering
  mechanism)
structure: 'One coil of fine wire per finger is the whole actuator: custom-made coiled
  SMA in the 2020 build, twisted-and-coiled polymer muscles coiled from 160 um nichrome
  wire in the 2022 build, which also carries the muscles in a printed housing tank
  together with Peltier coolers. Neither abstract describes how the coil is anchored,
  routed or bonded to the printed finger.'
function: 'It bends the finger with nothing but a current: the coil shortens when
  Joule-heated and the elastic printed body re-extends it when it cools, so a digit
  needs no motor, gearbox, transmission or bearing on it, and the hand can grasp objects
  in the 55-81 mm width band up to 133 g.'
mechanism: 'Heating drives a phase change in the shape-memory alloy or untwists the
  polymer coil, so the wire contracts a small fraction of its length and that stroke
  becomes finger flexion against the joint''s elastic resistance; the return is done
  by the structure, not by a second actuator. The duty cycle is therefore a heat-transport
  problem: 0.125 Hz with no active cooling on the SMA hand, and only 0.01 Hz in air
  for the polymer coil, which water plus Peltier cooling raised to 0.056 Hz, at 7.82
  W average draw for the SMA hand.'
bio_scale_mm:
- 80.0
- 380.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Coiled SMA actuators on a TPU printed hand, additive process not named in the abstract,
  Deng and Tadesse 2020
- Twisted-and-coiled polymer muscles (160 um nichrome) on an ABS/TPU printed hand
  with a printed muscle housing tank, process not named in the abstract, Singh et
  al. 2022
actuation:
- sma
- other
- passive
parameters:
- name: coil_wire_diameter_um
  min: 160
  max: 160
  unit: um
  note: nichrome wire coiled into the polymer muscle (Singh 2022); the SMA wire gauge
    is not given
- name: cycling_frequency_Hz
  min: 0.01
  max: 0.125
  unit: Hz
  note: polymer coil in air 0.01, with water+Peltier 0.056 (Singh); SMA hand 0.125
    with no active cooling (Deng)
- name: mean_electrical_power_W
  min: 7.82
  max: 7.82
  unit: W
  note: average during grasping, SMA hand (Deng 2020)
- name: grasped_object_width_mm
  min: 55
  max: 81
  unit: mm
  note: grasp window reported by object size/weight category (Deng 2020)
- name: grasped_object_mass_g
  min: 0
  max: 133
  unit: g
  note: maximum payload (Deng 2020)
- name: coil_channel_length_mm
  min: 60
  max: 110
  unit: mm
  note: proposed; the contractile element spanned by one printed finger segment
- name: coil_channel_diameter_mm
  min: 1
  max: 4
  unit: mm
  note: proposed; printed bore or open channel that seats a coiled element, no source
    value
- name: cooling_mass_allowance_mm
  min: 0
  max: 25
  unit: mm
  note: proposed; printed clearance behind the finger for the water block or thermoelectric
    cooler that raised the duty cycle
references:
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
- doi: 10.21014/acta_imeko.v11i3.1269
  arxiv: null
  title: Twisted and coiled polymer muscle actuated soft 3D printed robotic hand with
    Peltier cooler for drug delivery in medical management
  year: 2022
  resolved: true
tags:
- grasp
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is an actuation architecture, not a new printable geometry,
  and it overlaps blk_muscle_tendon_series_elastic_joint (merged into brick dxl_joint),
  blk_twisted_string_tendon_muscle and blk_nylon_sma_fibre_array_muscle, all of which
  already hold the contractile-element-plus-elastic-return idea; the printed tendon-routing
  brick route is the routing home for it. Value added is measured numbers for the
  duty-cycle ceiling of an in-finger electrically heated element, which the library
  needs if it ever wants the grip to hold while the wrist sweeps: one element per
  finger, 0.01-0.125 Hz, 7.82 W, and the explicit result that cooling, not current,
  sets the rate. Honest weaknesses: actuation sma/other fails promotion criterion
  2 (no pneumatics, SMA or EAP), the printed part is the finger and channel rather
  than the mechanism named in the title, and neither abstract gives coil length, turns,
  pitch, current or strain, so bio_scale_mm [80, 380] is my estimate of the robotic
  contractile-element scale from a 380-425 mm hand and is not a source number. Both
  references are the same lab, so the two data points are one lineage. No embedded
  instruction found.'
provenance:
  query: low-cost 3D printed robotic hand servo actuated
  seed: v033
  source: crossref
  worker: v033
  batch: 2
---

# Heated coil contractile element per finger

Organism: None named by the sources - resistively heated coil actuators (custom coiled shape-memory alloy, twisted-and-coiled polymer) driving a printed hand (engineering mechanism).

Structure. One coil of fine wire per finger is the whole actuator: custom-made coiled SMA in the 2020 build, twisted-and-coiled polymer muscles coiled from 160 um nichrome wire in the 2022 build, which also carries the muscles in a printed housing tank together with Peltier coolers. Neither abstract describes how the coil is anchored, routed or bonded to the printed finger.

Function. It bends the finger with nothing but a current: the coil shortens when Joule-heated and the elastic printed body re-extends it when it cools, so a digit needs no motor, gearbox, transmission or bearing on it, and the hand can grasp objects in the 55-81 mm width band up to 133 g.

Mechanism. Heating drives a phase change in the shape-memory alloy or untwists the polymer coil, so the wire contracts a small fraction of its length and that stroke becomes finger flexion against the joint's elastic resistance; the return is done by the structure, not by a second actuator. The duty cycle is therefore a heat-transport problem: 0.125 Hz with no active cooling on the SMA hand, and only 0.01 Hz in air for the polymer coil, which water plus Peltier cooling raised to 0.056 Hz, at 7.82 W average draw for the SMA hand.

Scale: organism 80 to 380 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Coiled SMA actuators on a TPU printed hand, additive process not named in the abstract, Deng and Tadesse 2020
- Twisted-and-coiled polymer muscles (160 um nichrome) on an ABS/TPU printed hand with a printed muscle housing tank, process not named in the abstract, Singh et al. 2022

References:
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006
- Twisted and coiled polymer muscle actuated soft 3D printed robotic hand with Peltier cooler for drug delivery in medical management (2022), doi:10.21014/acta_imeko.v11i3.1269

Notes. Overlap: this is an actuation architecture, not a new printable geometry, and it overlaps blk_muscle_tendon_series_elastic_joint (merged into brick dxl_joint), blk_twisted_string_tendon_muscle and blk_nylon_sma_fibre_array_muscle, all of which already hold the contractile-element-plus-elastic-return idea; the printed tendon-routing brick route is the routing home for it. Value added is measured numbers for the duty-cycle ceiling of an in-finger electrically heated element, which the library needs if it ever wants the grip to hold while the wrist sweeps: one element per finger, 0.01-0.125 Hz, 7.82 W, and the explicit result that cooling, not current, sets the rate. Honest weaknesses: actuation sma/other fails promotion criterion 2 (no pneumatics, SMA or EAP), the printed part is the finger and channel rather than the mechanism named in the title, and neither abstract gives coil length, turns, pitch, current or strain, so bio_scale_mm [80, 380] is my estimate of the robotic contractile-element scale from a 380-425 mm hand and is not a source number. Both references are the same lab, so the two data points are one lineage. No embedded instruction found.
