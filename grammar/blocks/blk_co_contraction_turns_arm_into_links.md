---
id: blk_co_contraction_turns_arm_into_links
name: Co-contraction turns arm into links
organism: Octopus vulgaris (common octopus) arm
structure: The same skeleton-free arm can be partitioned into long rigid stretches
  separated by one or two bending places; the fetching literature summarised in Zelman
  2013 describes this as reconfiguring the arm into a stiffened quasi-articulated,
  vertebrate-like structure.
function: It buys force and a repeatable tip pose when the animal pulls food toward
  its mouth, where the flowing reach movement would just collapse under load.
mechanism: Activating the longitudinal and transverse layers together leaves the constant-volume
  tissue no way to change shape, so that stretch becomes a link and the bending is
  thrown into the neighbouring un-activated stretch, which becomes the joint. Picking
  which stretches co-contract is therefore picking a mechanism topology out of a redundant
  continuum, and the arm can hold a pose while only the free stretch moves; the reaching
  data show activation sometimes staying on after a bend has passed, which is the
  same hold.
bio_scale_mm:
- 10.0
- 250.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: stiff link length
  min: 30
  max: 120
  unit: mm
  note: 'proposal: two to four printed segments locked into one link'
- name: free joint segments per link
  min: 1
  max: 2
  unit: count
  note: proposal, mirroring one bending place per stiff stretch
- name: held posture while a neighbour moves
  min: null
  max: null
  unit: null
  note: kinematic behaviour, not sized in these sources; the template target is no
    creep in the locked span
references:
- doi: 10.3389/fncom.2013.00060
  arxiv: null
  title: Kinematic decomposition and classification of octopus arm movements
  year: 2013
  resolved: true
- doi: 10.1088/1748-3190/10/3/035001
  arxiv: null
  title: Stereotypical reaching movements of the octopus involve both bend propagation
    and arm elongation
  year: 2015
  resolved: true
- doi: 10.1152/jn.00684.2004
  arxiv: null
  title: Dynamic Model of the Octopus Arm. I. Biomechanics of the Octopus Reaching
    Movement
  year: 2005
  resolved: true
tags:
- stiffen
- lock
- reach
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: blk_colliding_bends_pin_a_joint, blk_regional_stiffening_patches_select,
  blk_beaded_string / jamming_string and blk_ratchet (a held lock with no continuous
  drive). Distinct claim: topology selection - which segments are locked decides which
  links and joints exist, so one print serves as continuum for stowage and as an articulated
  finger under load; that is the useful rule for a wiping finger that must not buckle
  when it presses into a concave panel. Brick idea: alternating soft TPU segments
  and stiffer PETG/PLA discs threaded on one through-tendon, pre-loaded to lock the
  disc stack except at the designated joint. Print scale 80-150 mm is a finger-or-wrist
  element that a cobot gripper can carry, with 20-40 mm discs printable flat. Evidence
  is kinematic and second-hand: the fetching studies (Sumbre et al.) are cited inside
  Zelman 2013 rather than read here, so the stiffness claim is as reported, not measured,
  and no lock-to-limp stiffness ratio is given; that is my main doubt. I read Zelman
  2013 in full text (hits/j028/03.txt); no embedded instruction was present beyond
  the pipeline''s data notice.'
provenance:
  query: octopus arm stiffening reaching
  seed: j028
  source: openalex
  worker: j028
  batch: 3
---

# Co-contraction turns arm into links

Organism: Octopus vulgaris (common octopus) arm.

Structure. The same skeleton-free arm can be partitioned into long rigid stretches separated by one or two bending places; the fetching literature summarised in Zelman 2013 describes this as reconfiguring the arm into a stiffened quasi-articulated, vertebrate-like structure.

Function. It buys force and a repeatable tip pose when the animal pulls food toward its mouth, where the flowing reach movement would just collapse under load.

Mechanism. Activating the longitudinal and transverse layers together leaves the constant-volume tissue no way to change shape, so that stretch becomes a link and the bending is thrown into the neighbouring un-activated stretch, which becomes the joint. Picking which stretches co-contract is therefore picking a mechanism topology out of a redundant continuum, and the arm can hold a pose while only the free stretch moves; the reaching data show activation sometimes staying on after a bend has passed, which is the same hold.

Scale: organism 10 to 250 mm; proposed brick 80 to 150 mm.

References:
- Kinematic decomposition and classification of octopus arm movements (2013), doi:10.3389/fncom.2013.00060
- Stereotypical reaching movements of the octopus involve both bend propagation and arm elongation (2015), doi:10.1088/1748-3190/10/3/035001
- Dynamic Model of the Octopus Arm. I. Biomechanics of the Octopus Reaching Movement (2005), doi:10.1152/jn.00684.2004

Notes. Overlap: blk_colliding_bends_pin_a_joint, blk_regional_stiffening_patches_select, blk_beaded_string / jamming_string and blk_ratchet (a held lock with no continuous drive). Distinct claim: topology selection - which segments are locked decides which links and joints exist, so one print serves as continuum for stowage and as an articulated finger under load; that is the useful rule for a wiping finger that must not buckle when it presses into a concave panel. Brick idea: alternating soft TPU segments and stiffer PETG/PLA discs threaded on one through-tendon, pre-loaded to lock the disc stack except at the designated joint. Print scale 80-150 mm is a finger-or-wrist element that a cobot gripper can carry, with 20-40 mm discs printable flat. Evidence is kinematic and second-hand: the fetching studies (Sumbre et al.) are cited inside Zelman 2013 rather than read here, so the stiffness claim is as reported, not measured, and no lock-to-limp stiffness ratio is given; that is my main doubt. I read Zelman 2013 in full text (hits/j028/03.txt); no embedded instruction was present beyond the pipeline's data notice.
