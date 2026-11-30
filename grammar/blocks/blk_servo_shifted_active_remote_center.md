---
id: blk_servo_shifted_active_remote_center
name: Servo-shifted active remote center module
organism: None - semi-active end-effector module (engineering analogue of a series-elastic
  joint whose neutral point is set by a motor)
structure: 'A flat, stackable sandwich between robot flange and tool: a brushless
  DC servomotor driving a high-helix lead screw through a rigid clutch (the active
  side), a printed two-stage flexure hinge as the only compliant element, a linear
  bearing to block off-axis motion, and a contact-free LVDT measuring the passive
  follower plate against the spindle nut.'
function: Lets a rigid industrial robot hold a stiff trajectory while the last few
  millimetres locally yield and re-center, so contact force is closed at the tool
  rather than by swinging the whole arm. The paper demonstrates it on peg-in-hole,
  top-hat rail assembly and contour following at constant force, which is the closest
  published analogue to force-regulated wiping and scraping.
mechanism: 'Passive series elasticity does the fast, unlimited-bandwidth part of the
  job while the motor moves the neutral point and preloads the hinge, so the low mass
  in the loop (0.6 kg added) is what accelerates during contact: interaction-motion
  bandwidth up to 31 times a robot-based force-control scheme, with the flexure itself
  exchangeable and scalable per workpiece mass. Adapters let modules stack to cover
  more degrees of freedom; the successor control paper folds the macro robot into
  the same active loop for another 2.1x over leader-follower and 12.5x over plain
  robot force control.'
bio_scale_mm:
- 2.5
- 6.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence:
- 'Only the compliant element is printed: two-stage flexure hinge of the ARCC module,
  made by additive manufacturing from filament (material not named), Friedrich et
  al. 2024'
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: interaction motion bandwidth gain vs robot-based control
  min: 31
  max: 31
  unit: ratio
  note: Reported in the comparative validation; the 2026 macro-micro paper adds 2.1x
    over leader-follower and 12.5x over robot force control
- name: module travel
  min: 6
  max: 6
  unit: mm
  note: Maximum stroke of the active side
- name: active-side velocity
  min: 0.89
  max: 0.89
  unit: m/s
  note: Maximum velocity achievable within the 6 mm travel
- name: force capability
  min: 60
  max: 145
  unit: N
  note: 60 N is the design target, 145 N is the theoretical drive limit
- name: positioning displacement range
  min: 2.5
  max: 2.5
  unit: mm
  note: Plus or minus 2.5 mm design tolerance window
- name: sensor resolution (passive-vs-active displacement)
  min: 0.03
  max: 0.03
  unit: mm
  note: LVDT accuracy to +/-30 um, frictionless so the spring characteristic is untouched;
    printed surrogate would use a Hall or optical gap sense
- name: added mass
  min: 0.6
  max: 0.6
  unit: kg
  note: Budget on top of a 3 kg handled load
- name: identified drive bandwidth range
  min: 10
  max: 120
  unit: Hz
  note: Sine-sweep identification band of the module, against 1-10 Hz for the robot
    arm - the whole reason for putting compliance in a small moving mass
references:
- doi: null
  arxiv: '2409.10024'
  title: 'Highly dynamic physical interaction for robotics: design and control of
    an active remote center of compliance'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2602.01948'
  title: A Unified Control Architecture for Macro-Micro Manipulation using a Active
    Remote Center of Compliance for Manufacturing Applications
  year: 2026
  resolved: true
tags:
- conform
- wipe
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: blk_tuned_series_elastic_leg_compliance and blk_joint_level_direct_drive_servo_finger
  (series elasticity plus a local drive), and the servo-integrated-hands class of
  this batch. Not in the library yet: the idea that a motor only has to shift the
  compliance NEUTRAL POINT, not carry the contact, so a 0.6 kg printed-scale module
  buys 31x the interaction bandwidth of arm-based force control. Confidence is deliberately
  low (0.5) because most of the brick is not printable - BLDC, high-helix screw, linear
  bearing and LVDT are commercial parts; the printable content is the two-stage flexure
  (previous card) plus an adapter plate and a printed jack-nut carrier. A FDM-only
  surrogate is a lead-screw or wedge that pre-deflects the printed hinge to move the
  neutral point, driven by a small servo. The 2026 reference is abstract-only for
  me: I did not read its full text, so I only claim the three bandwidth factors it
  reports. bio_scale_mm is the source-reported stroke scale (2.5 mm design displacement,
  6 mm travel); print_scale_mm 80-150 mm is my proposal, bounded by a cobot flange
  adapter.'
provenance:
  query: remote center compliance
  seed: t006
  source: arxiv
  worker: t006
  batch: 2
---

# Servo-shifted active remote center module

Organism: None - semi-active end-effector module (engineering analogue of a series-elastic joint whose neutral point is set by a motor).

Structure. A flat, stackable sandwich between robot flange and tool: a brushless DC servomotor driving a high-helix lead screw through a rigid clutch (the active side), a printed two-stage flexure hinge as the only compliant element, a linear bearing to block off-axis motion, and a contact-free LVDT measuring the passive follower plate against the spindle nut.

Function. Lets a rigid industrial robot hold a stiff trajectory while the last few millimetres locally yield and re-center, so contact force is closed at the tool rather than by swinging the whole arm. The paper demonstrates it on peg-in-hole, top-hat rail assembly and contour following at constant force, which is the closest published analogue to force-regulated wiping and scraping.

Mechanism. Passive series elasticity does the fast, unlimited-bandwidth part of the job while the motor moves the neutral point and preloads the hinge, so the low mass in the loop (0.6 kg added) is what accelerates during contact: interaction-motion bandwidth up to 31 times a robot-based force-control scheme, with the flexure itself exchangeable and scalable per workpiece mass. Adapters let modules stack to cover more degrees of freedom; the successor control paper folds the macro robot into the same active loop for another 2.1x over leader-follower and 12.5x over plain robot force control.

Scale: organism 2.5 to 6 mm; proposed brick 80 to 150 mm.

FDM evidence:
- Only the compliant element is printed: two-stage flexure hinge of the ARCC module, made by additive manufacturing from filament (material not named), Friedrich et al. 2024

References:
- Highly dynamic physical interaction for robotics: design and control of an active remote center of compliance (2024), arXiv:2409.10024
- A Unified Control Architecture for Macro-Micro Manipulation using a Active Remote Center of Compliance for Manufacturing Applications (2026), arXiv:2602.01948

Notes. OVERLAP: blk_tuned_series_elastic_leg_compliance and blk_joint_level_direct_drive_servo_finger (series elasticity plus a local drive), and the servo-integrated-hands class of this batch. Not in the library yet: the idea that a motor only has to shift the compliance NEUTRAL POINT, not carry the contact, so a 0.6 kg printed-scale module buys 31x the interaction bandwidth of arm-based force control. Confidence is deliberately low (0.5) because most of the brick is not printable - BLDC, high-helix screw, linear bearing and LVDT are commercial parts; the printable content is the two-stage flexure (previous card) plus an adapter plate and a printed jack-nut carrier. A FDM-only surrogate is a lead-screw or wedge that pre-deflects the printed hinge to move the neutral point, driven by a small servo. The 2026 reference is abstract-only for me: I did not read its full text, so I only claim the three bandwidth factors it reports. bio_scale_mm is the source-reported stroke scale (2.5 mm design displacement, 6 mm travel); print_scale_mm 80-150 mm is my proposal, bounded by a cobot flange adapter.
