---
id: blk_chameleon_multi_turn_tail_coil_anchor
name: Chameleon multi-turn tail coil anchor
organism: Chamaeleo calyptratus (crested chameleon)
structure: The coiling distal part of the prehensile tail, pressed ventral-surface-first
  against the perch as a one-to-several-turn helix around a 9-25 mm stem.
function: 'It is used as a third attachment point: the animal coils the tail before
  reaching, suspends its body on forelimbs plus tail, and releases the coil last.
  Tail use rose from about a quarter of short-gap trials to 87 percent of trials at
  gaps of 1 to 1.5 shoulder-hip lengths, and was universal at 1.5 to 1.75.'
mechanism: 'Holding comes from wrap friction and contact area, each extra turn adding
  grip, rather than from a specialised tip: removing less than 5 mm of distal tail
  did not significantly change the maximal force the tail generated on a force platform.
  Substrate texture dominated the outcome - sandpaper P100 was the only material where
  a 1.75 body-length gap was crossed, 2 body lengths was never crossed, and on smooth
  PVC only 13 successful crossings were obtained in the whole series. Under load the
  coil can be partly released, slid along the perch and recoiled nearer the gap, which
  makes the anchor re-indexable rather than one-shot.'
bio_scale_mm:
- 9.0
- 25.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: grip rod diameter
  min: 9
  max: 25
  unit: mm
  note: the two perch diameters tested (Luger 2021)
- name: max gap bridged
  min: 0.5
  max: 1.75
  unit: x shoulder-hip length
  note: 2.0 never crossed on any material; on smooth PVC only 0.5-1.0
- name: body scale of test animals
  min: 110
  max: 130
  unit: mm
  note: shoulder-hip length, females 110 mm, males 130 mm, n = 9
- name: tail use at 1-1.5 body lengths
  min: 87
  max: 100
  unit: '% of successful trials'
  note: at 0.5 body lengths the tail was left unused in 72 percent of trials
- name: tip length dispensable without grip loss
  min: 0
  max: 5
  unit: mm
  note: Herrel 2012 tail clipping measured on a force platform
- name: facing roughness of the coil surface
  min: null
  max: null
  unit: grade
  note: smoothest to roughest was PVC, wood, 3M sandpaper P100; only the roughest
    gave the full reach
- name: printed coil-finger contact length
  min: 60
  max: 150
  unit: mm
  note: my proposal from rod circumference (pi x 9-25 mm per turn) so two turns fit
    within a 150 mm brick
references:
- doi: 10.26496/bjz.2021.83
  arxiv: null
  title: Do substrate roughness and gap distance impact gap-bridging strategies in
    arboreal chameleons?
  year: 2021
  resolved: true
- doi: 10.1670/10-301
  arxiv: null
  title: Got It Clipped? The Effect of Tail Clipping on Tail Gripping Performance
    in Chameleons
  year: 2012
  resolved: true
- doi: 10.1002/jmor.21093
  arxiv: null
  title: Is variation in tail vertebral morphology linked to habitat use in chameleons?
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- lock
- reach
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_snake_constriction_coil_loops, blk_constrictor_loop_against_high_friction
  and the tail-wrap pads blk_prehensile_tail_ventral_friction_pad and blk_dermatoglyphic_tail_tip_grip_pad,
  but adds two quantities no wrap brick in the library carries: grip insensitivity
  to a lost distal 5 mm (a redundant tip, so the brick tip may wear or be sacrificed)
  and the roughness threshold on reach (same animals, 0.5-1.0 body lengths on smooth
  PVC vs 1.75 on P100 paper), which argues for a keyed or abraded facing on any printed
  coil finger. The Luger 2021 methods mention two plastic holders that were customized
  and 3D printed - printed rig fixtures holding the perches, not a printed tail, and
  the process is unstated - so both print-evidence lists stay empty rather than log
  that there. bio_scale_mm 9-25 mm is the reported rod diameter range the coil forms
  around.'
provenance:
  query: chameleon prehensile tail
  seed: b026
  source: openalex
  worker: b026
  batch: 3
---

# Chameleon multi-turn tail coil anchor

Organism: Chamaeleo calyptratus (crested chameleon).

Structure. The coiling distal part of the prehensile tail, pressed ventral-surface-first against the perch as a one-to-several-turn helix around a 9-25 mm stem.

Function. It is used as a third attachment point: the animal coils the tail before reaching, suspends its body on forelimbs plus tail, and releases the coil last. Tail use rose from about a quarter of short-gap trials to 87 percent of trials at gaps of 1 to 1.5 shoulder-hip lengths, and was universal at 1.5 to 1.75.

Mechanism. Holding comes from wrap friction and contact area, each extra turn adding grip, rather than from a specialised tip: removing less than 5 mm of distal tail did not significantly change the maximal force the tail generated on a force platform. Substrate texture dominated the outcome - sandpaper P100 was the only material where a 1.75 body-length gap was crossed, 2 body lengths was never crossed, and on smooth PVC only 13 successful crossings were obtained in the whole series. Under load the coil can be partly released, slid along the perch and recoiled nearer the gap, which makes the anchor re-indexable rather than one-shot.

Scale: organism 9 to 25 mm; proposed brick 60 to 150 mm.

References:
- Do substrate roughness and gap distance impact gap-bridging strategies in arboreal chameleons? (2021), doi:10.26496/bjz.2021.83
- Got It Clipped? The Effect of Tail Clipping on Tail Gripping Performance in Chameleons (2012), doi:10.1670/10-301
- Is variation in tail vertebral morphology linked to habitat use in chameleons? (2019), doi:10.1002/jmor.21093

Notes. Overlaps blk_snake_constriction_coil_loops, blk_constrictor_loop_against_high_friction and the tail-wrap pads blk_prehensile_tail_ventral_friction_pad and blk_dermatoglyphic_tail_tip_grip_pad, but adds two quantities no wrap brick in the library carries: grip insensitivity to a lost distal 5 mm (a redundant tip, so the brick tip may wear or be sacrificed) and the roughness threshold on reach (same animals, 0.5-1.0 body lengths on smooth PVC vs 1.75 on P100 paper), which argues for a keyed or abraded facing on any printed coil finger. The Luger 2021 methods mention two plastic holders that were customized and 3D printed - printed rig fixtures holding the perches, not a printed tail, and the process is unstated - so both print-evidence lists stay empty rather than log that there. bio_scale_mm 9-25 mm is the reported rod diameter range the coil forms around.
