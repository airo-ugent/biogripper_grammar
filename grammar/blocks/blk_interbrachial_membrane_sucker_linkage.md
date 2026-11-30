---
id: blk_interbrachial_membrane_sucker_linkage
name: Interbrachial membrane sucker linkage
organism: Stauroteuthis syrtensis (glowing sucker octopus), the umbrella-shaped dorsal
  and ventral membranes between adjacent arms plus the suctorial mouths on those arms
structure: Each arm pair is joined by an umbrella-shaped membrane, dorsal and ventral,
  whose spread and fold the animal controls; the arms themselves carry a modular array
  of cup-shaped suction discs with a protruded funnel-shaped mouth end. The robotic
  copy puts a rigid printed linkage in place of the membranes and silicone-cast suction
  discs in place of the suckers.
function: The membranes let the animal grasp prey of very different shapes and sizes;
  the gripper copy reports lifting flat objects, irregular objects, scattered objects,
  objects beyond its nominal grasping range and even a moving turtle, with tactile
  rather than visual confirmation of contact in turbid water.
mechanism: The printed linkage converts one drive into membrane-like spreading and
  closing of the finger, and that motion deforms the modular soft suction disc so
  its funnel mouth seats on the target; a pump inside the disc supplies the suction
  that then carries the load. On contact with a submerged object the local suctorial
  mouth arrays lock, which changes the flow inside them, and that flow change is read
  out as a tactile signal about the object - contact sensing without vision. Reported
  for both smooth and rough surfaces.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 3D-printed linkage mechanism driving modular silicone suction discs made by mould
  casting; the abstract names neither filament nor resin, so the process is unstated,
  Wu 2022
actuation:
- vacuum
- passive
- other
parameters:
- name: linkage_span_mm
  min: 40
  max: 90
  unit: mm
  note: proposed; the abstract gives no dimensions
- name: suction_disc_d_mm
  min: 25
  max: 60
  unit: mm
  note: proposed for one modular disc
- name: funnel_mouth_protrusion_mm
  min: 2
  max: 8
  unit: mm
  note: the 'protruded funnel-shaped end' that adapts to smooth and rough surfaces;
    no value given
- name: disc_module_count
  min: 1
  max: 4
  unit: count
  note: modularity is the point - swappable discs per finger
- name: linkage_lever_ratio
  min: 0.5
  max: 2
  unit: '-'
  note: proposed sweep for the membrane substitute
- name: flow_lock_channel_mm
  min: null
  max: null
  unit: mm
  note: NOT REPORTED; the sensing depends on a flow path that locks when the mouth
    array contacts an object
references:
- doi: 10.1002/advs.202104382
  arxiv: null
  title: Glowing Sucker Octopus (Stauroteuthis syrtensis)-Inspired Soft Robotic Gripper
    for Underwater Self-Adaptive Grasping and Sensing
  year: 2022
  resolved: true
tags:
- grasp
- capture
- reach
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'ABSTRACT-ONLY CARD: no text_file for this hit, so no measured force, flow
  or dimension is available - the gripper''s own size is unknown and print_scale_mm
  50-90 mm is my proposal for a linkage-and-disc finger module at wrist-to-finger
  scale (it drives a disc, so it must be stiffer and larger than a pad). The printable
  half (the linkage, PETG or PLA) is genuinely FDM-plausible at 0.5-0.6 confidence;
  the sealing half is cast silicone, so the whole brick is hybrid. OVERLAP: closest
  bricks are log_spiral / vertebra for the segment chain and pad_pocket for a sensing
  feature inside a fingertip; the flow-lock contact sensing is the novel part and
  has no library equivalent. ''reach'' tag is earned - objects beyond the nominal
  grasping range are reported. No FDM evidence: ''3D-printed linkage'' names no process,
  so per the brief it goes to other_print_evidence with the process flagged as unstated.
  No instruction-like content in the fetched abstract.'
provenance:
  query: octopus sucker 3D printed
  seed: c015
  source: openalex
  worker: c015
  batch: 4
---

# Interbrachial membrane sucker linkage

Organism: Stauroteuthis syrtensis (glowing sucker octopus), the umbrella-shaped dorsal and ventral membranes between adjacent arms plus the suctorial mouths on those arms.

Structure. Each arm pair is joined by an umbrella-shaped membrane, dorsal and ventral, whose spread and fold the animal controls; the arms themselves carry a modular array of cup-shaped suction discs with a protruded funnel-shaped mouth end. The robotic copy puts a rigid printed linkage in place of the membranes and silicone-cast suction discs in place of the suckers.

Function. The membranes let the animal grasp prey of very different shapes and sizes; the gripper copy reports lifting flat objects, irregular objects, scattered objects, objects beyond its nominal grasping range and even a moving turtle, with tactile rather than visual confirmation of contact in turbid water.

Mechanism. The printed linkage converts one drive into membrane-like spreading and closing of the finger, and that motion deforms the modular soft suction disc so its funnel mouth seats on the target; a pump inside the disc supplies the suction that then carries the load. On contact with a submerged object the local suctorial mouth arrays lock, which changes the flow inside them, and that flow change is read out as a tactile signal about the object - contact sensing without vision. Reported for both smooth and rough surfaces.

Scale: organism 20 to 80 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- 3D-printed linkage mechanism driving modular silicone suction discs made by mould casting; the abstract names neither filament nor resin, so the process is unstated, Wu 2022

References:
- Glowing Sucker Octopus (Stauroteuthis syrtensis)-Inspired Soft Robotic Gripper for Underwater Self-Adaptive Grasping and Sensing (2022), doi:10.1002/advs.202104382

Notes. ABSTRACT-ONLY CARD: no text_file for this hit, so no measured force, flow or dimension is available - the gripper's own size is unknown and print_scale_mm 50-90 mm is my proposal for a linkage-and-disc finger module at wrist-to-finger scale (it drives a disc, so it must be stiffer and larger than a pad). The printable half (the linkage, PETG or PLA) is genuinely FDM-plausible at 0.5-0.6 confidence; the sealing half is cast silicone, so the whole brick is hybrid. OVERLAP: closest bricks are log_spiral / vertebra for the segment chain and pad_pocket for a sensing feature inside a fingertip; the flow-lock contact sensing is the novel part and has no library equivalent. 'reach' tag is earned - objects beyond the nominal grasping range are reported. No FDM evidence: '3D-printed linkage' names no process, so per the brief it goes to other_print_evidence with the process flagged as unstated. No instruction-like content in the fetched abstract.
