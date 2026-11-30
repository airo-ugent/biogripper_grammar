---
id: blk_layer_jammed_tendon_finger_with_rotating
name: Layer-jammed tendon finger with rotating base
organism: None reported (laminate layer jamming; the only organism invoked is an octopus-mimicking
  sucker added at the fingertip)
structure: Four modular soft fingers, each built as an interleaved lamina stack that
  doubles as the bending spine, driven by a tendon; the base joint is a rotating shaft
  held by a torsional spring, and each tip carries a small octopus-style suction cup.
function: One tendon plus one suction line gives four grasp modes, wrap, pinch, hook
  and suck, so the same finger can enclose a bulky object, pinch a flat one, catch
  on a rim, or stick to a smooth curved panel.
mechanism: Tendon tension bends the lamina stack; the layers slide freely while slack
  and lock once pressed together, which is the layer-jamming stiffness switch the
  authors confirmed by finite-element simulation. The torsional spring at the base
  decouples bending deformation from relative rotation, so the finger can be turned
  to present a hook while it stays bent, which is what keeps the four modes reachable
  from a minimal actuator set.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- passive
parameters:
- name: laminae per finger
  min: 4
  max: 20
  unit: layers
  note: proposed sweep; the source gives a stack, not a count
- name: lamina overlap length
  min: 2
  max: 10
  unit: mm
  note: proposed; sets the slide-to-lock transition and the bending stiffness
- name: base rotation unlocked by the torsion spring
  min: null
  max: null
  unit: deg
  note: the decoupling is the point of the design; no angle is reported in the abstract
- name: grasp modes reachable
  min: 4
  max: 4
  unit: modes
  note: wrap, pinch, hook, suck from three control modes (Fang 2021)
- name: fingertip sucker diameter
  min: 8
  max: 20
  unit: mm
  note: proposed; the source installs an octopus-mimicking sucker without giving its
    size
references:
- doi: 10.1089/soro.2020.0065
  arxiv: null
  title: Multimode Grasping Soft Gripper Achieved by Layer Jamming Structure and Tendon-Driven
    Mechanism
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- stiffen
- lock
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'This is the most on-target hit for the query (tendon-driven layer jamming)
  but abstract-level only, and it overlaps several existing bricks: ''Layer-jammed
  printed lamina finger'', ''Cross-layer jamming finger body'', ''Overlapping laminate
  layer-jamming sheath'', and above all ''Rotational layer jamming printed finger''.
  The genuinely new part is the torsionally sprung base shaft that decouples bending
  from rotation so one tendon yields four modes including a hook mode, which is worth
  a template even if the jamming itself is duplicated. The octopus sucker tip overlaps
  the existing sucker-pad bricks and should not be rebuilt from this card. No print
  process stated; bio_scale_mm and print_scale_mm are the modular-finger scale I propose,
  not source numbers.'
provenance:
  query: tendon-driven jamming gripper
  seed: j022
  source: openalex
  worker: j022
  batch: 3
---

# Layer-jammed tendon finger with rotating base

Organism: None reported (laminate layer jamming; the only organism invoked is an octopus-mimicking sucker added at the fingertip).

Structure. Four modular soft fingers, each built as an interleaved lamina stack that doubles as the bending spine, driven by a tendon; the base joint is a rotating shaft held by a torsional spring, and each tip carries a small octopus-style suction cup.

Function. One tendon plus one suction line gives four grasp modes, wrap, pinch, hook and suck, so the same finger can enclose a bulky object, pinch a flat one, catch on a rim, or stick to a smooth curved panel.

Mechanism. Tendon tension bends the lamina stack; the layers slide freely while slack and lock once pressed together, which is the layer-jamming stiffness switch the authors confirmed by finite-element simulation. The torsional spring at the base decouples bending deformation from relative rotation, so the finger can be turned to present a hook while it stays bent, which is what keeps the four modes reachable from a minimal actuator set.

Scale: organism 40 to 90 mm; proposed brick 50 to 110 mm.

References:
- Multimode Grasping Soft Gripper Achieved by Layer Jamming Structure and Tendon-Driven Mechanism (2021), doi:10.1089/soro.2020.0065

Notes. This is the most on-target hit for the query (tendon-driven layer jamming) but abstract-level only, and it overlaps several existing bricks: 'Layer-jammed printed lamina finger', 'Cross-layer jamming finger body', 'Overlapping laminate layer-jamming sheath', and above all 'Rotational layer jamming printed finger'. The genuinely new part is the torsionally sprung base shaft that decouples bending from rotation so one tendon yields four modes including a hook mode, which is worth a template even if the jamming itself is duplicated. The octopus sucker tip overlaps the existing sucker-pad bricks and should not be rebuilt from this card. No print process stated; bio_scale_mm and print_scale_mm are the modular-finger scale I propose, not source numbers.
