---
id: blk_hard_food_driven_crusher_differentiation
name: Hard-food-driven crusher differentiation
organism: Homarus gammarus (European lobster), cheliped closer and crushing face remodelling
  across moults
structure: 'Lobsters reared in large numbers without hard food mostly fail to build
  a distinct crusher: more than half lacked one, and most kept two morphologically
  similar cutter claws up to three years and 92 mm carapace length.'
function: The claw that actually works on hard shells becomes the crusher. Adding
  live oyster spat to the rearing chambers raised the share of three-month-old juveniles
  (11 to 13 mm carapace length) with a differentiated crusher from about 30% to over
  80%, and in those animals the crusher was morphologically more pronounced than in
  the 30% that differentiated one spontaneously.
mechanism: 'Differentiation completed within about four moults (71 to 83 days at that
  size), so the geometry of the closing face is set by the working load path over
  successive rebuilds rather than by a fixed blueprint, and the workload that triggers
  it is the presence of a hard, grippy object to crush. The transferable principle
  for a cloth holder is a grip face whose final geometry is set by the medium it first
  works on: a thick soft TPU pad clamped repeatedly against a ribbed anvil through
  the folded cloth takes a permanent set in that cloth''s own surface and thereafter
  resists shear on that medium better than a fresh flat face. The biological remodelling
  across moults is not printable; the brick is a creep-set conforming face plus its
  anvil, with the medium as the forming tool.'
bio_scale_mm:
- 11.0
- 92.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: conforming pad thickness
  min: 3
  max: 10
  unit: mm
  note: proposal; thick enough to cold-set a relief of the cloth surface
- name: pad hardness
  min: 85
  max: 95
  unit: Shore A
  note: TPU 95A and 85A are the batch-03 materials, not a source value
- name: anvil rib pitch
  min: 2
  max: 6
  unit: mm
  note: proposal; matches card 1 so the two faces mate
- name: anvil rib depth
  min: 1
  max: 3
  unit: mm
  note: proposal; the set the pad has to record
- name: relief channels between pads
  min: 0.8
  max: 3
  unit: mm
  note: proposal; lets displaced TPU and cloth fibres move out
- name: set cycles
  min: 4
  max: 40
  unit: clamps
  note: engineering proposal; the biological counterpart is about four moults, 71
    to 83 days (Wickins 1986)
references:
- doi: 10.1111/j.1365-2109.1986.tb00113.x
  arxiv: null
  title: Stimulation of crusher claw development in cultured lobsters, Homarus gammarus
    (L.)
  year: 1986
  resolved: true
- doi: 10.1023/a:1009225001318
  arxiv: null
  title: A comparison of claw morphology and dominance between wild andcultivated
    male European lobster
  year: 2004
  resolved: true
- doi: 10.64898/2026.06.23.733945
  arxiv: null
  title: Complex interplay of biomechanics and ecology influenced crab claw morphology
    evolution
  year: 2026
  resolved: true
tags:
- conform
- grasp
- wipe
- adhere
confidence: 0.3
status: verified
restricted: false
notes: 'Weakest card in the seed and probably a concept rather than a brick: the biological
  mechanism is developmental remodelling over weeks, and the printed analogue is creep-setting
  of TPU, which I could not support from any retrieved source. Kept because the workload-sets-the-geometry
  finding is the only causal result in this hit set and it points at a medium-conforming
  cloth holder. Overlap: blk_auxetic_rib_conforming_contact_liner, blk_printed_foam_tpu_pad_with_taped_friction,
  blk_lateral_confinement_ring_for_soft_pad and blk_infill_graded_tpu_friction_face
  in the pad_plain family all cover conforming and friction faces, so recommend merge
  or park. The van der Meeren and Uksnøy 2004 and Bicknell 2026 hits are cited from
  their titles only (empty abstracts: wild versus cultivated claw morphology; biomechanics
  and ecology in crab claw evolution); no number or specific claim in this card comes
  from them. bio_scale_mm uses the two reported carapace lengths, 11 to 13 mm and
  up to 92 mm.'
provenance:
  query: lobster crusher pincer claw morphology
  seed: m024
  source: s2
  worker: m024
  batch: 3
---

# Hard-food-driven crusher differentiation

Organism: Homarus gammarus (European lobster), cheliped closer and crushing face remodelling across moults.

Structure. Lobsters reared in large numbers without hard food mostly fail to build a distinct crusher: more than half lacked one, and most kept two morphologically similar cutter claws up to three years and 92 mm carapace length.

Function. The claw that actually works on hard shells becomes the crusher. Adding live oyster spat to the rearing chambers raised the share of three-month-old juveniles (11 to 13 mm carapace length) with a differentiated crusher from about 30% to over 80%, and in those animals the crusher was morphologically more pronounced than in the 30% that differentiated one spontaneously.

Mechanism. Differentiation completed within about four moults (71 to 83 days at that size), so the geometry of the closing face is set by the working load path over successive rebuilds rather than by a fixed blueprint, and the workload that triggers it is the presence of a hard, grippy object to crush. The transferable principle for a cloth holder is a grip face whose final geometry is set by the medium it first works on: a thick soft TPU pad clamped repeatedly against a ribbed anvil through the folded cloth takes a permanent set in that cloth's own surface and thereafter resists shear on that medium better than a fresh flat face. The biological remodelling across moults is not printable; the brick is a creep-set conforming face plus its anvil, with the medium as the forming tool.

Scale: organism 11 to 92 mm; proposed brick 40 to 70 mm.

References:
- Stimulation of crusher claw development in cultured lobsters, Homarus gammarus (L.) (1986), doi:10.1111/j.1365-2109.1986.tb00113.x
- A comparison of claw morphology and dominance between wild andcultivated male European lobster (2004), doi:10.1023/a:1009225001318
- Complex interplay of biomechanics and ecology influenced crab claw morphology evolution (2026), doi:10.64898/2026.06.23.733945

Notes. Weakest card in the seed and probably a concept rather than a brick: the biological mechanism is developmental remodelling over weeks, and the printed analogue is creep-setting of TPU, which I could not support from any retrieved source. Kept because the workload-sets-the-geometry finding is the only causal result in this hit set and it points at a medium-conforming cloth holder. Overlap: blk_auxetic_rib_conforming_contact_liner, blk_printed_foam_tpu_pad_with_taped_friction, blk_lateral_confinement_ring_for_soft_pad and blk_infill_graded_tpu_friction_face in the pad_plain family all cover conforming and friction faces, so recommend merge or park. The van der Meeren and Uksnøy 2004 and Bicknell 2026 hits are cited from their titles only (empty abstracts: wild versus cultivated claw morphology; biomechanics and ecology in crab claw evolution); no number or specific claim in this card comes from them. bio_scale_mm uses the two reported carapace lengths, 11 to 13 mm and up to 92 mm.
