---
id: blk_robust_midshaft_with_slim_joint_ends
name: Robust midshaft with slim joint ends
organism: New World monkeys contrasting prehensile-tailed atelines and Cebus with
  small non-prehensile platyrrhines
structure: The middle of each caudal vertebra is wider and more robust in the species
  that load the tail with the rest of their body weight, and German associates that
  midbone width with stronger bone in a tail under greater stress. The width in question
  is taken at midbone, between the articular ends of the short bone.
function: A small bone has to carry a large animal in bending, repeatedly and over
  thousands of cycles, while its ends stay free to articulate against the neighbours.
  The midshaft widening is where that strength is bought.
mechanism: Between two joints a link is loaded like a beam, so the bending moment
  peaks near midspan and the joint ends are comparatively unloaded; adding outer diameter
  at the middle raises bending stiffness where it is needed and leaves the ends free
  to rotate. A hollow printed link gets the same effect from a barrelled midshaft,
  or from extra wall loops and local infill at the middle while the hinge webs stay
  thin. The grading is proportional rather than absolute, since the wide midbone separates
  prehensile from non-prehensile tails at comparable body size, so a template should
  scale the midshaft with link length and not with gripper size.
bio_scale_mm:
- 3.0
- 40.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: midshaft_to_joint_end_diameter
  min: 1.0
  max: 1.6
  unit: ratio
  note: the barrel; German reports the midbone as wider in prehensile forms without
    a number
- name: midshaft_diameter_mm
  min: 6
  max: 26
  unit: mm
  note: printed link midspan
- name: joint_end_diameter_mm
  min: 5
  max: 20
  unit: mm
  note: printed; stays smaller than the midshaft so the joint face is not thickened
- name: barrel_length_fraction_of_link
  min: 0.4
  max: 0.7
  unit: ratio
  note: proposed; the stiffened zone should sit over the bending-moment peak
- name: wall_loops
  min: 2
  max: 5
  unit: count
  note: proposed slicer route for local strengthening without a shape change
- name: hinge_web_thickness_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; thin relative to the barrel so rotation stays at the joint
- name: link_length_mm
  min: 8
  max: 40
  unit: mm
  note: the midshaft scales with this, not with the gripper
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The functional morphology of caudal vertebrae in new world monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.65
status: verified
restricted: false
notes: 'Inference flag: German''s abstract reports a wider, more robust midbone in
  prehensile forms and associates it with stronger bone under greater stress. It does
  not say the articular ends stay slim, and it does not discuss bending-moment distribution;
  both halves of that are my beam argument for why the strengthening sits between
  the joints, and the curator should treat it as a design rationale rather than a
  finding. bio_scale_mm [3, 40] is my estimate for one caudal vertebra, not a source
  measurement. print_scale_mm [8, 30] = one link, chosen as the smallest brick that
  still takes a tendon anchor and a barrel. Both evidence lists are empty. OVERLAP:
  existing bricks vertebra (brittle-star ossicle) and jamming_string (stiffening a
  bead chain by tension) both reach a similar end by a different route; the distinct
  content here is localising strength at midspan and expressing it as a size-corrected
  ratio, which suits a graded finger that must hold under contact disturbance (targets
  I1-I4). Doubt: this is close to being a parameter of the taper card rather than
  its own card, and the curator may fold it in.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: crossref
  worker: h01
  batch: 1
---

# Robust midshaft with slim joint ends

Organism: New World monkeys contrasting prehensile-tailed atelines and Cebus with small non-prehensile platyrrhines.

Structure. The middle of each caudal vertebra is wider and more robust in the species that load the tail with the rest of their body weight, and German associates that midbone width with stronger bone in a tail under greater stress. The width in question is taken at midbone, between the articular ends of the short bone.

Function. A small bone has to carry a large animal in bending, repeatedly and over thousands of cycles, while its ends stay free to articulate against the neighbours. The midshaft widening is where that strength is bought.

Mechanism. Between two joints a link is loaded like a beam, so the bending moment peaks near midspan and the joint ends are comparatively unloaded; adding outer diameter at the middle raises bending stiffness where it is needed and leaves the ends free to rotate. A hollow printed link gets the same effect from a barrelled midshaft, or from extra wall loops and local infill at the middle while the hinge webs stay thin. The grading is proportional rather than absolute, since the wide midbone separates prehensile from non-prehensile tails at comparable body size, so a template should scale the midshaft with link length and not with gripper size.

Scale: organism 3 to 40 mm; proposed brick 8 to 30 mm.

References:
- The functional morphology of caudal vertebrae in new world monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. Inference flag: German's abstract reports a wider, more robust midbone in prehensile forms and associates it with stronger bone under greater stress. It does not say the articular ends stay slim, and it does not discuss bending-moment distribution; both halves of that are my beam argument for why the strengthening sits between the joints, and the curator should treat it as a design rationale rather than a finding. bio_scale_mm [3, 40] is my estimate for one caudal vertebra, not a source measurement. print_scale_mm [8, 30] = one link, chosen as the smallest brick that still takes a tendon anchor and a barrel. Both evidence lists are empty. OVERLAP: existing bricks vertebra (brittle-star ossicle) and jamming_string (stiffening a bead chain by tension) both reach a similar end by a different route; the distinct content here is localising strength at midspan and expressing it as a size-corrected ratio, which suits a graded finger that must hold under contact disturbance (targets I1-I4). Doubt: this is close to being a parameter of the taper card rather than its own card, and the curator may fold it in.
