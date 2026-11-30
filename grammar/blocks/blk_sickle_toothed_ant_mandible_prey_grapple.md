---
id: blk_sickle_toothed_ant_mandible_prey_grapple
name: Sickle-toothed ant mandible prey grapple
organism: Oecophylla smaragdina (weaver ant), Formicinae; Formicidae
structure: Paired falcate (sickle-curved) mandibles on a single axial hinge, whose
  inner margin carries a row of many discrete pointed teeth plus fringing bristles,
  the two blades sweeping past one another on closure.
function: Seizes and subdues live, struggling prey and hauls soft caterpillars and
  leaves, holding a moving soft item without needing a fine cutting edge.
mechanism: The inward curve funnels a thrashing item toward the apex, and because
  each tooth point leans inward and back, pull on the grip drives the teeth deeper
  instead of letting the item slide out - a passive one-way rake. Many small teeth
  share the load, so each bites only shallowly and soft prey is not severed. Closure
  is a one-degree-of-freedom snap powered by the insect's own large adductor, so the
  printed tip itself needs no actuator.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: teeth per mandible margin
  min: 6
  max: 30
  unit: count
  note: source says only 'a large number of pointed teeth'; range proposed for a 40-90
    mm brick
- name: tooth pitch
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; resolvable on 0.4 mm nozzle in TPU, safer at the upper end
- name: tooth height
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; below 0.8 mm in TPU the teeth splay rather than bite
- name: mandible shaft curvature radius
  min: 20
  max: 80
  unit: mm
  note: proposed; sets how far the tip hooks back past the hinge
- name: hinge offset behind tip
  min: 8
  max: 25
  unit: mm
  note: proposed; in-lever of the host jaw, trades force for gape
- name: gape angle
  min: 30
  max: 120
  unit: deg
  note: proposed; the source reports shape only, no kinematics
- name: bristle fringe spacing
  min: 1.5
  max: 6.0
  unit: mm
  note: source notes bristle arrangement varies with foraging habit but gives no measurement
- name: tooth tip radius
  min: 0.2
  max: 1.0
  unit: mm
  note: proposed; FDM minimum feature before the point smears
references:
- doi: 10.1101/2021.08.26.457866
  arxiv: null
  title: Comparative analysis of mandible morphology in four ant species with different
    foraging and nesting habits
  year: 2021
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: the tooth-row-as-one-way-rake principle sits with pad_microspine
  (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock),
  blk_sawtooth_tip_and_clasping_notch and blk_comb_toothed_mandible_rake (a barnacle
  trophosome, not a mandible); what is new here is the combination of a strongly falcate
  shaft with many inward-leaning teeth on a gripper finger, i.e. curvature-driven
  self-tightening rather than a flat asperity field. No FDM print of an insect mandible
  in this source, so fdm_evidence is empty and confidence rests only on geometry being
  printable. bio_scale_mm is my estimate of a large worker mandible (sub-millimetre
  to a few mm): the abstract gives SEM morphology and zinc content but no dimensions
  - a reviewer should check it before promotion. Parameters marked ''proposed'' are
  design spans, not source values. The same source also records that bristle arrangement
  and mandibular concavity type co-vary with niche; I did not raise a separate bristle-concavity
  card from that single sentence (too thin) and kept the fringe as a parameter here.'
provenance:
  query: ant mandible grasping
  seed: b007
  source: crossref
  worker: b007
  batch: 3
---

# Sickle-toothed ant mandible prey grapple

Organism: Oecophylla smaragdina (weaver ant), Formicinae; Formicidae.

Structure. Paired falcate (sickle-curved) mandibles on a single axial hinge, whose inner margin carries a row of many discrete pointed teeth plus fringing bristles, the two blades sweeping past one another on closure.

Function. Seizes and subdues live, struggling prey and hauls soft caterpillars and leaves, holding a moving soft item without needing a fine cutting edge.

Mechanism. The inward curve funnels a thrashing item toward the apex, and because each tooth point leans inward and back, pull on the grip drives the teeth deeper instead of letting the item slide out - a passive one-way rake. Many small teeth share the load, so each bites only shallowly and soft prey is not severed. Closure is a one-degree-of-freedom snap powered by the insect's own large adductor, so the printed tip itself needs no actuator.

Scale: organism 0.5 to 5 mm; proposed brick 40 to 90 mm.

References:
- Comparative analysis of mandible morphology in four ant species with different foraging and nesting habits (2021), doi:10.1101/2021.08.26.457866

Notes. Overlap: the tooth-row-as-one-way-rake principle sits with pad_microspine (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock), blk_sawtooth_tip_and_clasping_notch and blk_comb_toothed_mandible_rake (a barnacle trophosome, not a mandible); what is new here is the combination of a strongly falcate shaft with many inward-leaning teeth on a gripper finger, i.e. curvature-driven self-tightening rather than a flat asperity field. No FDM print of an insect mandible in this source, so fdm_evidence is empty and confidence rests only on geometry being printable. bio_scale_mm is my estimate of a large worker mandible (sub-millimetre to a few mm): the abstract gives SEM morphology and zinc content but no dimensions - a reviewer should check it before promotion. Parameters marked 'proposed' are design spans, not source values. The same source also records that bristle arrangement and mandibular concavity type co-vary with niche; I did not raise a separate bristle-concavity card from that single sentence (too thin) and kept the fringe as a parameter here.
