---
id: blk_louse_fly_asymmetric_claw_pair
name: Louse fly asymmetric claw pair
organism: 'Hippoboscidae and Nycteribiidae (louse flies, Diptera: Hippoboscoidea),
  tarsal claws and pulvilli'
structure: Every species studied has an attachment system of two monodentate claws
  plus two pulvilli on each tarsus. In the hippoboscid species the claws and pulvilli
  are asymmetric between the two sides of one foot - different size and curvature
  - while the nycteribiids living on bat fur have a symmetric pair.
function: 'The asymmetric pair lets one foot grip a bimodal coat: Artiodactyla fur
  has both thin woolen under-hair and thick coat hair, so the small hook takes the
  fine fibres and the large hook the coarse ones, and the well-developed pulvilli
  add grip on the thickest hairs and on smooth skin. Nycteribiidae do not need the
  size split because bat fur is uniform.'
mechanism: The claws work by mechanical interlocking with hairs - the fibre passes
  into the hook throat and the hook resists pull-out in the direction away from the
  body - while the pulvilli supply adhesive contact where no fibre is available to
  catch. Presenting two hook apertures at one contact point widens the range of fibre
  diameters that any single asperity can engage, so the array keeps snagging whatever
  pile it lands on. Directional asymmetry of the pair also biases the easy slide /
  hard pull-out axis of the foot.
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_small_aperture_mm
  min: 1.0
  max: 2.5
  unit: mm
  note: fine-fibre hook; printed analogue of the wool-hair hook
- name: hook_large_aperture_mm
  min: 3.0
  max: 6.0
  unit: mm
  note: coarse-fibre hook; printed analogue of the guard-hair hook
- name: aperture_ratio
  min: 1.5
  max: 3.0
  unit: x
  note: proposed span of the two-hook size split; the source states asymmetry but
    gives no measurements
- name: pulvillus_pad_side_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: soft pad beside the hooks for smooth skin / thick hair; TPU 95A proposed
- name: hook_rake_deg
  min: 25
  max: 45
  unit: deg
  note: proposed rake of the pair away from the body; no angle reported
- name: asymmetry
  min: null
  max: null
  unit: none
  note: 'boolean design knob: symmetric (uniform pile) vs asymmetric (bimodal pile);
    the biological switch between the two families'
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
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract-only card: this hit has no text_file, so I saw the abstract but no
  measurements - the paper reports no hook dimensions, angles or forces in the text
  available to me, and every parameter above is flagged proposed or unreported. bio_scale_mm
  [0.1, 1.0] is my estimate for one tarsal attachment apparatus of a several-mm louse
  fly, not a reported figure. print_scale_mm 15-35 mm = a jaw-insert field of alternating
  small/large hook pairs on a soft pad. Overlap: pad_microspine (hinged microspine
  array, squirrel claw asperity hook lock) is the nearest brick but uses one hook
  size and hinged spines; the size-graded asymmetric pair tuned to a bimodal fibre-diameter
  distribution, plus the symmetric-vs-asymmetric test, is new. Also touches pad_bristle
  only in that hooks and bristles share an array substrate. No print evidence in this
  source; confidence is printability judgement.'
provenance:
  query: mite claw attachment host hair
  seed: h014
  source: s2
  worker: h014
  batch: 4
---

# Louse fly asymmetric claw pair

Organism: Hippoboscidae and Nycteribiidae (louse flies, Diptera: Hippoboscoidea), tarsal claws and pulvilli.

Structure. Every species studied has an attachment system of two monodentate claws plus two pulvilli on each tarsus. In the hippoboscid species the claws and pulvilli are asymmetric between the two sides of one foot - different size and curvature - while the nycteribiids living on bat fur have a symmetric pair.

Function. The asymmetric pair lets one foot grip a bimodal coat: Artiodactyla fur has both thin woolen under-hair and thick coat hair, so the small hook takes the fine fibres and the large hook the coarse ones, and the well-developed pulvilli add grip on the thickest hairs and on smooth skin. Nycteribiidae do not need the size split because bat fur is uniform.

Mechanism. The claws work by mechanical interlocking with hairs - the fibre passes into the hook throat and the hook resists pull-out in the direction away from the body - while the pulvilli supply adhesive contact where no fibre is available to catch. Presenting two hook apertures at one contact point widens the range of fibre diameters that any single asperity can engage, so the array keeps snagging whatever pile it lands on. Directional asymmetry of the pair also biases the easy slide / hard pull-out axis of the foot.

Scale: organism 0.1 to 1 mm; proposed brick 15 to 35 mm.

References:
- Louse flies holding on mammals' hair: Comparative functional morphology of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea) (2022), doi:10.1002/jmor.21523

Notes. Abstract-only card: this hit has no text_file, so I saw the abstract but no measurements - the paper reports no hook dimensions, angles or forces in the text available to me, and every parameter above is flagged proposed or unreported. bio_scale_mm [0.1, 1.0] is my estimate for one tarsal attachment apparatus of a several-mm louse fly, not a reported figure. print_scale_mm 15-35 mm = a jaw-insert field of alternating small/large hook pairs on a soft pad. Overlap: pad_microspine (hinged microspine array, squirrel claw asperity hook lock) is the nearest brick but uses one hook size and hinged spines; the size-graded asymmetric pair tuned to a bimodal fibre-diameter distribution, plus the symmetric-vs-asymmetric test, is new. Also touches pad_bristle only in that hooks and bristles share an array substrate. No print evidence in this source; confidence is printability judgement.
