---
id: blk_proleg_flexural_buckling_spine_pad
name: Proleg flexural-buckling spine pad
organism: 'Lepidoptera larvae (caterpillar), proleg: deformable sole (planta) plus
  its ring of hooked spines (crochets)'
structure: Each proleg ends in a soft bulb-like sole fringed with small hooked spines.
  The sole flattens and redistributes its volume when pressed onto an uneven surface,
  so all spines stay loaded as the profile changes.
function: Lets a caterpillar hold rough bark, leaves and stems with a stable passive
  attachment while the body bends and twists. The deforming sole keeps every spine
  in contact and shares the load, so no single spine carries the whole animal.
mechanism: A flexure in the load path buckles when end force and end moment act in
  opposite directions. Past buckling the flexure travels a long way at nearly constant
  force, which widens the useful gripping travel and decouples the spines so each
  moves independently. One input plus that post-buckling plateau is what makes contact
  forces even on rugged surfaces.
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: flexure_length_mm
  min: 8
  max: 30
  unit: mm
  note: the variable the TRO paper names ('a flexure with an adequately selected length')
    without giving a value; my range
- name: flexure_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: mine; sets buckling load and width of the constant-force plateau
- name: spine_count
  min: 4
  max: 12
  unit: count
  note: mine; more contacts is the stated goal
- name: spine_pitch_mm
  min: 4
  max: 10
  unit: mm
  note: matches the pad_microspine brick so cassettes interchange
- name: spine_protrusion_mm
  min: 1.5
  max: 6
  unit: mm
  note: mine; must clear the surface relief (cement block, brick in the prototype)
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a|petg|pla; TPU flexures on a rigid backing plate
references:
- doi: 10.7736/kspe.2012.29.1.025
  arxiv: null
  title: Adaptive Gripper Mimicking Large Deforming Proleg of Hydraulic Skeleton Caterpillar
  year: 2012
  resolved: true
- doi: 10.1109/tro.2013.2273842
  arxiv: null
  title: Underactuated Adaptive Gripper Using Flexural Buckling
  year: 2013
  resolved: true
tags:
- grasp
- conform
- lock
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: restates pad_microspine (hinged microspine array in soft pad, caterpillar
  leg spines) and pad_core''s buckling_post core; new content is the single-input
  post-buckling constant-force plateau plus spine decoupling (Jung/Koh/Cho). No measured
  value in either retrieved source: no force (N), stiffness or mm. The 2012 text_file
  is only a DBpia landing page (title, abstract, Korean keywords, site boilerplate),
  so build process and prototype size could not be confirmed; fabrication unstated,
  hence both evidence lists empty. bio_scale is my estimate for a lepidopteran proleg
  with crochet ring; print_scale chosen as a fingertip pad strip over a jaw face.'
provenance:
  query: caterpillar inspired gripper
  seed: c027
  source: openalex
  worker: c027
  batch: 4
---

# Proleg flexural-buckling spine pad

Organism: Lepidoptera larvae (caterpillar), proleg: deformable sole (planta) plus its ring of hooked spines (crochets).

Structure. Each proleg ends in a soft bulb-like sole fringed with small hooked spines. The sole flattens and redistributes its volume when pressed onto an uneven surface, so all spines stay loaded as the profile changes.

Function. Lets a caterpillar hold rough bark, leaves and stems with a stable passive attachment while the body bends and twists. The deforming sole keeps every spine in contact and shares the load, so no single spine carries the whole animal.

Mechanism. A flexure in the load path buckles when end force and end moment act in opposite directions. Past buckling the flexure travels a long way at nearly constant force, which widens the useful gripping travel and decouples the spines so each moves independently. One input plus that post-buckling plateau is what makes contact forces even on rugged surfaces.

Scale: organism 0.5 to 3 mm; proposed brick 20 to 60 mm.

References:
- Adaptive Gripper Mimicking Large Deforming Proleg of Hydraulic Skeleton Caterpillar (2012), doi:10.7736/kspe.2012.29.1.025
- Underactuated Adaptive Gripper Using Flexural Buckling (2013), doi:10.1109/tro.2013.2273842

Notes. Overlap: restates pad_microspine (hinged microspine array in soft pad, caterpillar leg spines) and pad_core's buckling_post core; new content is the single-input post-buckling constant-force plateau plus spine decoupling (Jung/Koh/Cho). No measured value in either retrieved source: no force (N), stiffness or mm. The 2012 text_file is only a DBpia landing page (title, abstract, Korean keywords, site boilerplate), so build process and prototype size could not be confirmed; fabrication unstated, hence both evidence lists empty. bio_scale is my estimate for a lepidopteran proleg with crochet ring; print_scale chosen as a fingertip pad strip over a jaw face.
