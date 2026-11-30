---
id: blk_human_interphalangeal_beaded_string
name: Human interphalangeal beaded-string joint
organism: Homo sapiens - hand interphalangeal joint (range-of-motion benchmark only;
  the jamming mechanism itself is engineered, as our existing card already records)
structure: A compliant joint-jamming element between the rigid links of an anthropomorphic
  finger, tightened by a line strung through it; the source's own title calls it a
  beaded string, and the bead geometry comes from our existing blk_beaded_string card,
  which cites this same paper, not from the text I read here.
function: Switches a finger joint between a compliant and a much stiffer state without
  vacuum, so the hand adapts passively and then holds posture under contact load.
  The authors keep a residual compliance in the soft state instead of going rigid,
  which is what lifted their insertion task.
mechanism: 'Tensioning the jamming line presses the joint contacts together so friction
  and contact geometry raise bending stiffness from 0.48 Nm/rad to 1.95 Nm/rad, a
  four-fold band, and releasing it returns the joint to the soft floor rather than
  to zero stiffness. Stiffness, repeatability and hysteresis are all characterised
  as a function of the jamming force, and the authors'' stated targets are the failures
  of prior variable-stiffness finger joints: lost residual compliance, bulk, and slow
  response. Their demonstration is a peg-in-hole task where a gripper with the joint
  scored 60% higher than a rigid one, i.e. the soft state buys alignment tolerance
  and the stiff state buys accuracy.'
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: joint stiffness range
  min: 0.48
  max: 1.95
  unit: Nm/rad
  note: the abstract's adjustable band, a 4x ratio; the performance target a printed
    joint segment should meet
- name: residual unlocked stiffness floor
  min: 0.48
  max: 0.48
  unit: Nm/rad
  note: the soft end stays compliant rather than limp or rigid, the property the authors
    claim other jamming and layer-locking joints lose
- name: jamming force
  min: null
  max: null
  unit: N
  note: the independent variable for stiffness, repeatability and hysteresis; values
    are in the paper body, not available in this seed
- name: joint range of motion
  min: null
  max: null
  unit: deg
  note: claimed in line with human interphalangeal joints but no angle is given in
    the abstract
- name: bead pitch and bead count
  min: null
  max: null
  unit: mm
  note: not from this text; blk_beaded_string lists pitch 4-14 mm and 4-12 beads,
    which I did not re-verify and which should stay on that card
references:
- doi: null
  arxiv: '2502.04190'
  title: Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'MERGE CANDIDATE, not a new brick: this is the same paper already cited by
  brick jamming_string and card blk_beaded_string, so it should be merged into that
  brick rather than promoted. What it adds over the existing card, from the abstract
  alone: the 4x stiffness ratio, the explicit residual-compliance requirement (prior
  variable-stiffness finger joints are said to lose it and to be bulky and slow),
  the human interphalangeal range-of-motion benchmark, and a quantified task payoff
  (60% higher peg-in-hole success than a rigid joint). What it does NOT add is printing
  evidence: this seed has no text_file for this hit, so the Filaflex TPU 83A bead
  tops and bottoms, PLA rigid parts and Ender 3 S1 Plus recipe recorded on blk_beaded_string
  were not re-verified here and are deliberately absent from my evidence lists. The
  0.7 confidence is inherited from that library record, not from anything I read this
  session. bio_scale_mm and print_scale_mm are placeholders (no mm figure in the abstract);
  the existing card''s 2-40 mm band is where a real size should come from.'
provenance:
  query: variable stiffness joint
  seed: s046
  source: arxiv
  worker: s046
  batch: 1
---

# Human interphalangeal beaded-string joint

Organism: Homo sapiens - hand interphalangeal joint (range-of-motion benchmark only; the jamming mechanism itself is engineered, as our existing card already records).

Structure. A compliant joint-jamming element between the rigid links of an anthropomorphic finger, tightened by a line strung through it; the source's own title calls it a beaded string, and the bead geometry comes from our existing blk_beaded_string card, which cites this same paper, not from the text I read here.

Function. Switches a finger joint between a compliant and a much stiffer state without vacuum, so the hand adapts passively and then holds posture under contact load. The authors keep a residual compliance in the soft state instead of going rigid, which is what lifted their insertion task.

Mechanism. Tensioning the jamming line presses the joint contacts together so friction and contact geometry raise bending stiffness from 0.48 Nm/rad to 1.95 Nm/rad, a four-fold band, and releasing it returns the joint to the soft floor rather than to zero stiffness. Stiffness, repeatability and hysteresis are all characterised as a function of the jamming force, and the authors' stated targets are the failures of prior variable-stiffness finger joints: lost residual compliance, bulk, and slow response. Their demonstration is a peg-in-hole task where a gripper with the joint scored 60% higher than a rigid one, i.e. the soft state buys alignment tolerance and the stiff state buys accuracy.

Scale: organism 20 to 40 mm; proposed brick 30 to 70 mm.

References:
- Compliant Beaded-String Jamming For Variable Stiffness Anthropomorphic Fingers (2025), arXiv:2502.04190

Notes. MERGE CANDIDATE, not a new brick: this is the same paper already cited by brick jamming_string and card blk_beaded_string, so it should be merged into that brick rather than promoted. What it adds over the existing card, from the abstract alone: the 4x stiffness ratio, the explicit residual-compliance requirement (prior variable-stiffness finger joints are said to lose it and to be bulky and slow), the human interphalangeal range-of-motion benchmark, and a quantified task payoff (60% higher peg-in-hole success than a rigid joint). What it does NOT add is printing evidence: this seed has no text_file for this hit, so the Filaflex TPU 83A bead tops and bottoms, PLA rigid parts and Ender 3 S1 Plus recipe recorded on blk_beaded_string were not re-verified here and are deliberately absent from my evidence lists. The 0.7 confidence is inherited from that library record, not from anything I read this session. bio_scale_mm and print_scale_mm are placeholders (no mm figure in the abstract); the existing card's 2-40 mm band is where a real size should come from.
