---
id: blk_zipper_interlocked_twin_chain_column
name: Zipper-interlocked twin chain column
organism: 'None named by the source (engineering prior art: rigid-chain and zip-chain
  linear actuators, cited by the sea urchin paper)'
structure: 'A pair of articulated link chains that interlock in a zipper-like fashion
  to form a single column, each chain paid out by its own pinion, as the source describes
  a commercial zip-chain actuation unit. One chain alone is the rigid-chain actuator:
  links jointed so they deflect to one side only, guided and locked into a straight
  line by the housing.'
function: No animal - there is no organism in the source. As a reach element it gives
  a column that is long and load-carrying where it leaves the housing and vanishes
  back into it when reeled in, with push/pull operation at up to 1000 mm/s.
mechanism: A single articulated chain resists tension and compression along its axis
  but nothing perpendicular to it, because a sideload bends it the same way it folds
  for storage. Interlocking two chains zipper-fashion closes that third freedom, so
  the pair carries push, pull and transverse load as one strong column and locks in
  all three translation axes. The interlock is made and broken by the feed direction
  rather than by a separate latch, so the member is rigid outside the guide and loose
  chain inside it, which is what lets the whole stroke be stowed overlapped or coiled.
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: chains per column
  min: 1
  max: 2
  unit: count
  note: 'the source''s own trade-off: one chain is cheap and fast but bends under
    a sideload, two zipped chains make a single strong column'
- name: translation axes locked
  min: 2
  max: 3
  unit: count
  note: 'source comparison table: rigid chain 2, zip chain 3, articulated rack 3,
    band actuator 3'
- name: feed speed
  min: 100
  max: 1000
  unit: mm/s
  note: 1000 is the zip chain's reported maximum and the unit is that table's mm/s
    column; the table calls the rigid chain fast, the articulated rack medium and
    the band actuator slow without numbers surviving extraction, so the lower bound
    is proposed
- name: stow mode of the reeled-in chain
  min: 1
  max: 2
  unit: count
  note: 1 = overlapping stack, 2 = coiled; the source says the actuating member can
    be folded and stored compactly in either an overlapping or a coiled arrangement,
    so the coiled option pulls in the library's spool element
- name: link pitch
  min: null
  max: null
  unit: mm
  note: not reported; a printed coupon should sweep link pitch against folded stack
    height, since that pair decides whether 3x reach fits behind a wrist
- name: column cross-section
  min: null
  max: null
  unit: mm
  note: not reported; set by two chains side by side, so roughly twice a single-chain
    width for the same tooth size
references:
- doi: null
  arxiv: '2001.04250'
  title: Bionic Sea Urchin Robot with Foldable Telescopic Actuator
  year: 2020
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.4
status: verified
restricted: false
notes: 'HONESTY FIRST: the source gives this mechanism about one sentence plus a row
  of its comparison table - no geometry, no print, no organism - so this card is closer
  to a design rule than a measured mechanism, and the curator may prefer to absorb
  it into ''Foldable linked-rack telescoping spine'' as that card''s ''chains per
  column'' parameter instead of promoting it separately. The value it adds is the
  negative statement, which the paper makes explicitly: a single chain cannot support
  forces perpendicular to its axis of extension because they bend it the way it is
  stored. OVERLAP: same fold-and-lock family as the linked-rack card (the two are
  the paper''s competing solutions to that sentence), and the interlock motif is shared
  with ''Brittle-star intervertebral boss-and-recess lock'' and ''Compliant-bead jamming
  hinge''; the coiled stow pairs with the ''spool'' brick and the ''Beaded-string
  jamming joint''. SCALE: bio_scale_mm repeats the proposed print span because no
  organism and no source dimension exists for this actuator - both arrays are print
  proposals, not measurements. EVIDENCE: nothing printed is reported, so both evidence
  lists are empty and confidence 0.4 rests on a mechanical argument, which the brief
  allows for promotion only if a coupon is built. PRINT RISK: two chains meshing tooth-to-tooth
  need matched clearances on both flanks, and printed flank faces are perpendicular
  to the bed in most orientations, so layer-bond shear is the failure, not wear; print
  the pair as a short train flat on the bed and test the interlock before attempting
  a column.'
provenance:
  query: telescoping robot
  seed: r141
  source: arxiv
  worker: r141
  batch: 2
---

# Zipper-interlocked twin chain column

Organism: None named by the source (engineering prior art: rigid-chain and zip-chain linear actuators, cited by the sea urchin paper).

Structure. A pair of articulated link chains that interlock in a zipper-like fashion to form a single column, each chain paid out by its own pinion, as the source describes a commercial zip-chain actuation unit. One chain alone is the rigid-chain actuator: links jointed so they deflect to one side only, guided and locked into a straight line by the housing.

Function. No animal - there is no organism in the source. As a reach element it gives a column that is long and load-carrying where it leaves the housing and vanishes back into it when reeled in, with push/pull operation at up to 1000 mm/s.

Mechanism. A single articulated chain resists tension and compression along its axis but nothing perpendicular to it, because a sideload bends it the same way it folds for storage. Interlocking two chains zipper-fashion closes that third freedom, so the pair carries push, pull and transverse load as one strong column and locks in all three translation axes. The interlock is made and broken by the feed direction rather than by a separate latch, so the member is rigid outside the guide and loose chain inside it, which is what lets the whole stroke be stowed overlapped or coiled.

Scale: organism 30 to 150 mm; proposed brick 30 to 150 mm.

References:
- Bionic Sea Urchin Robot with Foldable Telescopic Actuator (2020), arXiv:2001.04250

Notes. HONESTY FIRST: the source gives this mechanism about one sentence plus a row of its comparison table - no geometry, no print, no organism - so this card is closer to a design rule than a measured mechanism, and the curator may prefer to absorb it into 'Foldable linked-rack telescoping spine' as that card's 'chains per column' parameter instead of promoting it separately. The value it adds is the negative statement, which the paper makes explicitly: a single chain cannot support forces perpendicular to its axis of extension because they bend it the way it is stored. OVERLAP: same fold-and-lock family as the linked-rack card (the two are the paper's competing solutions to that sentence), and the interlock motif is shared with 'Brittle-star intervertebral boss-and-recess lock' and 'Compliant-bead jamming hinge'; the coiled stow pairs with the 'spool' brick and the 'Beaded-string jamming joint'. SCALE: bio_scale_mm repeats the proposed print span because no organism and no source dimension exists for this actuator - both arrays are print proposals, not measurements. EVIDENCE: nothing printed is reported, so both evidence lists are empty and confidence 0.4 rests on a mechanical argument, which the brief allows for promotion only if a coupon is built. PRINT RISK: two chains meshing tooth-to-tooth need matched clearances on both flanks, and printed flank faces are perpendicular to the bed in most orientations, so layer-bond shear is the failure, not wear; print the pair as a short train flat on the bed and test the interlock before attempting a column.
