---
id: blk_weaver_beak_knot_loop_strand_anchor
name: Weaver beak knot-loop strand anchor
organism: Ploceus spp. (African weavers, incl. Ploceus velatus, village weaver)
structure: A lightly built, laterally compressed, sharply tapered beak whose two horny
  sheaths close scissor-like over a long fine tip, so the tip holds one end of a flat
  blade while the jaw base stays clear of the work. The strand is driven by repeated
  short drawing strokes rather than by one bite.
function: Weavers fix the nest to a support by knotting the first flexible blade onto
  a branch and then build rings and loops around that anchor, so the whole pouch hangs
  from it. Hand-raised village weavers produce recognisable but progressively neater
  nests as they build more, so the anchor act is refined with practice.
mechanism: The tip pinches a strand near its end, carries the end round the support,
  then pulls the strand back on itself so a running loop cinches on the branch. Each
  round-and-pull stroke adds another wrap, and more wraps over a longer blade raise
  the friction of the anchor and stop it sliding along the support. Tightening is
  direction-dependent - free in the feed direction, locked in the pull direction -
  which is what lashes a soft strand without any clamp.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- tendon
parameters:
- name: strand width
  min: 2
  max: 10
  unit: mm
  note: flat blade/strip the tip can hold; grass blades to a microfibre cloth edge
- name: wraps per anchor
  min: 2
  max: 8
  unit: count
  note: loop count rises with blade length and with practice (Muth 2013 abstract;
    see notes - not citable under the schema)
- name: tip eye width
  min: 3
  max: 12
  unit: mm
  note: printed eye/slot that admits a strand end; design range
- name: gripping taper length
  min: 6
  max: 25
  unit: mm
  note: fine tip ahead of the eye; design range
- name: closed tomial gap
  min: 0
  max: 1.5
  unit: mm
  note: residual gap between closing faces at the tip; sets grip on thin sheet
- name: gape angle
  min: 5
  max: 30
  unit: deg
  note: opening needed to admit a looped bundle over a support
- name: dorsal curve radius
  min: 10
  max: 40
  unit: mm
  note: curvature of the needle profile; keeps the base clear of the work
references:
- doi: 10.1098/rstb.2022.0157
  arxiv: null
  title: 'Bird nest building: visions for the future'
  year: 2023
  resolved: true
- doi: 10.1098/rstb.2022.0147
  arxiv: null
  title: Beak shape and nest material use in birds
  year: 2023
  resolved: true
- doi: 10.3389/fevo.2020.566018
  arxiv: null
  title: 'Climate as an Evolutionary Driver of Nest Morphology in Birds: A Review'
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Media-handling brick: a beak-profile needle fingertip with a moulded eye/slot
  that captures a strand end and draws it through a loop, i.e. lashing a cloth edge
  or anchoring a pad rather than pinching it. Healy 2023 (10.1098/rstb.2022.0157)
  is the licence for the whole seed - it asks whether robotics should look at nest
  building for gripping, twisting and weaving, and cites beak shape (Sheard 2023)
  and hand-raised village weavers (Collias & Collias) as the evidence that beaks manipulate
  objects into structures. Perez 2020 gives the weaver genus and nest-attachment context.
  OVERLAP: nothing in batch-01 loops a strand; blk_bird_tendon_lock is the same animals
  but a foot tendon lock, and blk_beaded_string / jamming_string is friction-locking
  along a line, a different geometry - a merge candidate only if the curator wants
  a wrap-lock family. EVIDENCE GAPS: no source here printed or measured this. bio_scale_mm
  [8,18] is an order-of-magnitude estimate for a 15-35 g weaver beak, NOT a source
  figure (the fetched texts report no linear beak dimensions; Camargo 2025 measures
  beak length/height/width on 3D models of parakeet/seriema/vulture but the abstract
  gives no values). print_scale_mm 20-60 chosen as a fingertip-length needle that
  stays inside the 5-150 mm brick envelope and spans an M1/M2 cloth edge. PRINT ARGUMENT
  (criterion 1 fallback): the eye is a bridged slot 3-12 mm wide, printable in one
  TPU 95A part on a rigid PLA shell with a support-free roof if the eye is cut by
  a 45-degree land; no resin, no mould. The round-and-pull stroke needs the host jaw
  plus an approach motion, not a new actuator. DOUBT: the knot-tying sequence itself
  rests on the Muth 2013 thesis abstract (St Andrews, hdl.handle.net/10023/3820),
  which has no DOI or arXiv id in the hit record, so it could not be listed as a reference;
  treat the loop-count parameter as unverified until a weaving-mechanics paper is
  fetched.'
