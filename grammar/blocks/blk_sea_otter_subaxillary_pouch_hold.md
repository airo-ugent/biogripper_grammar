---
id: blk_sea_otter_subaxillary_pouch_hold
name: Sea otter subaxillary pouch hold
organism: Enhydra lutris (sea otter), loose subaxillary skin flap of the chest and
  forelimb
structure: A slack fold of skin on the chest under one forelimb, held down by the
  arm's weight and by the animal's supine posture, forming an open-topped pocket in
  the pelage with compliant walls and a low soft rim.
function: Stores the stone hammer and food items on the body through swimming, rolling
  and working at the surface, and gives them up again when the animal lifts the arm.
  Nothing clamps or latches the object; it is retained only by the pocket's shape.
mechanism: 'The load is carried as low pressure over a large conformed area, so an
  irregular soft object - a folded cloth or a sponge - settles in and wets out against
  the wall. The rim overhang resists escape in shear and in peel from inside, because
  a departing object must first lift the slack wall over the lip. Release is easy
  only at the free edge of the rim, which is thin and peels at low force: the hold
  is asymmetric, tight along the stroke direction and open at one edge.'
bio_scale_mm:
- 70.0
- 180.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pocket floor width
  min: 45
  max: 70
  unit: mm
  note: takes the 50 mm folded edge of the eight-fold pad (our protocol); proposed
- name: pocket depth
  min: 8
  max: 24
  unit: mm
  note: 5.6 mm folded cloth up to a compressed sponge; proposed from our media sizes
- name: rim overhang height
  min: 3
  max: 8
  unit: mm
  note: proposed; the lip that resists shear escape during the wipe stroke
- name: free rim thickness
  min: 0.8
  max: 2
  unit: mm
  note: proposed; thin so release peels at low force
- name: wall hardness
  min: 60
  max: 90
  unit: Shore A
  note: TPU wall, conforms and wets out against the bundle; proposed
- name: floor wall thickness
  min: 1.5
  max: 3
  unit: mm
  note: PETG floor so the pocket does not oil-can under jaw force; proposed
- name: flap slack taken up before retention
  min: 2
  max: 6
  unit: mm
  note: proposed; the wall deflection the captured bundle must consume
- name: capture press-in force
  min: 10
  max: 20
  unit: N
  note: the jaw press that pushes the bundle past the rim; scaled to the 16.3 N 2F-85
    jaw (repo data)
references:
- doi: 10.1002/adrr.202500182
  arxiv: null
  title: Modular, Textile‐Based Soft Robotic Grippers for Agricultural Produce Handling
  year: 2026
  resolved: true
- doi: 10.12720/joace.1.3.255-259
  arxiv: null
  title: On the Development of a Specialized Flexible Gripper for Garment Handling
  year: 2013
  resolved: true
tags:
- capture
- grasp
- conform
- wipe
- clean
confidence: 0.66
status: verified
restricted: false
notes: 'OVERLAP: the pad_pocket brick (blk_human_palmar_pad_with_foam_core) is a SENSING
  pocket for a Hall taxel, not a retention pocket, so this is a different function
  on the same family; also nearby are blk_drawstring_cinch_envelope_pocket (a cinch
  that closes the envelope, where this card''s rim is an open overhang with no cinch),
  blk_load_only_tightening_anchor_cuff and blk_segment_latch_for_body_wrap_manipulation.
  Hou 2026 supports only the retention physics - large-area low-pressure textile contact
  carrying over 10 N without damaging soft produce - and not a pocket; Le 2013 supports
  the need to explore a limp material rather than clamp it from a priori geometry.
  SOURCING: the otter''s subaxillary pouch and its use to store a stone and food are
  general mammalogy, not read in any source of this seed; the kelp-stipe ''seatbelt''
  the same animal wraps around its thorax is a second mechanism and is deliberately
  left out of this card (one mechanism per card), noted here only as a candidate for
  a later loop-and-tuck card. A tendon-lifted flap for positive release is my proposal
  and is therefore NOT in actuation, which stays at the passive/host-jaw reading of
  the biological device. No print evidence in either reference; both are textile or
  sensor work, and no source printed a pouch.'
provenance:
  query: textile handling gripper
  seed: m015
  source: openalex
  worker: m015
  batch: 3
---

# Sea otter subaxillary pouch hold

Organism: Enhydra lutris (sea otter), loose subaxillary skin flap of the chest and forelimb.

Structure. A slack fold of skin on the chest under one forelimb, held down by the arm's weight and by the animal's supine posture, forming an open-topped pocket in the pelage with compliant walls and a low soft rim.

Function. Stores the stone hammer and food items on the body through swimming, rolling and working at the surface, and gives them up again when the animal lifts the arm. Nothing clamps or latches the object; it is retained only by the pocket's shape.

Mechanism. The load is carried as low pressure over a large conformed area, so an irregular soft object - a folded cloth or a sponge - settles in and wets out against the wall. The rim overhang resists escape in shear and in peel from inside, because a departing object must first lift the slack wall over the lip. Release is easy only at the free edge of the rim, which is thin and peels at low force: the hold is asymmetric, tight along the stroke direction and open at one edge.

Scale: organism 70 to 180 mm; proposed brick 45 to 90 mm.

References:
- Modular, Textile‐Based Soft Robotic Grippers for Agricultural Produce Handling (2026), doi:10.1002/adrr.202500182
- On the Development of a Specialized Flexible Gripper for Garment Handling (2013), doi:10.12720/joace.1.3.255-259

Notes. OVERLAP: the pad_pocket brick (blk_human_palmar_pad_with_foam_core) is a SENSING pocket for a Hall taxel, not a retention pocket, so this is a different function on the same family; also nearby are blk_drawstring_cinch_envelope_pocket (a cinch that closes the envelope, where this card's rim is an open overhang with no cinch), blk_load_only_tightening_anchor_cuff and blk_segment_latch_for_body_wrap_manipulation. Hou 2026 supports only the retention physics - large-area low-pressure textile contact carrying over 10 N without damaging soft produce - and not a pocket; Le 2013 supports the need to explore a limp material rather than clamp it from a priori geometry. SOURCING: the otter's subaxillary pouch and its use to store a stone and food are general mammalogy, not read in any source of this seed; the kelp-stipe 'seatbelt' the same animal wraps around its thorax is a second mechanism and is deliberately left out of this card (one mechanism per card), noted here only as a candidate for a later loop-and-tuck card. A tendon-lifted flap for positive release is my proposal and is therefore NOT in actuation, which stays at the passive/host-jaw reading of the biological device. No print evidence in either reference; both are textile or sensor work, and no source printed a pouch.
