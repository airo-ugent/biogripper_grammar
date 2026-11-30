---
id: blk_knight_anole_claw_tip_friction
name: Knight anole claw-tip friction
organism: 'Anolis equestris (Cuban knight anole), isolated digital claws (Reptilia:
  Squamata)'
structure: Each digit ends in a curved pointed claw whose tip diameter, curvature,
  length and depth vary between individuals; the study detached claws from preserved
  specimens, measured them by geometric morphometrics and dragged them over four substrates
  of graded roughness.
function: Claws supply the lizard's clinging ability on bark and masonry, and claw
  shape across species tracks the microhabitat an animal uses.
mechanism: Grip comes from mechanical interlock with asperities, so it exists only
  where asperities are large enough that the tip cannot slide past them. On such substrates
  tip diameter is the leading predictor of friction and narrower tips give greater
  friction, with curvature, length and depth contributing but flipping sign with roughness.
  On fine substrates the shape effects disappear and only plain sliding friction is
  left, so polishing a hook tip is worthless unless the target surface is coarse.
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 10.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: claw tip diameter
  min: null
  max: null
  unit: mm
  note: narrower tips gave higher friction on interlocking substrates; the abstract
    gives no absolute values
- name: claw curvature
  min: null
  max: null
  unit: degrees
  note: affects friction, in a substrate-dependent way
- name: claw length
  min: null
  max: null
  unit: mm
  note: substrate-dependent effect
- name: claw depth
  min: null
  max: null
  unit: mm
  note: substrate-dependent effect
- name: substrates tested
  min: 4
  max: 4
  unit: substrates
  note: chosen to span roughness above and below the interlocking threshold
- name: asperity size below which shape stops mattering
  min: null
  max: null
  unit: mm
  note: the boundary condition the study establishes; the crossover value is not in
    the abstract
references:
- doi: 10.1016/j.zool.2023.126078
  arxiv: null
  title: 'Get to the point: Claw morphology impacts frictional interactions on rough
    substrates.'
  year: 2023
  resolved: true
tags:
- adhere
- lock
- scrape
- conform
confidence: 0.55
status: verified
restricted: false
notes: Abstract only - no text_file. Overlaps blk_insect_claw_frictional_self_lock_on,
  whose organism line already credits the Anolis equestris claw-shape rule; this card
  adds the reptile grounding that the batch class asks for, the isolation of the claw
  from the digit (so the rule is about the tip, not the toe), and the boundary condition
  that shape only pays where asperities allow interlock. For the brick template this
  means a swap-out family of hook inserts spanning tip radii from the 0.4 mm FDM floor
  upward, tested on grit-scale and fabric-scale textures. bio_scale_mm is my estimate
  for an anole digital claw - the abstract reports no dimensions - and print_scale_mm
  is my proposal for a fingertip-mounted claw insert. No print evidence.
provenance:
  query: fly pulvilli claw attachment rough surface
  seed: b008
  source: s2
  worker: b008
  batch: 3
---

# Knight anole claw-tip friction

Organism: Anolis equestris (Cuban knight anole), isolated digital claws (Reptilia: Squamata).

Structure. Each digit ends in a curved pointed claw whose tip diameter, curvature, length and depth vary between individuals; the study detached claws from preserved specimens, measured them by geometric morphometrics and dragged them over four substrates of graded roughness.

Function. Claws supply the lizard's clinging ability on bark and masonry, and claw shape across species tracks the microhabitat an animal uses.

Mechanism. Grip comes from mechanical interlock with asperities, so it exists only where asperities are large enough that the tip cannot slide past them. On such substrates tip diameter is the leading predictor of friction and narrower tips give greater friction, with curvature, length and depth contributing but flipping sign with roughness. On fine substrates the shape effects disappear and only plain sliding friction is left, so polishing a hook tip is worthless unless the target surface is coarse.

Scale: organism 0.5 to 3 mm; proposed brick 10 to 35 mm.

References:
- Get to the point: Claw morphology impacts frictional interactions on rough substrates. (2023), doi:10.1016/j.zool.2023.126078

Notes. Abstract only - no text_file. Overlaps blk_insect_claw_frictional_self_lock_on, whose organism line already credits the Anolis equestris claw-shape rule; this card adds the reptile grounding that the batch class asks for, the isolation of the claw from the digit (so the rule is about the tip, not the toe), and the boundary condition that shape only pays where asperities allow interlock. For the brick template this means a swap-out family of hook inserts spanning tip radii from the 0.4 mm FDM floor upward, tested on grit-scale and fabric-scale textures. bio_scale_mm is my estimate for an anole digital claw - the abstract reports no dimensions - and print_scale_mm is my proposal for a fingertip-mounted claw insert. No print evidence.
