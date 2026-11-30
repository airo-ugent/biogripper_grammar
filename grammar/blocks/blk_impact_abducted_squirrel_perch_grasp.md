---
id: blk_impact_abducted_squirrel_perch_grasp
name: Impact-abducted squirrel perch grasp
organism: Sciurus carolinensis (eastern gray squirrel) landing and perching
structure: Two sprung forelimbs sharing one abduction drive and one elastic adduction
  return, so the pair opens and closes together, each tip carrying spines. Pinto builds
  it with a single cam that abducts both arms and a rubber band that adducts them.
function: Converts an uncontrolled arrival into a secure hold on a vertical surface
  with no sensing, no braking actuator and no active closure at the instant of contact.
mechanism: 'Closure is driven by the environment instead of by the actuator: on impact
  the body''s own momentum pushes the limbs outward against the cam while the elastic
  antagonist presses the tips into the surface, so harder impacts grip tighter. The
  cam couples the two digits, so one element sets both, and the compliant return keeps
  the mechanism bias-loaded against the substrate. Release needs an active stroke
  to back the cam off, which doubles as a holding brake once a tip is engaged.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- 2-DoF sprung perch arms with shared cam abduction and rubber-band adduction, PLA
  and PETG, Xu 2024 (arXiv 2409.09203, Table I structure line)
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: DoF per digit
  min: 2
  max: 2
  unit: count
  note: Pinto's arms are 2-DoF with shared abduction and adduction
- name: coupled digits per pair
  min: 2
  max: 2
  unit: count
  note: one cam abducts both arms simultaneously
- name: impact mass proxy
  min: 400
  max: 600
  unit: g
  note: squirrel body mass range given by the source (robot 450 g); governs how hard
    momentum drives abduction
- name: stroke scale
  min: null
  max: 118
  unit: mm
  note: 118 mm is the reported rear-leg stroke; arm stroke not given
- name: antagonist return force
  min: null
  max: null
  unit: N
  note: the rubber band presses the claws to the substrate but its stiffness is never
    quantified
references:
- doi: null
  arxiv: '2409.09203'
  title: 'Pinto: A latched spring actuated robot for jumping and perching'
  year: 2024
  resolved: true
tags:
- lock
- grasp
- wrap
- conform
confidence: 0.7
status: rejected
restricted: false
notes: 'OVERLAP: shares the elastic-antagonist idea with brick ''return_strip'' (extensor
  ligaments) and the power-free hold with ''ratchet'' (avian passive perching, card
  blk_bird_tendon_lock), and can be driven by ''host_jaw''. New content is the cam
  that couples two digits into one abduction drive so host closing force OPENS the
  pair while a printed elastic return CLOSES it, a direction-reversing force-amplifying
  clutch the library has no brick for; ''other'' in actuation names that cam-plus-return
  drive, which is not tendon, servo or pneumatic. Candidate brick: a printed finger
  pair with an integral cam slot and printed TPU return arms that self-closes on impact
  and holds at zero power, useful for arresting a tool against a curved surface mid-wipe.
  print_scale_mm chosen as a two-digit finger set that bolts to an existing palm,
  scaled from the reported 450 g / 118 mm-stroke robot proportions. CAVEAT: the biological
  side is thin, since the squirrel is behavioural inspiration only and all mechanism
  detail is Pinto''s, so no primary morphology source is cited.'
provenance:
  query: latching gripper
  seed: s032
  source: arxiv
  worker: s032
  batch: 1
---

# Impact-abducted squirrel perch grasp

Organism: Sciurus carolinensis (eastern gray squirrel) landing and perching.

Structure. Two sprung forelimbs sharing one abduction drive and one elastic adduction return, so the pair opens and closes together, each tip carrying spines. Pinto builds it with a single cam that abducts both arms and a rubber band that adducts them.

Function. Converts an uncontrolled arrival into a secure hold on a vertical surface with no sensing, no braking actuator and no active closure at the instant of contact.

Mechanism. Closure is driven by the environment instead of by the actuator: on impact the body's own momentum pushes the limbs outward against the cam while the elastic antagonist presses the tips into the surface, so harder impacts grip tighter. The cam couples the two digits, so one element sets both, and the compliant return keeps the mechanism bias-loaded against the substrate. Release needs an active stroke to back the cam off, which doubles as a holding brake once a tip is engaged.

Scale: organism 10 to 40 mm; proposed brick 45 to 90 mm.

FDM evidence:
- 2-DoF sprung perch arms with shared cam abduction and rubber-band adduction, PLA and PETG, Xu 2024 (arXiv 2409.09203, Table I structure line)

References:
- Pinto: A latched spring actuated robot for jumping and perching (2024), arXiv:2409.09203

Notes. OVERLAP: shares the elastic-antagonist idea with brick 'return_strip' (extensor ligaments) and the power-free hold with 'ratchet' (avian passive perching, card blk_bird_tendon_lock), and can be driven by 'host_jaw'. New content is the cam that couples two digits into one abduction drive so host closing force OPENS the pair while a printed elastic return CLOSES it, a direction-reversing force-amplifying clutch the library has no brick for; 'other' in actuation names that cam-plus-return drive, which is not tendon, servo or pneumatic. Candidate brick: a printed finger pair with an integral cam slot and printed TPU return arms that self-closes on impact and holds at zero power, useful for arresting a tool against a curved surface mid-wipe. print_scale_mm chosen as a two-digit finger set that bolts to an existing palm, scaled from the reported 450 g / 118 mm-stroke robot proportions. CAVEAT: the biological side is thin, since the squirrel is behavioural inspiration only and all mechanism detail is Pinto's, so no primary morphology source is cited.
