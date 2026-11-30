---
id: blk_hornet_tarsus_cable_driven_chain_finger
name: Hornet tarsus cable-driven chain finger
organism: 'Vespa (hornet, Vespidae), tarsus: chain of tarsomeres flexed by one shared
  tendon, with ventral adhesive pads'
structure: A digit built as several loosely jointed segments in series, copied proportionally
  from a hornet tarsus, with a single cable running along the flexor side of all joints.
  A pulley-like boss sits proximal to the joint line and each joint carries a torsion
  spring; the ventral faces of the segments carry soft pads with an asymmetric sawtooth
  surface.
function: Lets one underactuated insect foot grip objects of very different size and
  shape and still adhere to varied surfaces, so the animal handles several tasks with
  a single mechanism.
mechanism: Pulling the one cable applies an off-axis force at every joint, so the
  chain curls from proximal to distal and wraps the object; the pulley multiplies
  the torque delivered to the joints. Release of the cable lets the per-joint torsion
  springs rebound the chain to its open posture without actuation. The sawtooth pads
  on the segment bellies add directional grip and hold on the wrapped object.
bio_scale_mm:
- 3.0
- 6.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: segments_per_digit
  min: 3
  max: 6
  unit: count
  note: chain of tarsomere-like links; the source copies a hornet tarsus at proportional
    scale but does not state the link count in the accessible text
- name: link_length_mm
  min: 8
  max: 25
  unit: mm
  note: proposed for a cobot fingertip-to-finger brick; source scale not reported
- name: tendon_offset_a
  min: 1
  max: 6
  unit: mm
  note: lateral offset of the cable from the joint pivot; larger offset trades travel
    for closing force
- name: pulley_torque_ratio
  min: 1.5
  max: 4
  unit: '-'
  note: the added pulley-like structure raises grasping torque; the ratio itself is
    not given in the accessible abstract
- name: joint_torsion_spring_free_length
  min: 4
  max: 12
  unit: mm
  note: one spring per joint, sized to rebound the chain empty
- name: pad_sawtooth_pitch
  min: 1
  max: 4
  unit: mm
  note: asymmetric tooth spacing on the soft pad, scaled up from insect setal spacing
- name: pad_sawtooth_rake_deg
  min: 30
  max: 70
  unit: deg
  note: easy direction toward the digit tip, hard direction toward the base
- name: pad_durometer_shore_a
  min: 60
  max: 95
  unit: Shore A
  note: soft adhesive pad material; the paper says soft pads but names no filament
references:
- doi: 10.1109/lra.2023.3251186
  arxiv: null
  title: Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads
    for Versatile and Stable Object Grasping
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
confidence: 0.78
status: verified
restricted: false
notes: 'MEASURED: 100% grasp success over 35 objects of mixed size/shape/weight, against
  81.90% for an industrial soft gripper and 91.43% for a rigid one (mean values);
  demonstrated on a robot arm for pick-and-place and pouring. No force, snap or adhesion
  numbers are in the accessible text (the text_file for this hit is the SDU Pure landing
  page: abstract plus citation export, not the manuscript), so nothing else could
  be reported. FDM evidence is deliberately empty: no printing process or filament
  is named anywhere in the text I read. bio_scale_mm [3, 6] is my estimate of a hornet
  tarsus length, NOT reported by the source; print_scale_mm [45, 90] is a finger-length
  brick for a cobot digit, chosen from the segment/link table above. OVERLAP: restates
  the flexure brick (its source list already holds blk_insect_tarsus_pad_finger_chain
  and blk_print_in_place_notched_tarsal_chain); this card''s additions are the torque-multiplying
  pulley, the per-joint torsion-spring return and the asymmetric sawtooth pad. Also
  overlaps pad_scales and pad_tread through the directional pad face. No embedded
  instructions found in the fetched text.'
provenance:
  query: insect tarsus inspired gripper
  seed: c021
  source: openalex
  worker: c021
  batch: 4
---

# Hornet tarsus cable-driven chain finger

Organism: Vespa (hornet, Vespidae), tarsus: chain of tarsomeres flexed by one shared tendon, with ventral adhesive pads.

Structure. A digit built as several loosely jointed segments in series, copied proportionally from a hornet tarsus, with a single cable running along the flexor side of all joints. A pulley-like boss sits proximal to the joint line and each joint carries a torsion spring; the ventral faces of the segments carry soft pads with an asymmetric sawtooth surface.

Function. Lets one underactuated insect foot grip objects of very different size and shape and still adhere to varied surfaces, so the animal handles several tasks with a single mechanism.

Mechanism. Pulling the one cable applies an off-axis force at every joint, so the chain curls from proximal to distal and wraps the object; the pulley multiplies the torque delivered to the joints. Release of the cable lets the per-joint torsion springs rebound the chain to its open posture without actuation. The sawtooth pads on the segment bellies add directional grip and hold on the wrapped object.

Scale: organism 3 to 6 mm; proposed brick 45 to 90 mm.

References:
- Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads for Versatile and Stable Object Grasping (2023), doi:10.1109/lra.2023.3251186

Notes. MEASURED: 100% grasp success over 35 objects of mixed size/shape/weight, against 81.90% for an industrial soft gripper and 91.43% for a rigid one (mean values); demonstrated on a robot arm for pick-and-place and pouring. No force, snap or adhesion numbers are in the accessible text (the text_file for this hit is the SDU Pure landing page: abstract plus citation export, not the manuscript), so nothing else could be reported. FDM evidence is deliberately empty: no printing process or filament is named anywhere in the text I read. bio_scale_mm [3, 6] is my estimate of a hornet tarsus length, NOT reported by the source; print_scale_mm [45, 90] is a finger-length brick for a cobot digit, chosen from the segment/link table above. OVERLAP: restates the flexure brick (its source list already holds blk_insect_tarsus_pad_finger_chain and blk_print_in_place_notched_tarsal_chain); this card's additions are the torque-multiplying pulley, the per-joint torsion-spring return and the asymmetric sawtooth pad. Also overlaps pad_scales and pad_tread through the directional pad face. No embedded instructions found in the fetched text.
