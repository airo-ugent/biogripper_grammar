---
id: blk_padless_furred_tail_wrap
name: Padless furred tail wrap
organism: Cebus/Sapajus (capuchin monkeys; semi-prehensile tail)
structure: A relatively short, fully furred tail tip that carries the same caudal
  muscle belts as a pad-bearing atelid tail - long tendons of flexor caudae longus
  and extensor caudae lateralis crossing only a small number of vertebrae, with well-developed
  flexor and intertransversarii caudae - but with no hairless gripping surface.
function: It grasps a substrate and takes postural load during feeding, foraging,
  travel and rest, in both above-branch and below-branch positions, without a friction
  pad. It does not do the below-branch suspensory locomotion that pad-bearing Ateles
  and Brachyteles do, so it is the lower load rating of the two prehensile-tail solutions.
mechanism: 'Hair, not ridge skin, lies at the contact, so the hold cannot come from
  pad friction and has to come from geometry: the wrap closes past a half turn so
  the distal links hook behind the substrate and the load runs in tension around it,
  and the wrap stops against a rim, edge or branch rather than pinching it. Deeper
  hook, wider arc and a joint stop that resists opening do the work the dermatoglyphic
  pad does elsewhere. The payoff is a grip insensitive to wet, dust and debris on
  the substrate at the price of a lower rated load, the same trade the two primate
  families make (this last clause is my inference, not the source''s).'
bio_scale_mm:
- 60.0
- 250.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: wrap_arc_deg
  min: 180.0
  max: 330.0
  unit: deg
  note: must exceed a half turn to hook behind a rim; proposed
- name: hook_depth_mm
  min: 5.0
  max: 25.0
  unit: mm
  note: how far the distal link passes behind the substrate; proposed
- name: rim_or_edge_thickness_mm
  min: 2.0
  max: 20.0
  unit: mm
  note: the substrate feature the hook catches; spans a bowl rim, a pipe and a gantry
    rail
- name: substrate_diameter_mm
  min: 10.0
  max: 70.0
  unit: mm
  note: branch- and pipe-sized targets
- name: tip_link_length_mm
  min: 10.0
  max: 35.0
  unit: mm
  note: short distal links set the hook radius
- name: joint_stop_resists_opening
  min: null
  max: null
  unit: null
  note: a stop that keeps the wrap from peeling open under pull-out; geometry, not
    dimensioned by any source here
- name: contact_surface_type
  min: null
  max: null
  unit: null
  note: ridged pad (atelid) vs furred low-friction face (Cebus/Sapajus); print as
    a ridged band or as a smooth or loop-pile face
- name: pile_height_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: printed analogue of fur if the face is left grippy-filmy rather than smooth;
    my proposal
references:
- doi: 10.1002/9781119179313.wbprim0456
  arxiv: null
  title: Prehensile Tail
  year: 2017
  resolved: true
- doi: 10.1002/9781118584538.ieba0396
  arxiv: null
  title: Prehensile tail
  year: 2018
  resolved: true
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in new world monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Comparative partner to the pad card: prehensility evolved twice in these monkeys,
  once with a glabrous dermatoglyphic pad (Atelidae) and once on a shorter, fully
  furred tail (Cebus/Sapajus), and the padless one still grasps and takes load. That
  contrast is the card''s content and it is a design rule for the library - a wrap
  brick is rated either by its pad or by its hook geometry, and only the geometric
  one survives a wet or dusty surface. OVERLAP: mirrors blk_prehensile_tail_ventral_friction_pad,
  whose robot evidence says a wrapped chain has negligible pull-out hold without a
  pad; this card proposes the geometric substitute on the same chain (blk_spider_monkey_prehensile_tail_chain),
  so it is a merge/variant against the chain family, and it overlaps the lock family
  as a rim interlock rather than as intervertebral''s boss-and-recess or the ratchet.
  Weakest of the three: no force, angle or dimension is reported by any source here,
  the debris-insensitivity claim is flagged as my inference in the mechanism, and
  Lemelin''s myology is cited only to show the padless tail keeps the full muscular
  toolkit already carded by s005. bio_scale_mm [60, 250] is my estimate for the wrap-capable
  distal part of a capuchin tail; print_scale_mm [40, 120] is a hooking finger inside
  the 150 mm brick cap.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: crossref
  worker: h02
  batch: 1
---

# Padless furred tail wrap

Organism: Cebus/Sapajus (capuchin monkeys; semi-prehensile tail).

Structure. A relatively short, fully furred tail tip that carries the same caudal muscle belts as a pad-bearing atelid tail - long tendons of flexor caudae longus and extensor caudae lateralis crossing only a small number of vertebrae, with well-developed flexor and intertransversarii caudae - but with no hairless gripping surface.

Function. It grasps a substrate and takes postural load during feeding, foraging, travel and rest, in both above-branch and below-branch positions, without a friction pad. It does not do the below-branch suspensory locomotion that pad-bearing Ateles and Brachyteles do, so it is the lower load rating of the two prehensile-tail solutions.

Mechanism. Hair, not ridge skin, lies at the contact, so the hold cannot come from pad friction and has to come from geometry: the wrap closes past a half turn so the distal links hook behind the substrate and the load runs in tension around it, and the wrap stops against a rim, edge or branch rather than pinching it. Deeper hook, wider arc and a joint stop that resists opening do the work the dermatoglyphic pad does elsewhere. The payoff is a grip insensitive to wet, dust and debris on the substrate at the price of a lower rated load, the same trade the two primate families make (this last clause is my inference, not the source's).

Scale: organism 60 to 250 mm; proposed brick 40 to 120 mm.

References:
- Prehensile Tail (2017), doi:10.1002/9781119179313.wbprim0456
- Prehensile tail (2018), doi:10.1002/9781118584538.ieba0396
- Comparative and functional myology of the prehensile tail in new world monkeys (1995), doi:10.1002/jmor.1052240308

Notes. Comparative partner to the pad card: prehensility evolved twice in these monkeys, once with a glabrous dermatoglyphic pad (Atelidae) and once on a shorter, fully furred tail (Cebus/Sapajus), and the padless one still grasps and takes load. That contrast is the card's content and it is a design rule for the library - a wrap brick is rated either by its pad or by its hook geometry, and only the geometric one survives a wet or dusty surface. OVERLAP: mirrors blk_prehensile_tail_ventral_friction_pad, whose robot evidence says a wrapped chain has negligible pull-out hold without a pad; this card proposes the geometric substitute on the same chain (blk_spider_monkey_prehensile_tail_chain), so it is a merge/variant against the chain family, and it overlaps the lock family as a rim interlock rather than as intervertebral's boss-and-recess or the ratchet. Weakest of the three: no force, angle or dimension is reported by any source here, the debris-insensitivity claim is flagged as my inference in the mechanism, and Lemelin's myology is cited only to show the padless tail keeps the full muscular toolkit already carded by s005. bio_scale_mm [60, 250] is my estimate for the wrap-capable distal part of a capuchin tail; print_scale_mm [40, 120] is a hooking finger inside the 150 mm brick cap.