provenance:
  query: bird beak nest material manipulation
  seed: s182
  source: openalex
  worker: s182
  batch: 1
---

# Weaver beak knot-loop strand anchor

Organism: Ploceus spp. (African weavers, incl. Ploceus velatus, village weaver).

Structure. A lightly built, laterally compressed, sharply tapered beak whose two horny sheaths close scissor-like over a long fine tip, so the tip holds one end of a flat blade while the jaw base stays clear of the work. The strand is driven by repeated short drawing strokes rather than by one bite.

Function. Weavers fix the nest to a support by knotting the first flexible blade onto a branch and then build rings and loops around that anchor, so the whole pouch hangs from it. Hand-raised village weavers produce recognisable but progressively neater nests as they build more, so the anchor act is refined with practice.

Mechanism. The tip pinches a strand near its end, carries the end round the support, then pulls the strand back on itself so a running loop cinches on the branch. Each round-and-pull stroke adds another wrap, and more wraps over a longer blade raise the friction of the anchor and stop it sliding along the support. Tightening is direction-dependent - free in the feed direction, locked in the pull direction - which is what lashes a soft strand without any clamp.

Scale: organism 8 to 18 mm; proposed brick 20 to 60 mm.

References:
- Bird nest building: visions for the future (2023), doi:10.1098/rstb.2022.0157
- Beak shape and nest material use in birds (2023), doi:10.1098/rstb.2022.0147
- Climate as an Evolutionary Driver of Nest Morphology in Birds: A Review (2020), doi:10.3389/fevo.2020.566018

Notes. Media-handling brick: a beak-profile needle fingertip with a moulded eye/slot that captures a strand end and draws it through a loop, i.e. lashing a cloth edge or anchoring a pad rather than pinching it. Healy 2023 (10.1098/rstb.2022.0157) is the licence for the whole seed - it asks whether robotics should look at nest building for gripping, twisting and weaving, and cites beak shape (Sheard 2023) and hand-raised village weavers (Collias & Collias) as the evidence that beaks manipulate objects into structures. Perez 2020 gives the weaver genus and nest-attachment context. OVERLAP: nothing in batch-01 loops a strand; blk_bird_tendon_lock is the same animals but a foot tendon lock, and blk_beaded_string / jamming_string is friction-locking along a line, a different geometry - a merge candidate only if the curator wants a wrap-lock family. EVIDENCE GAPS: no source here printed or measured this. bio_scale_mm [8,18] is an order-of-magnitude estimate for a 15-35 g weaver beak, NOT a source figure (the fetched texts report no linear beak dimensions; Camargo 2025 measures beak length/height/width on 3D models of parakeet/seriema/vulture but the abstract gives no values). print_scale_mm 20-60 chosen as a fingertip-length needle that stays inside the 5-150 mm brick envelope and spans an M1/M2 cloth edge. PRINT ARGUMENT (criterion 1 fallback): the eye is a bridged slot 3-12 mm wide, printable in one TPU 95A part on a rigid PLA shell with a support-free roof if the eye is cut by a 45-degree land; no resin, no mould. The round-and-pull stroke needs the host jaw plus an approach motion, not a new actuator. DOUBT: the knot-tying sequence itself rests on the Muth 2013 thesis abstract (St Andrews, hdl.handle.net/10023/3820), which has no DOI or arXiv id in the hit record, so it could not be listed as a reference; treat the loop-count parameter as unverified until a weaving-mechanics paper is fetched.
