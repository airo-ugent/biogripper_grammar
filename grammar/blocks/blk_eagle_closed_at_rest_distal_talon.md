---
id: blk_eagle_closed_at_rest_distal_talon
name: Eagle closed-at-rest distal talon
organism: Aquila (eagle), raptor foot
structure: 'A digit chain whose flexors dominate at rest: the toes sit curled and
  are actively stretched only in the last moment before the strike, with rotation
  concentrated at the front-most joint while the tarsus barely moves, and the grip
  strength coming from the upper leg.'
function: Keeps the talons shut and ready during flight with no muscular effort, then
  drives them into prey with a short, stiff, distal rotation instead of a long sweeping
  toe curl.
mechanism: Because the digit is prestressed toward the closed state, holding needs
  no power and only opening does, and placing the actuator as far forward as possible
  narrows the rotating zone onto the talon joint, which raises force output at moderate
  deflections (up to about 25 deg). A printed one-hinge toe of this concept was prestressed
  with a 1 mm stretch cord at roughly 0.2 N and measured 14.2 % higher peak force
  than the same finger with the actuator on the inside and no prestress. The flexed-at-rest
  posture also increases the bearing surface of the enclosed object, so a loosely
  closed hand scoops and keeps thin and soft stock.
bio_scale_mm:
- 20.0
- 150.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- PLA-printed gripper finger plates, backplate and hinge sandwich, printing process
  not stated in the text I read, Tscholl 2022
actuation:
- passive
- tendon
- servo
- other
parameters:
- name: prestress_cord_diameter
  min: 1
  max: 1
  unit: mm
  note: stretchable cord standing in for a spring; sets the closed-at-rest torque
- name: prestress_force
  min: 0.2
  max: 0.2
  unit: N
  note: initial prestress applied to the inverse (closed-by-default) finger
- name: peak_force_gain
  min: 14.2
  max: 14.2
  unit: '%'
  note: inverse prestressed finger vs an otherwise matching non-prestressed one-hinge
    finger
- name: joint_deflection_max
  min: 0
  max: 25
  unit: deg
  note: the stacked-pouch hybrid joint reaches its best force in this moderate-deflection
    band
- name: actuator_pouch_length
  min: 40
  max: 40
  unit: mm
  note: baseline pouch geometry 40 x 10 x 10 mm; a printed finger should match its
    rotating-zone length
- name: actuator_pouch_width
  min: 6
  max: 10
  unit: mm
  note: 6 mm used on the inverse finger, 10 mm baseline; narrower keeps the toe compact
- name: hinge_layer
  min: null
  max: null
  unit: mm
  note: adhesive-tape hinge sandwiched between plates for robustness; printed flexure
    is the analogue
references:
- doi: 10.1007/978-3-031-25555-7_25
  arxiv: '2205.13011'
  title: Flying Hydraulically Amplified Electrostatic Gripper System for Aerial Object
    Manipulation
  year: 2022
  resolved: true
tags:
- grasp
- lock
- wrap
confidence: 0.55
status: verified
restricted: false
notes: 'Off-class harvest from this seed''s hit list (the query was monkey-tail; this
  paper is eagle-foot with scorpion-tail and spider-joint pouch stacks), kept because
  the transferable part is a purely mechanical finger concept. This is the card that
  could seed the empty `return_strip` antagonist brick: a closed-at-rest digit held
  by an elastic cord, opened by the host jaw or one servo, holding media with zero
  power, +14.2 % peak force over the same geometry without prestress. CAVEATS: the
  source''s actuation is hydraulically amplified electrostatic (HASEL), out of scope,
  and its Mylar pouches were heat-sealed on a modified printer, not printed as structure,
  so no FDM claim is made; PLA parts are recorded under other_print_evidence because
  the text I read does not name the process. bio_scale_mm [20, 150] mm is my general-knowledge
  order of magnitude for a large eagle''s talon and foot - the fetched text gives
  no biological dimension. print_scale_mm [25, 80] mm is the printed toe band (40
  mm pouch length plus plate margins). No existing brick covers a prestressed inverse
  finger.'
provenance:
  query: monkey tail inspired soft gripper
  seed: s011
  source: s2
  worker: s011
  batch: 1
---

# Eagle closed-at-rest distal talon

Organism: Aquila (eagle), raptor foot.

Structure. A digit chain whose flexors dominate at rest: the toes sit curled and are actively stretched only in the last moment before the strike, with rotation concentrated at the front-most joint while the tarsus barely moves, and the grip strength coming from the upper leg.

Function. Keeps the talons shut and ready during flight with no muscular effort, then drives them into prey with a short, stiff, distal rotation instead of a long sweeping toe curl.

Mechanism. Because the digit is prestressed toward the closed state, holding needs no power and only opening does, and placing the actuator as far forward as possible narrows the rotating zone onto the talon joint, which raises force output at moderate deflections (up to about 25 deg). A printed one-hinge toe of this concept was prestressed with a 1 mm stretch cord at roughly 0.2 N and measured 14.2 % higher peak force than the same finger with the actuator on the inside and no prestress. The flexed-at-rest posture also increases the bearing surface of the enclosed object, so a loosely closed hand scoops and keeps thin and soft stock.

Scale: organism 20 to 150 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- PLA-printed gripper finger plates, backplate and hinge sandwich, printing process not stated in the text I read, Tscholl 2022

References:
- Flying Hydraulically Amplified Electrostatic Gripper System for Aerial Object Manipulation (2022), doi:10.1007/978-3-031-25555-7_25

Notes. Off-class harvest from this seed's hit list (the query was monkey-tail; this paper is eagle-foot with scorpion-tail and spider-joint pouch stacks), kept because the transferable part is a purely mechanical finger concept. This is the card that could seed the empty `return_strip` antagonist brick: a closed-at-rest digit held by an elastic cord, opened by the host jaw or one servo, holding media with zero power, +14.2 % peak force over the same geometry without prestress. CAVEATS: the source's actuation is hydraulically amplified electrostatic (HASEL), out of scope, and its Mylar pouches were heat-sealed on a modified printer, not printed as structure, so no FDM claim is made; PLA parts are recorded under other_print_evidence because the text I read does not name the process. bio_scale_mm [20, 150] mm is my general-knowledge order of magnitude for a large eagle's talon and foot - the fetched text gives no biological dimension. print_scale_mm [25, 80] mm is the printed toe band (40 mm pouch length plus plate margins). No existing brick covers a prestressed inverse finger.
