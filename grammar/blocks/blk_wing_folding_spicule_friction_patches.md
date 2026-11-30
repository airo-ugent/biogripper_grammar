---
id: blk_wing_folding_spicule_friction_patches
name: Wing-folding spicule friction patches
organism: Coccinella septempunctata (seven-spot ladybird); patches common on tergites
  of beetles with complex foldable hindwings, including Staphylinidae (rove beetles)
structure: Paired patches of stout microspicules in the median line of abdominal tergites
  2 to 6, with extra lateral patches on tergites 5 and 6; tergite 7 has no discrete
  patch but a uniform coat of finer spicules. Their positions trace the resting outline
  of the stowed wing, and the spicules lean in differing, patch-specific directions,
  mixed in the patches that sit directly under the folded pack.
function: They give the beetle grip on its own wing. With the elytra shut the tergite
  surface is the only thing touching the membrane, and these patches hold it, drag
  it into the dorsal storage space, and stop the half-folded pack sliding back out.
mechanism: 'A field of leaning bristles is anisotropic: sliding with the lean is cheap,
  against it expensive, so each press-and-drag of the abdomen yields net displacement
  of the membrane toward the storage space. Because the lean pattern differs from
  patch to patch across tergites 4-6, one plate can grip on the power stroke while
  its neighbour sheds the return stroke, and the mixed-lean patches beneath the finished
  pack raise friction in every direction to hold it in place. Simple reciprocation
  becomes a ratcheted one-way feed.'
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: tergites carrying patches
  min: 2
  max: 6
  unit: tergite index
  note: 'Saito 2017 SEM (Fig. S2): patches on tergites 2-6, extra lateral patches
    on 5 and 6, tergite 7 uniformly covered by smaller spicules'
- name: patches per plate
  min: 1
  max: 3
  unit: count
  note: a median pair on each tergite, plus a lateral pair on tergites 5-6
- name: spicule lean angle from plate normal
  min: 20
  max: 70
  unit: deg
  note: Saito states the directions form complex patterns and shows arrows, but gives
    no angle; range is my proposal, typical of anisotropic bristle arrays
- name: printed bristle height
  min: 1
  max: 3
  unit: mm
  note: set by an FDM floor (a 0.4 mm nozzle cannot print the real microspicules,
    whose dimensions the source does not give) rather than by a source value
- name: bristle centre spacing
  min: 2
  max: 5
  unit: mm
  note: not reported; proposed so a patch stays printable and survives cloth abrasion
references:
- doi: 10.1073/pnas.1620612114
  arxiv: null
  title: Investigation of hindwing folding in ladybird beetles by artificial elytron
    transplantation and microcomputed tomography
  year: 2017
  resolved: true
tags:
- adhere
- lock
- wipe
- brush
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: ''Elytral microtrichia directional-friction interlock'' is the same
  beetle''s underside micro-hairs but the elytra/abdomen interlock, which Saito explicitly
  judged NOT to assist wing folding - useful contrast. Also ''Backward-raked setae
  anchor band'', ''Actively retractable setae friction gate'', ''Microtrichia catch
  for stowed coil'', ''Hinged microspine array in soft pad'', and the pad_bristle
  family (''Tapered rooted hair bristle array'', ''Bristle layout switches translation
  to''). New to the library is the layout principle: patch position and lean direction
  are keyed to the STOWED OUTLINE of the part being folded, so a patterned band turns
  a reciprocating jaw stroke into one-way feed of a cloth or membrane - directly relevant
  to cloth/sponge holding during wiping. Doubt: Saito''s functional claim is hedged
  (''considered to hold'', ''believed to fulfill'') and is inferred from position,
  not measured; the friction anisotropy itself is my reading of leaning-bristle mechanics,
  not a measurement in this paper. No print evidence in this source (SEM only) - printability
  of TPU bristles is established by other library bricks, not by this reference. bio_scale_mm
  estimated from a 5-8 mm beetle imaged at 1,000x; the source gives no patch or spicule
  dimensions.'
provenance:
  query: ladybird beetle hindwing folding
  seed: b009
  source: s2
  worker: b009
  batch: 3
---

# Wing-folding spicule friction patches

Organism: Coccinella septempunctata (seven-spot ladybird); patches common on tergites of beetles with complex foldable hindwings, including Staphylinidae (rove beetles).

Structure. Paired patches of stout microspicules in the median line of abdominal tergites 2 to 6, with extra lateral patches on tergites 5 and 6; tergite 7 has no discrete patch but a uniform coat of finer spicules. Their positions trace the resting outline of the stowed wing, and the spicules lean in differing, patch-specific directions, mixed in the patches that sit directly under the folded pack.

Function. They give the beetle grip on its own wing. With the elytra shut the tergite surface is the only thing touching the membrane, and these patches hold it, drag it into the dorsal storage space, and stop the half-folded pack sliding back out.

Mechanism. A field of leaning bristles is anisotropic: sliding with the lean is cheap, against it expensive, so each press-and-drag of the abdomen yields net displacement of the membrane toward the storage space. Because the lean pattern differs from patch to patch across tergites 4-6, one plate can grip on the power stroke while its neighbour sheds the return stroke, and the mixed-lean patches beneath the finished pack raise friction in every direction to hold it in place. Simple reciprocation becomes a ratcheted one-way feed.

Scale: organism 0.1 to 1 mm; proposed brick 15 to 60 mm.

References:
- Investigation of hindwing folding in ladybird beetles by artificial elytron transplantation and microcomputed tomography (2017), doi:10.1073/pnas.1620612114

Notes. Overlap: 'Elytral microtrichia directional-friction interlock' is the same beetle's underside micro-hairs but the elytra/abdomen interlock, which Saito explicitly judged NOT to assist wing folding - useful contrast. Also 'Backward-raked setae anchor band', 'Actively retractable setae friction gate', 'Microtrichia catch for stowed coil', 'Hinged microspine array in soft pad', and the pad_bristle family ('Tapered rooted hair bristle array', 'Bristle layout switches translation to'). New to the library is the layout principle: patch position and lean direction are keyed to the STOWED OUTLINE of the part being folded, so a patterned band turns a reciprocating jaw stroke into one-way feed of a cloth or membrane - directly relevant to cloth/sponge holding during wiping. Doubt: Saito's functional claim is hedged ('considered to hold', 'believed to fulfill') and is inferred from position, not measured; the friction anisotropy itself is my reading of leaning-bristle mechanics, not a measurement in this paper. No print evidence in this source (SEM only) - printability of TPU bristles is established by other library bricks, not by this reference. bio_scale_mm estimated from a 5-8 mm beetle imaged at 1,000x; the source gives no patch or spicule dimensions.
