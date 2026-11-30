---
id: blk_plant_fruit_hook_elastic_cantilever
name: Plant fruit hook elastic cantilever
organism: Hooked dispersal fruits of four angiosperm species (taxa not named in the
  abstract; Chen et al. 2013)
structure: A single stiff, recurved hook projecting from the fruit surface, treated
  as a tapered cantilever beam rooted in the fruit wall; the hooks sit in dense arrays
  over the whole fruit.
function: Snags loops and fibres on fur, feathers or fabric so the fruit is carried
  away by an animal. The same geometry gives a gripper tip that holds fabric, foam
  or looped cleaning media with no vacuum or adhesive.
mechanism: During pull-out the hook is loaded in bending, and the force-displacement
  law derived from Euler-Bernoulli beam theory scales with the flexural rigidity of
  the shaft, so the hook's Young's modulus can be fitted from measured curves. A compliant
  hook bends and slides off at a lower peak force, while a stiffer hook carries more
  load before disengaging. Chen et al. propose the fitted model as the design rule
  for Velcro-like artificial hooking surfaces.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook shaft length
  min: null
  max: null
  unit: mm
  note: cantilever length that sets engagement travel; not reported in the abstract
- name: hook tip curvature radius
  min: null
  max: null
  unit: mm
  note: sets loop capture vs slip-off; source gives no value
- name: hook base diameter
  min: null
  max: null
  unit: mm
  note: drives bending stiffness EI of the cantilever
- name: shaft flexural rigidity EI
  min: null
  max: null
  unit: N.mm^2
  note: the modelled quantity; extract by fitting force-displacement
- name: hook array pitch
  min: 1.5
  max: 6
  unit: mm
  note: design proposal for a fabric/foam-gripping TPU patch, not source-reported
- name: backing pad thickness
  min: 2
  max: 6
  unit: mm
  note: design proposal so hooks survive repeated peel on a fingertip
- name: pull-off angle relative to hook ramp
  min: 0
  max: 90
  unit: deg
  note: 0 deg is the strong direction; the beam model is directional
- name: engagement depth into looped media
  min: null
  max: null
  unit: mm
  note: how far the loop enters the hook throat
references:
- doi: 10.1098/rsif.2012.0913
  arxiv: null
  title: Mechanics of plant fruit hooks
  year: 2013
  resolved: true
tags:
- adhere
- capture
- lock
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: repeats the geometry of blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop
  and blk_bean_leaf_hooked_trichome_capture_field, but adds the quantitative part
  those cards lack - a force-displacement law and a way to extract hook modulus, i.e.
  a stiffness target rather than a new hook shape. Abstract-only source (no text_file),
  so hook dimensions are NOT reported by the source: bio_scale_mm [2, 20] is my own
  estimate of hook height to hooked-fruit size and should be re-derived from the full
  paper. print_scale_mm [20, 45] chosen as a fingertip hook patch that a cobot gripper
  can put on a pad; individual teeth at the pitch above. Confidence capped at 0.75
  because the smallest useful hook throats approach FDM feature limits in soft TPU.
  No print evidence: the paper only proposes Velcro-like materials.'
provenance:
  query: climbing plant hooks attachment mechanics
  seed: r122
  source: openalex
  worker: r122
  batch: 2
---

# Plant fruit hook elastic cantilever

Organism: Hooked dispersal fruits of four angiosperm species (taxa not named in the abstract; Chen et al. 2013).

Structure. A single stiff, recurved hook projecting from the fruit surface, treated as a tapered cantilever beam rooted in the fruit wall; the hooks sit in dense arrays over the whole fruit.

Function. Snags loops and fibres on fur, feathers or fabric so the fruit is carried away by an animal. The same geometry gives a gripper tip that holds fabric, foam or looped cleaning media with no vacuum or adhesive.

Mechanism. During pull-out the hook is loaded in bending, and the force-displacement law derived from Euler-Bernoulli beam theory scales with the flexural rigidity of the shaft, so the hook's Young's modulus can be fitted from measured curves. A compliant hook bends and slides off at a lower peak force, while a stiffer hook carries more load before disengaging. Chen et al. propose the fitted model as the design rule for Velcro-like artificial hooking surfaces.

Scale: organism 2 to 20 mm; proposed brick 20 to 45 mm.

References:
- Mechanics of plant fruit hooks (2013), doi:10.1098/rsif.2012.0913

Notes. Overlap: repeats the geometry of blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop and blk_bean_leaf_hooked_trichome_capture_field, but adds the quantitative part those cards lack - a force-displacement law and a way to extract hook modulus, i.e. a stiffness target rather than a new hook shape. Abstract-only source (no text_file), so hook dimensions are NOT reported by the source: bio_scale_mm [2, 20] is my own estimate of hook height to hooked-fruit size and should be re-derived from the full paper. print_scale_mm [20, 45] chosen as a fingertip hook patch that a cobot gripper can put on a pad; individual teeth at the pitch above. Confidence capped at 0.75 because the smallest useful hook throats approach FDM feature limits in soft TPU. No print evidence: the paper only proposes Velcro-like materials.
