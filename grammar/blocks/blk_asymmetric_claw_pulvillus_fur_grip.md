---
id: blk_asymmetric_claw_pulvillus_fur_grip
name: Asymmetric claw-pulvillus fur grip
organism: 'Hippoboscidae and Nycteribiidae (louse flies, Diptera: Hippoboscoidea),
  on Artiodactyla and Chiroptera hosts'
structure: Every tarsus of these flies carries two single-toothed claws and two pulvilli,
  and this whole set departs strongly from that of other calyptrate flies. In the
  ungulate parasites the claws and pulvilli are asymmetric between the two sides;
  in the bat parasites they are symmetric.
function: It secures a limited-flier to its host over the whole body surface, which
  for the ungulate parasites means a bimodal coat of thin woolly fibres and thick
  coat hairs. The claws do the mechanical interlocking; the well-developed pulvilli
  take over on thick hairs and on smooth skin.
mechanism: 'Asymmetry puts two capture apertures in one foot, so whichever fibre class
  the tarsus lands on, one hook already sits near the right gap and engages without
  the animal hunting for a foothold. Pressed in beside the hooks, the soft pulvilli
  add friction and intimate contact where a fibre is too thick or too smooth to hook.
  The pattern tracks the substrate across families: dimorphic coat selects an asymmetric
  device, uniform bat hair selects a symmetric one, so the geometry is a matched set
  of capture windows, not a stronger hook.'
bio_scale_mm:
- 0.05
- 0.5
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: fine-side aperture
  min: 0.4
  max: 1.5
  unit: mm
  note: printed; the narrow claw of the asymmetric pair, for wool-fine fibres
- name: coarse-side aperture
  min: 1.5
  max: 5.0
  unit: mm
  note: printed; the wide claw, for guard hairs, looped pile or foam struts
- name: claw pair asymmetry ratio
  min: 1.2
  max: 2.5
  unit: '-'
  note: printed; coarse aperture over fine aperture; 1.0 recovers the symmetric bat-parasite
    case
- name: pulvillus span as fraction of contact
  min: 0.2
  max: 0.6
  unit: fraction
  note: printed; two pulvilli share the tarsus with two claws
- name: number of claws per element
  min: 2
  max: 2
  unit: count
  note: 'source: two monodentate claws in all four species studied'
- name: number of pulvilli per element
  min: 2
  max: 2
  unit: count
  note: 'source: two pulvilli'
- name: element width
  min: 8
  max: 20
  unit: mm
  note: printed fingertip pad carrying both claw apertures
references:
- doi: 10.1002/jmor.21523
  arxiv: null
  title: 'Louse flies holding on mammals'' hair: Comparative functional morphology
    of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea)'
  year: 2022
  resolved: true
tags:
- grasp
- lock
- conform
- capture
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract only for Hayer 2022 (no text_file in the hits); no dimension in mm
  is reported there, so bio_scale_mm [0.05, 0.5] is my estimate for a dipteran tarsus
  and the claim of asymmetry is qualitative in the source. Overlaps blk_claw_rim_with_soft_pad_synergy
  (pretarsal claws plus arolium/plantular pads) directly, and extends it with a new,
  testable idea: split the hook aperture into two sizes on one element to cover a
  bimodal fibre population, which matches real gripper media (fine fleece plus coarse
  brush). Confidence is limited to the geometry, not to any measured force, since
  this study is descriptive morphology. No print evidence in this source.'
provenance:
  query: ectoparasite claw attachment host hair
  seed: o016
  source: openalex
  worker: o016
  batch: 2
---

# Asymmetric claw-pulvillus fur grip

Organism: Hippoboscidae and Nycteribiidae (louse flies, Diptera: Hippoboscoidea), on Artiodactyla and Chiroptera hosts.

Structure. Every tarsus of these flies carries two single-toothed claws and two pulvilli, and this whole set departs strongly from that of other calyptrate flies. In the ungulate parasites the claws and pulvilli are asymmetric between the two sides; in the bat parasites they are symmetric.

Function. It secures a limited-flier to its host over the whole body surface, which for the ungulate parasites means a bimodal coat of thin woolly fibres and thick coat hairs. The claws do the mechanical interlocking; the well-developed pulvilli take over on thick hairs and on smooth skin.

Mechanism. Asymmetry puts two capture apertures in one foot, so whichever fibre class the tarsus lands on, one hook already sits near the right gap and engages without the animal hunting for a foothold. Pressed in beside the hooks, the soft pulvilli add friction and intimate contact where a fibre is too thick or too smooth to hook. The pattern tracks the substrate across families: dimorphic coat selects an asymmetric device, uniform bat hair selects a symmetric one, so the geometry is a matched set of capture windows, not a stronger hook.

Scale: organism 0.05 to 0.5 mm; proposed brick 20 to 50 mm.

References:
- Louse flies holding on mammals' hair: Comparative functional morphology of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea) (2022), doi:10.1002/jmor.21523

Notes. Abstract only for Hayer 2022 (no text_file in the hits); no dimension in mm is reported there, so bio_scale_mm [0.05, 0.5] is my estimate for a dipteran tarsus and the claim of asymmetry is qualitative in the source. Overlaps blk_claw_rim_with_soft_pad_synergy (pretarsal claws plus arolium/plantular pads) directly, and extends it with a new, testable idea: split the hook aperture into two sizes on one element to cover a bimodal fibre population, which matches real gripper media (fine fleece plus coarse brush). Confidence is limited to the geometry, not to any measured force, since this study is descriptive morphology. No print evidence in this source.
