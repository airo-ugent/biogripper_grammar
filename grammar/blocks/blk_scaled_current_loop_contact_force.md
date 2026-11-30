---
id: blk_scaled_current_loop_contact_force
name: Scaled current-loop contact force reflection
organism: None reported - leader-side servo current loop driven by the follower's
  estimated external joint torque, in a 3D-printed scaled replica
structure: The printed miniature leader is reused, but each joint servo is run in
  current control so the winding becomes a torque source at the joint rather than
  a free encoder. A scaled copy of the follower's contact wrench, mapped through the
  follower Jacobian transpose, is injected as a feed-forward joint torque on the leader
  side.
function: It gives the operator nothing to feel in free space and immediate resistance
  the instant the robot touches something, which is the perception needed to keep
  a constant normal force while wiping, scrubbing or scraping a surface by hand. The
  same force channel is also recorded into the demonstration data, so a learned policy
  can be conditioned on force rather than on position alone.
mechanism: Since the leader's DH parameters are the follower's scaled by one factor,
  only the linear part of the leader's Jacobian scales and the angular part does not,
  so a faithful reflection would shrink the force term and pass the moment term unchanged;
  because the linear term dominated in these experiments a single scalar gain was
  used instead. That gain has a hard upper stability limit and shows an oscillatory
  response above it, which hides the very feedback the scheme exists to provide. The
  stock printed leader could not hold its own weight, so follower-side torque estimation
  and a larger supply with a reduced reflected force were both required, and the reflected
  signal shows as sharp current spikes on the most active joints at contact.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Printed GELLO leader body used as the force-reflecting handle, process and material
  unstated, Sujit et al. 2025 (arXiv 2507.13602)
actuation:
- servo
parameters:
- name: force reflection gain
  min: null
  max: null
  unit: '-'
  note: scalar gain on the transmitted joint torque; source states a stability ceiling
    exists and that exceeding it causes oscillation, but gives no numeric bound
- name: contact current spikes
  min: null
  max: null
  unit: A
  note: not reported numerically; the paper identifies joints 2 and 4 as the joints
    whose current responds most strongly at collisions during erasing
- name: control and logging rate
  min: 50
  max: 50
  unit: Hz
  note: teleoperation and data-collection rate of the force-augmented system
- name: leader joint count used for feedback
  min: 2
  max: 7
  unit: '-'
  note: all joints receive reflection in principle; the paper analyses the two most
    active
- name: self-holding torque requirement
  min: null
  max: null
  unit: Nmm
  note: 'design constraint, no value given: the printed leader''s actuators must hold
    their own weight or force estimation on that side fails'
references:
- doi: 10.1109/sii59315.2025.10871050
  arxiv: '2507.13602'
  title: 'Improving Low-Cost Teleoperation: Augmenting GELLO with Force'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
tags:
- wipe
- grasp
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Robot-derived card, and the most directly relevant one to the brief: the validated
  tasks include whiteboard erasing with the eraser held in the gripper (wiping), drawer
  and door opening (pull and hinge), and the paper reports force inputs improved success
  on 3 of 4 tasks. The printable-brick content is thin - the mechanism lives in the
  control loop, not in geometry - so confidence is low and the real value is (a) the
  design constraint that a printed servo joint needs enough gear reduction to hold
  its own weight before force reflection is possible, which couples to card 1, and
  (b) the scaling argument that a leader scaled by a factor from its follower transmits
  force and moment differently, so reflected force must be scaled deliberately. Overlaps
  no existing brick; nearest sensor-side brick is pad_pocket (Hall taxel), which solves
  the same need passively. No printing process stated by the source.'
provenance:
  query: GELLO teleoperation
  seed: v007
  source: arxiv
  worker: v007
  batch: 2
---

# Scaled current-loop contact force reflection

Organism: None reported - leader-side servo current loop driven by the follower's estimated external joint torque, in a 3D-printed scaled replica.

Structure. The printed miniature leader is reused, but each joint servo is run in current control so the winding becomes a torque source at the joint rather than a free encoder. A scaled copy of the follower's contact wrench, mapped through the follower Jacobian transpose, is injected as a feed-forward joint torque on the leader side.

Function. It gives the operator nothing to feel in free space and immediate resistance the instant the robot touches something, which is the perception needed to keep a constant normal force while wiping, scrubbing or scraping a surface by hand. The same force channel is also recorded into the demonstration data, so a learned policy can be conditioned on force rather than on position alone.

Mechanism. Since the leader's DH parameters are the follower's scaled by one factor, only the linear part of the leader's Jacobian scales and the angular part does not, so a faithful reflection would shrink the force term and pass the moment term unchanged; because the linear term dominated in these experiments a single scalar gain was used instead. That gain has a hard upper stability limit and shows an oscillatory response above it, which hides the very feedback the scheme exists to provide. The stock printed leader could not hold its own weight, so follower-side torque estimation and a larger supply with a reduced reflected force were both required, and the reflected signal shows as sharp current spikes on the most active joints at contact.

Scale: organism 30 to 60 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Printed GELLO leader body used as the force-reflecting handle, process and material unstated, Sujit et al. 2025 (arXiv 2507.13602)

References:
- Improving Low-Cost Teleoperation: Augmenting GELLO with Force (2025), doi:10.1109/sii59315.2025.10871050
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037

Notes. Robot-derived card, and the most directly relevant one to the brief: the validated tasks include whiteboard erasing with the eraser held in the gripper (wiping), drawer and door opening (pull and hinge), and the paper reports force inputs improved success on 3 of 4 tasks. The printable-brick content is thin - the mechanism lives in the control loop, not in geometry - so confidence is low and the real value is (a) the design constraint that a printed servo joint needs enough gear reduction to hold its own weight before force reflection is possible, which couples to card 1, and (b) the scaling argument that a leader scaled by a factor from its follower transmits force and moment differently, so reflected force must be scaled deliberately. Overlaps no existing brick; nearest sensor-side brick is pad_pocket (Hall taxel), which solves the same need passively. No printing process stated by the source.
