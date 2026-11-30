---
id: blk_miura_waterbomb_bistable_pneumatic_snap
name: Miura-Waterbomb bistable pneumatic snap actuator
organism: none; hybrid Miura-ori and Waterbomb crease shell used as a gripper actuator
  body
structure: A folding shell whose crease pattern mixes Miura-ori and Waterbomb tiles,
  driven by air pressure and coupled to interchangeable end-effectors through 3D-printed
  quick couplings, so one body serves a gripper, a suction head or a locomotion foot.
  It is built to take high-intensity duty that folded-film bistable robots do not.
function: 'For the device: one pressure step drives the shell past its instability
  and the snap closes the fingers passively in 0.15 s, after which the second stable
  state carries load; the multimodal gripper passively grasps and actively lifts 41
  times its own weight, and the same actuator walks a locomotion robot at 0.35 body
  lengths per second.'
mechanism: Pressure loads the hybrid crease shell until stored bending energy at the
  transition configuration exceeds the barrier between its two stable geometries,
  and the shell snaps through far faster than quasi-static inflation. Because the
  crease geometry sets that barrier, the trigger pressure is programmed by the Miura/Waterbomb
  mix and panel sizes rather than by control electronics, and the snap also latches
  the state so holding needs no continuous pressure.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Quick-change couplings for swapping gripper and locomotion accessories 3D printed,
  process and filament unstated in the abstract (Zheng 2025)
actuation:
- pneumatic
- passive
parameters:
- name: grasp_time_s
  min: 0.15
  max: 0.15
  unit: s
  note: passive grasp completed in 0.15 s - the snap time this class asks for
- name: payload_to_self_weight
  min: 41
  max: 41
  unit: '-'
  note: active lift of 41 times self-weight
- name: snap_pressure_kpa
  min: null
  max: null
  unit: kPa
  note: triggering pressure not reported in the abstract; no full text supplied for
    this hit
- name: hybrid_ratio
  min: 0.3
  max: 0.7
  unit: '-'
  note: proportion of Miura to Waterbomb tiles, my proposal as the tuning knob for
    snap threshold and stroke
- name: crease_t_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: printed living hinge able to survive pressure cycling, proposed
- name: stride_speed_bodylengths_s
  min: 0.35
  max: 0.35
  unit: body lengths/s
  note: same actuator driving a locomotion robot
references:
- doi: 10.1109/icarm65671.2025.11293529
  arxiv: null
  title: A Pneumatic Bistable Origami Actuator for Robotic Applications
  year: 2025
  resolved: true
- doi: 10.1002/adfm.202201891
  arxiv: null
  title: 'Inflatable Origami: Multimodal Deformation via Multistability'
  year: 2022
  resolved: true
- doi: 10.3389/fbioe.2020.00461
  arxiv: null
  title: Soft Pneumatic Gripper With a Tendon-Driven Soft Origami Pump
  year: 2020
  resolved: true
tags:
- grasp
- lock
- wrap
- stiffen
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract-level evidence only: this hit has no text_file, so no fabrication
  section was readable and the shell''s process and filament are unknown. Only the
  couplings are stated as 3D printed, without naming FDM, so fdm_evidence stays empty
  per the brief. Reported numbers: passive grasp in 0.15 s, active lift of 41 times
  self-weight, locomotion at 0.35 body lengths per second, hybrid Miura-ori plus Waterbomb
  pattern. No snap force, trigger pressure or energy barrier quoted. Confidence 0.5
  reflects FDM airtightness (creases are the leak path); I suggest a printed rigid
  shell with a bonded TPU crease film. Overlap: restates tip_bistable (flytrap snap)
  with a pneumatic trigger and adds a measured snap time, which is why the brief allows
  it. Kim and Cha 2020 supplies this seed''s hose-free alternative, a tendon-squeezed
  Kresling pump: 200 um PP film plus 60 um Kapton rolled to H = 40 mm, 13.2 mm height
  variation, 0.25 Hz cycling, resonance near 3 Hz, pressure onset only after 8 mm
  and rising steeply past 12 mm, 70 mm silicone fingers cast in a 3D-printed mould,
  and cited-literature blocking forces of 1.6767 N at 262.4 kPa and 0.5543 N at 48
  kPa modulus (not their own measurement); their mould printer used VisiJet material,
  so nothing in that paper is FDM.'
provenance:
  query: bistable origami gripper printed
  seed: s018
  source: openalex
  worker: s018
  batch: 4
---

# Miura-Waterbomb bistable pneumatic snap actuator

Organism: none; hybrid Miura-ori and Waterbomb crease shell used as a gripper actuator body.

Structure. A folding shell whose crease pattern mixes Miura-ori and Waterbomb tiles, driven by air pressure and coupled to interchangeable end-effectors through 3D-printed quick couplings, so one body serves a gripper, a suction head or a locomotion foot. It is built to take high-intensity duty that folded-film bistable robots do not.

Function. For the device: one pressure step drives the shell past its instability and the snap closes the fingers passively in 0.15 s, after which the second stable state carries load; the multimodal gripper passively grasps and actively lifts 41 times its own weight, and the same actuator walks a locomotion robot at 0.35 body lengths per second.

Mechanism. Pressure loads the hybrid crease shell until stored bending energy at the transition configuration exceeds the barrier between its two stable geometries, and the shell snaps through far faster than quasi-static inflation. Because the crease geometry sets that barrier, the trigger pressure is programmed by the Miura/Waterbomb mix and panel sizes rather than by control electronics, and the snap also latches the state so holding needs no continuous pressure.

Scale: organism 30 to 80 mm; proposed brick 35 to 80 mm.

Other print evidence (not FDM):
- Quick-change couplings for swapping gripper and locomotion accessories 3D printed, process and filament unstated in the abstract (Zheng 2025)

References:
- A Pneumatic Bistable Origami Actuator for Robotic Applications (2025), doi:10.1109/icarm65671.2025.11293529
- Inflatable Origami: Multimodal Deformation via Multistability (2022), doi:10.1002/adfm.202201891
- Soft Pneumatic Gripper With a Tendon-Driven Soft Origami Pump (2020), doi:10.3389/fbioe.2020.00461

Notes. Abstract-level evidence only: this hit has no text_file, so no fabrication section was readable and the shell's process and filament are unknown. Only the couplings are stated as 3D printed, without naming FDM, so fdm_evidence stays empty per the brief. Reported numbers: passive grasp in 0.15 s, active lift of 41 times self-weight, locomotion at 0.35 body lengths per second, hybrid Miura-ori plus Waterbomb pattern. No snap force, trigger pressure or energy barrier quoted. Confidence 0.5 reflects FDM airtightness (creases are the leak path); I suggest a printed rigid shell with a bonded TPU crease film. Overlap: restates tip_bistable (flytrap snap) with a pneumatic trigger and adds a measured snap time, which is why the brief allows it. Kim and Cha 2020 supplies this seed's hose-free alternative, a tendon-squeezed Kresling pump: 200 um PP film plus 60 um Kapton rolled to H = 40 mm, 13.2 mm height variation, 0.25 Hz cycling, resonance near 3 Hz, pressure onset only after 8 mm and rising steeply past 12 mm, 70 mm silicone fingers cast in a 3D-printed mould, and cited-literature blocking forces of 1.6767 N at 262.4 kPa and 0.5543 N at 48 kPa modulus (not their own measurement); their mould printer used VisiJet material, so nothing in that paper is FDM.
