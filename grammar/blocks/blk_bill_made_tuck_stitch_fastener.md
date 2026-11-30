---
id: blk_bill_made_tuck_stitch_fastener
name: Bill-made tuck stitch fastener
organism: Ploceus cucullatus and other weavers (Ploceidae)
structure: 'Weavers fasten grass strips with bill-made stitches: a repeated set of
  tuck, loop, interlock, wind and knot moves in which the bill takes the end of a
  strip, drives it through or under a loop in the growing wall, and draws it back
  so the wall closes on the strip.'
function: The stitch locks successive strips into a self-supporting hanging basket
  without adhesive, and the builder tensions each pass while watching it. The same
  moves reappear when birds re-work and repair a wall instead of rebuilding it, so
  the joint is repeatable.
mechanism: 'One-way draw-through: the gripped tip advances into a gap, the load then
  reverses onto the strip so it bends around the crossing strip and jams on it, giving
  a friction hitch whose holding force grows with the pull on the standing end. The
  over-and-under sequence sets the wall''s shear stiffness, so the same primitive
  is fastener and structure at once. Precision matters more than force - within Ploceidae,
  relative eye size is positively correlated with intricate material-stitching behaviour.'
bio_scale_mm:
- 6.0
- 25.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: strip width
  min: 3
  max: 10
  unit: mm
  note: the media being stitched; fibre widths are estimated, from Pandian 2023 material
    list
- name: strip thickness
  min: 0.3
  max: 1.5
  unit: mm
  note: estimate; sets whether the strip can pass the gap
- name: gap width / strip width
  min: 1.0
  max: 2.0
  unit: ratio
  note: the woven slot the tip probes; below 1 the joint will not thread
- name: stitch pitch
  min: 5
  max: 15
  unit: mm
  note: spacing of consecutive stitches along the wall; estimate
- name: tuck depth
  min: 5
  max: 25
  unit: mm
  note: how far the end is driven past the crossing strip before the pull-back
- name: tail protrusion after tuck
  min: 3
  max: 15
  unit: mm
  note: reserve against pull-out; birds vary it with strip length
- name: interlacing pattern
  min: 1
  max: 2
  unit: strips over / under
  note: plain 1/1 to 2/2; raises shear stiffness of the printed strap joint
- name: tip probe radius
  min: 1
  max: 4
  unit: mm
  note: slender PETG or PLA tip on a TPU finger; the bill is the shuttle, the jaw
    only grips
references:
- doi: 10.3819/ccbr.2016.110005
  arxiv: null
  title: What Can Nest-Building Birds Teach Us?
  year: 2016
  resolved: true
- doi: 10.1093/evolut/qpaf088
  arxiv: null
  title: Correlated evolution between nest architecture and the visual system of Passerine
    birds
  year: 2025
  resolved: true
- doi: 10.1016/j.crbeha.2023.100121
  arxiv: null
  title: 'Tooling and Construction: From Nut-Cracking and Stone-Tool Making to Bird
    Nests and Language'
  year: 2023
  resolved: true
- doi: 10.11609/jott.8149.15.9.23843-23856
  arxiv: null
  title: 'Nest construction and repairing habits of Baya Weaver Ploceus philippinus
    (Aves: Passeriformes: Ploceidae) in the agricultural landscape of Villupuram District,
    Tamil Nadu, India'
  year: 2023
  resolved: true
- doi: 10.2307/4082640
  arxiv: null
  title: An Experimental Study of the Mechanisms of Nest Building in a Weaverbird
  year: 1962
  resolved: true
tags:
- lock
- wrap
- reach
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'This is the stitch primitive of the media-handling class and it is likely
  to collide with two other seeds in this batch: s182 (bird beak nest material manipulation)
  and s191 (needle gripper textile). If either describes the same draw-through, merge
  rather than add. Two brick readings: a two-strap printed interlock that clamps a
  cloth edge and is itself the structure, and a slender loom tip that threads a cloth
  through a slot using the host jaw plus a tendon pull-back. Distinct from flexure
  and intervertebral (both rigid-body joints) and from jamming_string (same pull-to-tighten
  principle, but it jams on beads rather than on a crossing strap). Evidence is thin
  and I state it plainly: the Breen review gives the move vocabulary in a single sentence,
  Arbib 2023 only frames nest building as staged additive construction, the Ausprey
  correlation is about vision and is used here solely to justify a precision requirement,
  and Collias and Collias 1962 reached us as a citation stub with no joint geometry,
  so no parameter is attributed to a source and all are estimates.'
provenance:
  query: weaver bird knot nest building
  seed: s190
  source: openalex
  worker: s190
  batch: 1
---

# Bill-made tuck stitch fastener

Organism: Ploceus cucullatus and other weavers (Ploceidae).

Structure. Weavers fasten grass strips with bill-made stitches: a repeated set of tuck, loop, interlock, wind and knot moves in which the bill takes the end of a strip, drives it through or under a loop in the growing wall, and draws it back so the wall closes on the strip.

Function. The stitch locks successive strips into a self-supporting hanging basket without adhesive, and the builder tensions each pass while watching it. The same moves reappear when birds re-work and repair a wall instead of rebuilding it, so the joint is repeatable.

Mechanism. One-way draw-through: the gripped tip advances into a gap, the load then reverses onto the strip so it bends around the crossing strip and jams on it, giving a friction hitch whose holding force grows with the pull on the standing end. The over-and-under sequence sets the wall's shear stiffness, so the same primitive is fastener and structure at once. Precision matters more than force - within Ploceidae, relative eye size is positively correlated with intricate material-stitching behaviour.

Scale: organism 6 to 25 mm; proposed brick 25 to 70 mm.

References:
- What Can Nest-Building Birds Teach Us? (2016), doi:10.3819/ccbr.2016.110005
- Correlated evolution between nest architecture and the visual system of Passerine birds (2025), doi:10.1093/evolut/qpaf088
- Tooling and Construction: From Nut-Cracking and Stone-Tool Making to Bird Nests and Language (2023), doi:10.1016/j.crbeha.2023.100121
- Nest construction and repairing habits of Baya Weaver Ploceus philippinus (Aves: Passeriformes: Ploceidae) in the agricultural landscape of Villupuram District, Tamil Nadu, India (2023), doi:10.11609/jott.8149.15.9.23843-23856
- An Experimental Study of the Mechanisms of Nest Building in a Weaverbird (1962), doi:10.2307/4082640

Notes. This is the stitch primitive of the media-handling class and it is likely to collide with two other seeds in this batch: s182 (bird beak nest material manipulation) and s191 (needle gripper textile). If either describes the same draw-through, merge rather than add. Two brick readings: a two-strap printed interlock that clamps a cloth edge and is itself the structure, and a slender loom tip that threads a cloth through a slot using the host jaw plus a tendon pull-back. Distinct from flexure and intervertebral (both rigid-body joints) and from jamming_string (same pull-to-tighten principle, but it jams on beads rather than on a crossing strap). Evidence is thin and I state it plainly: the Breen review gives the move vocabulary in a single sentence, Arbib 2023 only frames nest building as staged additive construction, the Ausprey correlation is about vision and is used here solely to justify a precision requirement, and Collias and Collias 1962 reached us as a citation stub with no joint geometry, so no parameter is attributed to a source and all are estimates.
