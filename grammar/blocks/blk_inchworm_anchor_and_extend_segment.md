---
id: blk_inchworm_anchor_and_extend_segment
name: Inchworm anchor-and-extend segment
organism: Geometridae (inchworm / looper larvae) - named in passing by Dewi 2026 as
  the locomotion analogue for the extensible module
structure: A geometrid larva holds the substrate with hooked crochets on its rear
  prolegs and reaches forward with its true thoracic legs; between those two anchor
  sets the body wall lengthens and thins rather than bending sideways. The CRAFT analogue
  is the extensible module, the same 48 x 32 mm printed disc-and-flexure segment with
  axial rigidity deliberately minimised so tendon preload stretches it along the robot
  axis.
function: Alternating rear and front anchors let a larva traverse a narrow tortuous
  space where swinging the legs out to the side is impossible, and the same anchor-then-extend
  stroke is what the CRAFT pipe crawler uses to get through a 90 deg bend and hold
  a 30 deg incline. For a gripper brick the mechanism is about delivering a tool past
  a corner without ever needing radial clearance around the body.
mechanism: One anchor group is fixed while the intervening segment lengthens axially,
  then the other group is fixed and the trailing end is drawn up, so net advance needs
  no lateral space; shortening and lengthening are the same degree of freedom used
  for gripping in annelids. CRAFT gives the extensible module the lowest bending and
  axial rigidity in the library (EI = 0.00078 N m2, EA = 6.8 N) precisely for large
  axial extension, and states that this contraction-extension behaviour suits inchworm-style
  crawling. The anchor half of the loop is the missing brick content - the library
  itself reports no setae, crochet or suction anchor, so a printed version must borrow
  an anchor from the existing earthworm and proleg bricks.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Extensible module of the CRAFT library, described only as '3D-printed' (process
  and material not stated in the readable text), Dewi 2026
actuation:
- tendon
- passive
parameters:
- name: extensible-module axial rigidity EA
  min: 6.8
  max: 6.8
  unit: N
  note: lowest in the library, which is what buys the axial stroke
- name: extensible-module bending rigidity EI
  min: 0.00078
  max: 0.00078
  unit: N m^2
  note: lowest in the library
- name: axial extension of one module
  min: null
  max: null
  unit: mm
  note: reported only as 'large axial extension'; the number is past the 20k-character
    cut
- name: module height
  min: 48
  max: 48
  unit: mm
  note: printed segment
- name: module diameter
  min: 32
  max: 32
  unit: mm
  note: printed segment; sets the minimum bore the crawler can enter
- name: bend it must pass
  min: 90
  max: 90
  unit: deg
  note: from the abstract's pipe-crawling robot
- name: incline it must hold
  min: 30
  max: 30
  unit: deg
  note: from the abstract; implies the anchor stroke, not quantified in the readable
    text
- name: anchor pitch (spacing of the two anchor bands)
  min: null
  max: null
  unit: mm
  note: proposed brick parameter with no source value; one module height (48 mm) is
    the obvious starting point
references:
- doi: 10.1038/s44182-026-00107-x
  arxiv: null
  title: 'CRAFT: a 3D-printed modular design library for task-specific continuum robots'
  year: 2026
  resolved: true
tags:
- reach
- conform
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'WEAKEST CARD OF THE FOUR - flagged rather than hidden. Dewi 2026 uses ''inchworm-style
  crawling'' once, as a suggested use for the extensible module; it never describes
  a larva, and the pipe-crawler construction is beyond the 20k-character cut of the
  stored text, so I could not verify how the robot actually anchors. The anatomical
  and locomotion detail in structure/function is my own general knowledge, and the
  organism here is Geometridae (proleg crochets), a different animal from the Lumbricus/annelid
  anchors already in the library. OVERLAP: blk_peristaltic_dual_anchor_segment_chain,
  blk_earthworm_peristaltic_anchoring_setae, blk_earthworm_retrorse_setae_band, blk_caterpillar_asymmetric_friction_foot_array,
  blk_proleg_suction_cup_grip_array and ''Backward-raked setae anchor band'' already
  cover the anchor-and-loop idea; the only increment is a measured axially-soft printed
  segment (EA = 6.8 N) that supplies the extension half. If the orchestrator already
  has an inchworm/peristalsis brick, this card is a parameter add-on, not a new brick.
  No FDM line because the source never names the process.'
provenance:
  query: slender tapered probe 3D printed tendon-driven
  seed: c009
  source: s2
  worker: c009
  batch: 2
---

# Inchworm anchor-and-extend segment

Organism: Geometridae (inchworm / looper larvae) - named in passing by Dewi 2026 as the locomotion analogue for the extensible module.

Structure. A geometrid larva holds the substrate with hooked crochets on its rear prolegs and reaches forward with its true thoracic legs; between those two anchor sets the body wall lengthens and thins rather than bending sideways. The CRAFT analogue is the extensible module, the same 48 x 32 mm printed disc-and-flexure segment with axial rigidity deliberately minimised so tendon preload stretches it along the robot axis.

Function. Alternating rear and front anchors let a larva traverse a narrow tortuous space where swinging the legs out to the side is impossible, and the same anchor-then-extend stroke is what the CRAFT pipe crawler uses to get through a 90 deg bend and hold a 30 deg incline. For a gripper brick the mechanism is about delivering a tool past a corner without ever needing radial clearance around the body.

Mechanism. One anchor group is fixed while the intervening segment lengthens axially, then the other group is fixed and the trailing end is drawn up, so net advance needs no lateral space; shortening and lengthening are the same degree of freedom used for gripping in annelids. CRAFT gives the extensible module the lowest bending and axial rigidity in the library (EI = 0.00078 N m2, EA = 6.8 N) precisely for large axial extension, and states that this contraction-extension behaviour suits inchworm-style crawling. The anchor half of the loop is the missing brick content - the library itself reports no setae, crochet or suction anchor, so a printed version must borrow an anchor from the existing earthworm and proleg bricks.

Scale: organism 10 to 40 mm; proposed brick 30 to 150 mm.

Other print evidence (not FDM):
- Extensible module of the CRAFT library, described only as '3D-printed' (process and material not stated in the readable text), Dewi 2026

References:
- CRAFT: a 3D-printed modular design library for task-specific continuum robots (2026), doi:10.1038/s44182-026-00107-x

Notes. WEAKEST CARD OF THE FOUR - flagged rather than hidden. Dewi 2026 uses 'inchworm-style crawling' once, as a suggested use for the extensible module; it never describes a larva, and the pipe-crawler construction is beyond the 20k-character cut of the stored text, so I could not verify how the robot actually anchors. The anatomical and locomotion detail in structure/function is my own general knowledge, and the organism here is Geometridae (proleg crochets), a different animal from the Lumbricus/annelid anchors already in the library. OVERLAP: blk_peristaltic_dual_anchor_segment_chain, blk_earthworm_peristaltic_anchoring_setae, blk_earthworm_retrorse_setae_band, blk_caterpillar_asymmetric_friction_foot_array, blk_proleg_suction_cup_grip_array and 'Backward-raked setae anchor band' already cover the anchor-and-loop idea; the only increment is a measured axially-soft printed segment (EA = 6.8 N) that supplies the extension half. If the orchestrator already has an inchworm/peristalsis brick, this card is a parameter add-on, not a new brick. No FDM line because the source never names the process.
