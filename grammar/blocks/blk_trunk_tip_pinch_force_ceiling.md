---
id: blk_trunk_tip_pinch_force_ceiling
name: Trunk-tip pinch force ceiling
organism: Loxodonta africana (African savanna elephant)
structure: Two triangular projections at the distal trunk tip, a longer pointy dorsal
  finger and a shorter rounded ventral finger, opposed across a small pinching gap.
  Each finger is muscle only, with no skeletal element, the dorsal one holding the
  larger relative muscle volume.
function: Pinches small and thin objects and packs a series of items for a single
  pickup; lifting heavy loads is left to a wrapping grip, which carried 63 kg in a
  trained female. It is therefore a precision organ whose force ceiling is modest
  for its size.
mechanism: Longitudinal fascicles pull at the point between the two fingers while
  radial fascicles inside each finger elongate and stiffen it, so pinch force comes
  from local muscle volume rather than from a joint. The measured maximum was 86.4
  N with the trunk straight and in line with the load, falling to 56.3 N with the
  trunk twisted (mean 53.53 N vertical vs 32.62 N horizontal sensors), and the dorsal
  finger was consistently stronger than the ventral. Slight bending of the trunk changed
  nothing, but torsion did, so the load path through the hydrostat sets the usable
  pinch.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- pneumatic
- passive
parameters:
- name: maximum measured trunk-tip pinch force
  min: 86.4
  max: 86.4
  unit: N
  note: single maximum over five captive females, trunk straight, sensors vertical
    (Costes 2024)
- name: pinch force floor already demonstrated
  min: 32.79
  max: 32.79
  unit: N
  note: validated single-subject measurement from the load-cell box (Cornette 2022,
    cited by Costes 2024)
- name: print target normal force on a cloth pad
  min: 49
  max: 68
  unit: N
  note: human tip pinch quoted by Costes 2024 (49 N women, 68 N men); the elephant
    tip lands in the same band, so a thumb-tip-size brick is the right force envelope
- name: mean pinch, aligned vs twisted load path
  min: 32.62
  max: 53.53
  unit: N
  note: horizontal vs vertical sensors with a straight trunk; twisting costs about
    39% of the force
- name: pinch force while packing a series of items
  min: 7
  max: 47
  unit: N
  note: task-varying forces reported by Costes 2024 citing earlier pick-up work
- name: bent-trunk maximum pinch
  min: 66.7
  max: 67.7
  unit: N
  note: bent and bent-plus-twisted sensors; bending alone is cheap, torsion is not
- name: wrap-grasp lift capacity (the alternative grasp)
  min: 63
  max: 63
  unit: kg
  note: wrapping a dumbbell, 2% of body mass; where to switch from pinch to wrap for
    a tool
- name: finger span of the pinching unit
  min: 10
  max: 20
  unit: mm
  note: taken from the 10 mm and 20 mm figure scale bars across the tip and fingers
    (Eigen 2025); no explicit width is stated
references:
- doi: 10.1371/journal.pone.0301529
  arxiv: null
  title: Maximum trunk tip force assessment related to trunk position and prehensile
    ’fingers’ implication in African savannah elephants
  year: 2024
  resolved: true
- doi: 10.1016/j.mex.2022.101896
  arxiv: null
  title: Measuring the force of the tip of the elephants trunk
  year: 2022
  resolved: true
- doi: 10.1038/s42003-025-08998-6
  arxiv: null
  title: Elephant trunk tip musculature reflects species differences in grasping behavior
  year: 2025
  resolved: true
- doi: 10.1126/sciadv.abq2789
  arxiv: null
  title: Elephant facial motor control
  year: 2022
  resolved: true
tags:
- grasp
- capture
- wipe
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_african_elephant_two_finger_trunk_tip
  and sits next to blk_elephant_trunk_tip_projections and blk_dorsoventrally_flattened_wedge_trunk_tip;
  the new content is the quantified force envelope (7-47 N task forces, 86.4 N ceiling,
  torsion penalty) which is what a cloth-holding fingertip needs as a normal-force
  budget, plus the dorsal-stronger-than-ventral asymmetry, which argues for putting
  the harder-loaded face on the stiffer limb. Design rule extracted for this batch
  class: keep the pinch plane in line with the wipe drag, because a twisted supply
  path costs about 40% of the clamping force on the cloth. SIZING: no printed version
  exists, so print_scale_mm is my proposal - a two-limb pinch tip of 25-60 mm, sized
  to human-thumb-tip force rather than to the animal, since the elephant''s own tip
  pinch is no better than a human''s. DOUBT: five captive females, no body-mass or
  size scaling published, and these are behavioural maxima, not tissue limits; the
  two fingers are also not independent actuators, so a printed copy will have to emulate
  them with a tendon pair. No source in this seed reports any FDM print, so fdm_evidence
  is empty.'
provenance:
  query: elephant trunk tip pinching
  seed: m018
  source: openalex
  worker: m018
  batch: 3
---

# Trunk-tip pinch force ceiling

Organism: Loxodonta africana (African savanna elephant).

Structure. Two triangular projections at the distal trunk tip, a longer pointy dorsal finger and a shorter rounded ventral finger, opposed across a small pinching gap. Each finger is muscle only, with no skeletal element, the dorsal one holding the larger relative muscle volume.

Function. Pinches small and thin objects and packs a series of items for a single pickup; lifting heavy loads is left to a wrapping grip, which carried 63 kg in a trained female. It is therefore a precision organ whose force ceiling is modest for its size.

Mechanism. Longitudinal fascicles pull at the point between the two fingers while radial fascicles inside each finger elongate and stiffen it, so pinch force comes from local muscle volume rather than from a joint. The measured maximum was 86.4 N with the trunk straight and in line with the load, falling to 56.3 N with the trunk twisted (mean 53.53 N vertical vs 32.62 N horizontal sensors), and the dorsal finger was consistently stronger than the ventral. Slight bending of the trunk changed nothing, but torsion did, so the load path through the hydrostat sets the usable pinch.

Scale: organism 10 to 40 mm; proposed brick 25 to 60 mm.

References:
- Maximum trunk tip force assessment related to trunk position and prehensile ’fingers’ implication in African savannah elephants (2024), doi:10.1371/journal.pone.0301529
- Measuring the force of the tip of the elephants trunk (2022), doi:10.1016/j.mex.2022.101896
- Elephant trunk tip musculature reflects species differences in grasping behavior (2025), doi:10.1038/s42003-025-08998-6
- Elephant facial motor control (2022), doi:10.1126/sciadv.abq2789

Notes. OVERLAP: repeats the mechanism of blk_african_elephant_two_finger_trunk_tip and sits next to blk_elephant_trunk_tip_projections and blk_dorsoventrally_flattened_wedge_trunk_tip; the new content is the quantified force envelope (7-47 N task forces, 86.4 N ceiling, torsion penalty) which is what a cloth-holding fingertip needs as a normal-force budget, plus the dorsal-stronger-than-ventral asymmetry, which argues for putting the harder-loaded face on the stiffer limb. Design rule extracted for this batch class: keep the pinch plane in line with the wipe drag, because a twisted supply path costs about 40% of the clamping force on the cloth. SIZING: no printed version exists, so print_scale_mm is my proposal - a two-limb pinch tip of 25-60 mm, sized to human-thumb-tip force rather than to the animal, since the elephant's own tip pinch is no better than a human's. DOUBT: five captive females, no body-mass or size scaling published, and these are behavioural maxima, not tissue limits; the two fingers are also not independent actuators, so a printed copy will have to emulate them with a tendon pair. No source in this seed reports any FDM print, so fdm_evidence is empty.
