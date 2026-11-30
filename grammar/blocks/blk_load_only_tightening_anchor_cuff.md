---
id: blk_load_only_tightening_anchor_cuff
name: Load-only tightening anchor cuff
organism: Homo sapiens (adult forearm and wrist used as the anchor base)
structure: A corset-like band of three stacked layers that wraps the limb, tensioned
  by a line running through a moving pulley, plus a hard printed armlet at the wrist
  that carries the tendon channel and the load pad.
function: 'For the wearer it lets a cable-driven device pull on the wrist without
  the cuff being cinched hard enough to cause pressure problems in long use: the band
  compresses the limb only in the anchoring phase, then releases.'
mechanism: One pulling line redirected through a moving pulley multiplies band tension,
  so clamp force rises with the assist force instead of being set once at donning;
  friction between the layered band and the limb then reacts the tendon pull so the
  wrist line can develop torque without the device sliding proximally. The three layers
  separate tensioning line, load spreading and skin facing, which is what keeps the
  pressure tolerable under load.
bio_scale_mm:
- 35.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Custom wrist armlet holding the tendon path and reacting torque along the assist
  direction, 3D printed, material and process not stated, Choi 2019
actuation:
- tendon
- servo
- passive
parameters:
- name: band_layers
  min: 3
  max: 3
  unit: layers
  note: 'source: three-layered structure in the active anchor'
- name: cuff_inner_diameter
  min: 35
  max: 60
  unit: mm
  note: proposed adult forearm range; source reports no mm
- name: band_width
  min: 15
  max: 35
  unit: mm
  note: proposed; wider band spreads the anchoring pressure
- name: pulley_mechanical_advantage
  min: 1.5
  max: 2
  unit: ratio
  note: scout inference from a single moving pulley in the anchor line; the source
    states the mechanism and its aim (higher force-transmission efficiency), not the
    ratio
- name: armlet_tendon_channel_width
  min: 3
  max: 8
  unit: mm
  note: proposed channel that holds the tendon path in the printed armlet
- name: armlet_wall
  min: 1.5
  max: 3
  unit: mm
  note: proposed PETG/PLA wall for a torque-transmitting printed cuff shell
references:
- doi: 10.1109/lra.2019.2931607
  arxiv: null
  title: 'Exo-Wrist: A Soft Tendon-Driven Wrist-Wearable Robot With Active Anchor
    for Dart-Throwing Motion in Hemiplegic Patients'
  year: 2019
  resolved: true
- doi: 10.1088/2516-1091/add8d5
  arxiv: null
  title: 'Hand exoprosthesis mechatronic structure and actuation approaches: a systematic
    review of recent developments and trends'
  year: 2025
  resolved: true
tags:
- wrap
- lock
- conform
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'No existing brick covers the reaction/anchor half of a tendon system: route,
  pulley and wrist bricks all assume the gripper body is an infinite anchor. As a
  brick this is a printed tendon-anchor collar, useful where a scraping wrist must
  react a large tendon force on a compliant mount, or for clamping a tool onto a host
  jaw. Overlaps conceptually blk_tensioned_hyoid_wrap_around_band, blk_constrictor_loop_against_high_friction_pad,
  blk_earthworm_peristaltic_anchoring_setae and blk_friction_plug_anchor_in_a_tube
  (wrap-tension anchoring); the load-only tightening through a moving pulley and the
  three-layer pressure split are new. bio_scale_mm is an adult forearm assumption,
  not a source measurement. The 2025 review is cited only for its abstract-level finding
  that tendon-pulley plus linkage transmission with passive springs or clutches dominates
  this device class and that additive manufacturing is now the usual route.'
provenance:
  query: tendon-driven hand Dynamixel spool pulley 3D printed
  seed: v023
  source: s2
  worker: v023
  batch: 2
---

# Load-only tightening anchor cuff

Organism: Homo sapiens (adult forearm and wrist used as the anchor base).

Structure. A corset-like band of three stacked layers that wraps the limb, tensioned by a line running through a moving pulley, plus a hard printed armlet at the wrist that carries the tendon channel and the load pad.

Function. For the wearer it lets a cable-driven device pull on the wrist without the cuff being cinched hard enough to cause pressure problems in long use: the band compresses the limb only in the anchoring phase, then releases.

Mechanism. One pulling line redirected through a moving pulley multiplies band tension, so clamp force rises with the assist force instead of being set once at donning; friction between the layered band and the limb then reacts the tendon pull so the wrist line can develop torque without the device sliding proximally. The three layers separate tensioning line, load spreading and skin facing, which is what keeps the pressure tolerable under load.

Scale: organism 35 to 60 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Custom wrist armlet holding the tendon path and reacting torque along the assist direction, 3D printed, material and process not stated, Choi 2019

References:
- Exo-Wrist: A Soft Tendon-Driven Wrist-Wearable Robot With Active Anchor for Dart-Throwing Motion in Hemiplegic Patients (2019), doi:10.1109/lra.2019.2931607
- Hand exoprosthesis mechatronic structure and actuation approaches: a systematic review of recent developments and trends (2025), doi:10.1088/2516-1091/add8d5

Notes. No existing brick covers the reaction/anchor half of a tendon system: route, pulley and wrist bricks all assume the gripper body is an infinite anchor. As a brick this is a printed tendon-anchor collar, useful where a scraping wrist must react a large tendon force on a compliant mount, or for clamping a tool onto a host jaw. Overlaps conceptually blk_tensioned_hyoid_wrap_around_band, blk_constrictor_loop_against_high_friction_pad, blk_earthworm_peristaltic_anchoring_setae and blk_friction_plug_anchor_in_a_tube (wrap-tension anchoring); the load-only tightening through a moving pulley and the three-layer pressure split are new. bio_scale_mm is an adult forearm assumption, not a source measurement. The 2025 review is cited only for its abstract-level finding that tendon-pulley plus linkage transmission with passive springs or clutches dominates this device class and that additive manufacturing is now the usual route.
