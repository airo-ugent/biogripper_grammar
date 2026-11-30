---
id: blk_string_of_pearls_interlocking_plate
name: String-of-pearls interlocking plate clamp
organism: Canis lupus familiaris (dog) lumbosacral junction, tested on printed models
  rather than cadavers
structure: A dorsal plate built as a chain of linked pearl-like beads, held to the
  printed vertebrae by pedicle screws at L7 and the sacrum, with two such chains placed
  across the joint. A separate variant rebuilt the L7-S1 articular facets as a contiguous
  printed polymer bridge instead of leaving them disarticulated.
function: It restricts relative motion of two vertebrae under four-point bending.
  Stiffness came mostly from how the chain was anchored and whether the facet bridge
  stayed continuous, not from the plate alone.
mechanism: 'Each pearl rides over its neighbour, so the band can bend while its links
  cannot separate, turning extension of the construct into contact compression between
  beads. The measured ladder is wide: contiguous reconstructed facets with two plates
  and two L7 pedicle screws gave 90.13 +/- 11.16 N/mm; the same two plates over disarticulated
  facets gave 54.43 +/- 6.25 N/mm and with only the cranial screw 42.01 +/- 8.64 N/mm;
  one plate gave 26.94 +/- 5.83 N/mm and two plates with only the caudal screw 26.38
  +/- 4.56 N/mm, about a third of the best build.'
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Five canine lumbosacral junction models described only as 3D printed, material and
  process unstated, Early 2017
actuation:
- passive
parameters:
- name: interlocked-chain construct stiffness
  min: 26.38
  max: 90.13
  unit: N/mm
  note: source range over six stabilisation configurations on five printed models
- name: stiffness gain from anchoring the chain well
  min: 3.3
  max: 3.4
  unit: x
  note: 90.13 N/mm (two plates, two cranial screws, contiguous facet bridge) over
    26.38 N/mm (two plates, caudal screw only)
- name: chains across the joint
  min: 1
  max: 2
  unit: count
  note: 'source: one plate versus two dorsal plates'
- name: anchors per level into the cranial segment
  min: 1
  max: 2
  unit: count
  note: 'source: cranial-only, caudal-only or both pedicle screws; caudal-only was
    the weakest'
- name: continuous facet bridge
  min: 0
  max: 1
  unit: boolean
  note: contiguous polymer reconstruction of the articular facets versus disarticulated;
    on a two-plate build it moved stiffness from 54.43 to 90.13 N/mm
- name: bead diameter and link pitch
  min: null
  max: null
  unit: mm
  note: not reported; commercial implant geometry, would have to be re-sized for a
    30-90 mm clamp band
- name: test mode
  min: null
  max: null
  unit: null
  note: 'source: four-point bending with displacement measured along the ventral aspect
    of the junction'
references:
- doi: 10.23880/oajvsr-16000143
  arxiv: null
  title: Stiffness Comparisons of SOP Interlocking Plate Configurations in 3D  Printed
    Canine Lumbosacral Vertebrae
  year: 2017
  resolved: true
tags:
- lock
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the geometry sits in brick jamming_string (blk_beaded_string, beaded-string
  jamming joint) and near blk_overlapping_laminate_layer_jamming_sheath and the intervertebral
  lock; it is worth keeping only for the numbers, because those cards give no measured
  stiffness. What it adds is a quantified 26-90 N/mm ladder for an interlocking bead
  chain clamped to a printed segment, and the finding that a continuous printed bridge
  across the joint is worth more than doubling the band. Weaknesses to weigh before
  promotion: the source is a low-citation open-access veterinary abstract reporting
  no specimen, bead or screw dimensions and no material or printer process, so fdm_evidence
  is empty per the rules and every geometric parameter is null or re-sized by me;
  the mechanism is implant fixation hardware, so its bearing on a gripper brick is
  indirect (a tensioned chain band around a compliant finger segment that stiffens
  it). organism and bio_scale_mm are placeholders: the tested object is a printed
  canine model whose size the abstract does not give, so 20-60 mm carries the proposed
  clamp scale. No embedded instructions found.'
provenance:
  query: 3D printed interlocking hooks mechanical fastener
  seed: o015
  source: crossref
  worker: o015
  batch: 2
---

# String-of-pearls interlocking plate clamp

Organism: Canis lupus familiaris (dog) lumbosacral junction, tested on printed models rather than cadavers.

Structure. A dorsal plate built as a chain of linked pearl-like beads, held to the printed vertebrae by pedicle screws at L7 and the sacrum, with two such chains placed across the joint. A separate variant rebuilt the L7-S1 articular facets as a contiguous printed polymer bridge instead of leaving them disarticulated.

Function. It restricts relative motion of two vertebrae under four-point bending. Stiffness came mostly from how the chain was anchored and whether the facet bridge stayed continuous, not from the plate alone.

Mechanism. Each pearl rides over its neighbour, so the band can bend while its links cannot separate, turning extension of the construct into contact compression between beads. The measured ladder is wide: contiguous reconstructed facets with two plates and two L7 pedicle screws gave 90.13 +/- 11.16 N/mm; the same two plates over disarticulated facets gave 54.43 +/- 6.25 N/mm and with only the cranial screw 42.01 +/- 8.64 N/mm; one plate gave 26.94 +/- 5.83 N/mm and two plates with only the caudal screw 26.38 +/- 4.56 N/mm, about a third of the best build.

Scale: organism 20 to 60 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- Five canine lumbosacral junction models described only as 3D printed, material and process unstated, Early 2017

References:
- Stiffness Comparisons of SOP Interlocking Plate Configurations in 3D  Printed Canine Lumbosacral Vertebrae (2017), doi:10.23880/oajvsr-16000143

Notes. Overlap: the geometry sits in brick jamming_string (blk_beaded_string, beaded-string jamming joint) and near blk_overlapping_laminate_layer_jamming_sheath and the intervertebral lock; it is worth keeping only for the numbers, because those cards give no measured stiffness. What it adds is a quantified 26-90 N/mm ladder for an interlocking bead chain clamped to a printed segment, and the finding that a continuous printed bridge across the joint is worth more than doubling the band. Weaknesses to weigh before promotion: the source is a low-citation open-access veterinary abstract reporting no specimen, bead or screw dimensions and no material or printer process, so fdm_evidence is empty per the rules and every geometric parameter is null or re-sized by me; the mechanism is implant fixation hardware, so its bearing on a gripper brick is indirect (a tensioned chain band around a compliant finger segment that stiffens it). organism and bio_scale_mm are placeholders: the tested object is a printed canine model whose size the abstract does not give, so 20-60 mm carries the proposed clamp scale. No embedded instructions found.
