---
id: blk_compliant_link_in_a_four_bar_loop
name: Compliant link in a four-bar loop
organism: None stated (engineered compliance linkage; the machine handles vegetable
  seedlings)
structure: One side of a four-bar is not a rigid bar but a compliance linkage - a
  spring element in series whose deflection under load changes the loop's effective
  geometry - with an adjustable preload so the working length can be dialled in. In
  a printed finger this is one TPU bar in an otherwise PETG loop.
function: In the planter it lets the spacing between seedlings be varied continuously
  without reassembling the machine, and keeps the released seedling's speed matched
  to the machine's travel so the seedling sets down without tumbling. For a gripper
  an elastic link means one servo can force-limit the curl and set the posture at
  which the loop lets go.
mechanism: The compliant link stores and returns energy over part of the crank cycle,
  so the effective coupler length shortens or lengthens with load and the loop's geometry
  self-tunes; sizing the spring rate sets the posture where the tip velocity equals
  the travel velocity, the zero-speed condition expressed as a velocity ratio lambda
  of about 1. Field tests across five crops held spacing scatter between 3.65% and
  4.56% coefficient of variation with more than 95% accepted transplants, which is
  the accuracy a load-adaptive loop can hold.
bio_scale_mm:
- 25.0
- 100.0
print_scale_mm:
- 35.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: zero-speed index lambda at release
  min: 0.9
  max: 1.1
  unit: '-'
  note: design condition lambda about 1 targeted by the source's kinematic and spring-stiffness
    calculations
- name: compliant-link deflection under working load
  min: 0.5
  max: 5
  unit: mm
  note: proposed for a printed TPU bar; the source computes a spring stiffness but
    the fetched text stops before its value
- name: continuously adjustable geometry range
  min: 102
  max: 315
  unit: mm
  note: the source's demonstrated continuously variable spacing across five crops
    (10.2-31.5 cm), i.e. a ratio of about 3 of working range to scale down for a finger
- name: TPU compliant bar thickness
  min: 1
  max: 4
  unit: mm
  note: proposed rate-setting parameter; no printed version exists in the source
- name: preload travel on the compliant link
  min: 0
  max: 8
  unit: mm
  note: proposed, to retune the release posture without swapping bars
references:
- doi: 10.34044/j.anres.2025.59.6.03
  arxiv: null
  title: Design and analysis of four-bar linkage transplanting mechanism incorporating
    compliance linkage
  year: 2025
  resolved: true
tags:
- grasp
- clean
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: the library''s flexure brick is a compliant hinge used as a JOINT;
  this card puts the compliance in a LINK of a closed loop, so the geometry itself
  becomes load-dependent and the release posture becomes a tunable parameter - useful
  for a single-servo finger that must drop a cleaning pad or a carried instrument
  at a set curl without a sensor. Only the abstract page of this open-access paper
  was present in the fetched text file (about 2.4 kB, no body), so the spring rate,
  link lengths and prototype process are unknown: lambda, the 10.2-31.5 cm spacing,
  the CV range and the >95% rate come from the abstract, everything else is a proposal,
  and the rig was mounted on a mobile crane so it was built, not printed. bio_scale_mm
  is not an organism measurement - the bracket is inferred from the seedling-cell
  scale implied by the smallest 10.2 cm spacing and should be treated as a guess.
  Confidence 0.65: hybrid rigid/TPU four-bar loops print easily but the lambda condition
  has to be found by iteration once printed.'
provenance:
  query: crossed four-bar linkage finger mechanism
  seed: k008
  source: s2
  worker: k008
  batch: 2
---

# Compliant link in a four-bar loop

Organism: None stated (engineered compliance linkage; the machine handles vegetable seedlings).

Structure. One side of a four-bar is not a rigid bar but a compliance linkage - a spring element in series whose deflection under load changes the loop's effective geometry - with an adjustable preload so the working length can be dialled in. In a printed finger this is one TPU bar in an otherwise PETG loop.

Function. In the planter it lets the spacing between seedlings be varied continuously without reassembling the machine, and keeps the released seedling's speed matched to the machine's travel so the seedling sets down without tumbling. For a gripper an elastic link means one servo can force-limit the curl and set the posture at which the loop lets go.

Mechanism. The compliant link stores and returns energy over part of the crank cycle, so the effective coupler length shortens or lengthens with load and the loop's geometry self-tunes; sizing the spring rate sets the posture where the tip velocity equals the travel velocity, the zero-speed condition expressed as a velocity ratio lambda of about 1. Field tests across five crops held spacing scatter between 3.65% and 4.56% coefficient of variation with more than 95% accepted transplants, which is the accuracy a load-adaptive loop can hold.

Scale: organism 25 to 100 mm; proposed brick 35 to 90 mm.

References:
- Design and analysis of four-bar linkage transplanting mechanism incorporating compliance linkage (2025), doi:10.34044/j.anres.2025.59.6.03

Notes. OVERLAP: the library's flexure brick is a compliant hinge used as a JOINT; this card puts the compliance in a LINK of a closed loop, so the geometry itself becomes load-dependent and the release posture becomes a tunable parameter - useful for a single-servo finger that must drop a cleaning pad or a carried instrument at a set curl without a sensor. Only the abstract page of this open-access paper was present in the fetched text file (about 2.4 kB, no body), so the spring rate, link lengths and prototype process are unknown: lambda, the 10.2-31.5 cm spacing, the CV range and the >95% rate come from the abstract, everything else is a proposal, and the rig was mounted on a mobile crane so it was built, not printed. bio_scale_mm is not an organism measurement - the bracket is inferred from the seedling-cell scale implied by the smallest 10.2 cm spacing and should be treated as a guess. Confidence 0.65: hybrid rigid/TPU four-bar loops print easily but the lambda condition has to be found by iteration once printed.
