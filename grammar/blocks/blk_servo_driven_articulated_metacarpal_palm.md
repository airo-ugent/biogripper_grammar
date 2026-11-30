---
id: blk_servo_driven_articulated_metacarpal_palm
name: Servo-driven articulated metacarpal palm
organism: Homo sapiens and Primates (metacarpal row with its own mobile joints under
  the fingers)
structure: A palm hub in which the bones that carry the fingers are themselves hinged
  and individually driven, here by off-the-shelf Dynamixel servos at the joints plus
  fasteners and printed structural parts, rather than a single rigid plate as almost
  every other open hand uses.
function: Cupping and spreading the palm redirects whole fingers instead of finger
  tips, which is what makes in-hand cube reorientation and a wrap around a large or
  awkward object possible without more tendons.
mechanism: 'Putting the rotation axis at the metacarpal gives the finger a much longer
  moment arm for lateral motion than a knuckle-level abduction joint, so one servo
  moves the entire ray; ISyHand trains reinforcement policies in simulation and shows
  the articulated palm beats a fixed-palm version of its own design, and that it leads
  two comparable hands early in training. The cost is anthropomorphism: the palm no
  longer matches a human hand shape, which the authors accept as modest.'
bio_scale_mm:
- 60.0
- 105.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Palm, finger and servo-mount parts, '3D-printed parts' with off-the-shelf Dynamixel
  motors and fasteners; filament and process unstated in the abstract, Richardson
  2025
- Cross-embodied co-design hands fabricated in under 24 hours from accessible components,
  print process not stated in the abstract, Fay 2025
actuation:
- servo
parameters:
- name: Servo family
  min: null
  max: null
  unit: null
  note: Dynamixel named as a family in the abstract; the model number (XL330, XC330,
    XM430 class) is NOT in the text I have, so the batch-02 servo-mount requirement
    is unmet for this card - flag for a full-text follow-up
- name: Mobile metacarpal axes
  min: null
  max: null
  unit: count
  note: the abstract says the palm is articulated but does not count the mobile rays;
    a template should sweep 1-4 (anatomically the lateral rays are the mobile ones
    in a human palm - background, not from this source)
- name: Palm hub length
  min: 70
  max: 110
  unit: mm
  note: my estimate for a human-palm-sized hub; the source gives cost and assembly
    time, not dimensions
- name: Servo stack height per joint
  min: null
  max: null
  unit: mm
  note: 'unresolved: ''on-joint'' mounting is claimed but the horn-to-link coupling,
    load shoulder and cable exit are not described in the abstract'
- name: Assembly time
  min: 4
  max: 4
  unit: h
  note: ISyHand abstract
- name: Material cost
  min: 1300
  max: 1300
  unit: USD
  note: ISyHand abstract, about 1,300 USD total material cost
- name: In-hand reorientation task
  min: null
  max: null
  unit: success rate
  note: cube reorientation, RL in simulation plus real deployment; the abstract reports
    rankings (beats a fixed palm of the same design; beats two comparable hands early,
    ties after convergence) but no numbers
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2512.03743'
  title: 'House of Dextra: Cross-embodied Co-design for Dexterous Hands'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: mechanism-level sibling of blk_articulated_primate_palm_carpus and
  the library hub brick `palm`; the direct-drive abstraction is already parked as
  blk_joint_level_direct_drive_servo_finger (merged). New content: a measured claim
  that palm articulation beats a fixed palm in the SAME design (a controlled comparison,
  not a general assertion), and a servo-at-joint palm that maps onto our dxl_joint
  and dxl_wrist bricks. Abstract only - no full text was supplied for this hit - so
  every geometric field is unresolved and confidence is capped at 0.6; the single
  highest-value follow-up is the Dynamixel model and the horn-to-link mount. House
  of Dextra is cited because it generates palm, joint and finger morphology and fabricates
  with accessible components, i.e. independent support that palm-level articulation
  is a design dimension worth a template; it is not evidence for this specific mechanism.
  Contrasts with card ''Spring-return tendon abduction knuckle'': that rotates the
  finger in its socket, this rotates the whole ray.'
provenance:
  query: open-source dexterous hand
  seed: v012
  source: arxiv
  worker: v012
  batch: 2
---

# Servo-driven articulated metacarpal palm

Organism: Homo sapiens and Primates (metacarpal row with its own mobile joints under the fingers).

Structure. A palm hub in which the bones that carry the fingers are themselves hinged and individually driven, here by off-the-shelf Dynamixel servos at the joints plus fasteners and printed structural parts, rather than a single rigid plate as almost every other open hand uses.

Function. Cupping and spreading the palm redirects whole fingers instead of finger tips, which is what makes in-hand cube reorientation and a wrap around a large or awkward object possible without more tendons.

Mechanism. Putting the rotation axis at the metacarpal gives the finger a much longer moment arm for lateral motion than a knuckle-level abduction joint, so one servo moves the entire ray; ISyHand trains reinforcement policies in simulation and shows the articulated palm beats a fixed-palm version of its own design, and that it leads two comparable hands early in training. The cost is anthropomorphism: the palm no longer matches a human hand shape, which the authors accept as modest.

Scale: organism 60 to 105 mm; proposed brick 70 to 110 mm.

Other print evidence (not FDM):
- Palm, finger and servo-mount parts, '3D-printed parts' with off-the-shelf Dynamixel motors and fasteners; filament and process unstated in the abstract, Richardson 2025
- Cross-embodied co-design hands fabricated in under 24 hours from accessible components, print process not stated in the abstract, Fay 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236
- House of Dextra: Cross-embodied Co-design for Dexterous Hands (2025), arXiv:2512.03743
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. OVERLAP: mechanism-level sibling of blk_articulated_primate_palm_carpus and the library hub brick `palm`; the direct-drive abstraction is already parked as blk_joint_level_direct_drive_servo_finger (merged). New content: a measured claim that palm articulation beats a fixed palm in the SAME design (a controlled comparison, not a general assertion), and a servo-at-joint palm that maps onto our dxl_joint and dxl_wrist bricks. Abstract only - no full text was supplied for this hit - so every geometric field is unresolved and confidence is capped at 0.6; the single highest-value follow-up is the Dynamixel model and the horn-to-link mount. House of Dextra is cited because it generates palm, joint and finger morphology and fabricates with accessible components, i.e. independent support that palm-level articulation is a design dimension worth a template; it is not evidence for this specific mechanism. Contrasts with card 'Spring-return tendon abduction knuckle': that rotates the finger in its socket, this rotates the whole ray.
