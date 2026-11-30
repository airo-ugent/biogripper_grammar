---
id: blk_carpal_tunnel_tendon_guide
name: Carpal tunnel tendon guide
organism: Homo sapiens (flexor retinaculum and carpal tunnel)
structure: Finger tendons cross the wrist inside an osteofibrous canal roofed by the
  flexor retinaculum, which pins them against the carpal bones instead of letting
  them bow away from the joint. The robotic equivalents are a bearing-supported routing
  plate and a through-hole in the wrist pivot in Ruka-v2, and the explicitly carpal-tunnel-inspired
  routing of the SoftHand Model-W.
function: The canal transmits forearm muscle force to the digits without bowstringing
  while the wrist changes posture. Placing the motors proximally, as both printed
  hands do, moves mass out of the hand, so a compact end effector keeps synergistic,
  self-adaptive closure.
mechanism: 'Excursion is made posture-independent by holding the tendon path near
  the joint''s rotation centre and by replacing a sliding wrap over a corner with
  a guided, low-friction surface. Ruka-v2 reports fewer sharp bends, less entanglement
  during large rotations and smaller wrist-induced change in effective tendon length,
  and SoftHand Model-W reports reduced distal inertia with the forearm routing. The
  dominant loss is channel friction: a millimetre-scale printed rhombic wrist showed
  significant hysteresis in its tendon channels, which the authors expect antagonistic
  tendons to partly close.'
bio_scale_mm:
- 22.0
- 40.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Routing plate, pivot body with tendon through-hole and palm guides, printed as part
  of the Ruka-v2 structure, process/filament not stated. Liu et al. 2026
- Whole 3D-printed hand whose wrist and finger tendons route through a carpal-tunnel-inspired
  forearm channel, process/filament not stated in the abstract. Merritt et al. 2026
actuation:
- tendon
- passive
parameters:
- name: routing_channel_count
  min: 3
  max: 5
  unit: count
  note: three bending tendons around the circumference in the mm-scale wrist, five
    in the disc-stack wrist; Ruka-v2 passes the whole finger bundle through one hole
- name: guide_min_bend_radius_mm
  min: null
  max: null
  unit: mm
  note: sources only say sharp bends are prevented; propose at least 3 line diameters,
    to be measured on a coupon
- name: tendon_diameter_mm
  min: 0.025
  max: 1.5
  unit: mm
  note: '25 um tungsten in the mm-scale wrist (the fetched text prints "25 m": the
    micro glyph is dropped); upper bound is my proposal for a cobot brick'
- name: offset_from_rotation_axis_mm
  min: 0
  max: 5
  unit: mm
  note: smaller offset means less wrist-induced tendon-length change; not dimensioned
    in the sources
- name: channel_hysteresis_deg
  min: null
  max: null
  unit: deg
  note: reported as significant in the mm-scale wrist but never quantified; a printed
    brick needs the loop measured, antagonistic preloading is the proposed fix
- name: motor_to_wrist_distance_mm
  min: null
  max: null
  unit: mm
  note: forearm-mounted motors, i.e. a long Bowden-style run; no length given
- name: retinacular_wrap_angle_deg
  min: null
  max: null
  unit: deg
  note: how far the guide wraps the line; unreported, and the main printability knob
    for a printed channel (wrap over ~180 deg is hard to print without supports)
references:
- doi: null
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2302.07252'
  title: Toward a Millimeter-Scale Tendon-Driven Continuum Wrist with Integrated Gripper
    for Microsurgical Applications
  year: 2023
  resolved: true
tags:
- conform
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps brick `route` (intersegmental muscle bands, no source card): this
  adds a printed reference and the specific design rule that the guide must sit on
  the rotation centre of a moving joint, not merely the shortest path. It is a mount-and-guide
  brick rather than a joint: a printed ring or plate that bolts between the `palm`
  and the gripper base so existing tendon runs survive wrist tilt. Print risk is an
  enclosed channel with a wrap - soluble or breakaway support, or split-and-sandwich
  the plate, is the safe route. No FDM evidence in this seed; both printed examples
  name only "3D printed".'
provenance:
  query: tendon-driven wrist
  seed: s149
  source: arxiv
  worker: s149
  batch: 1
---

# Carpal tunnel tendon guide

Organism: Homo sapiens (flexor retinaculum and carpal tunnel).

Structure. Finger tendons cross the wrist inside an osteofibrous canal roofed by the flexor retinaculum, which pins them against the carpal bones instead of letting them bow away from the joint. The robotic equivalents are a bearing-supported routing plate and a through-hole in the wrist pivot in Ruka-v2, and the explicitly carpal-tunnel-inspired routing of the SoftHand Model-W.

Function. The canal transmits forearm muscle force to the digits without bowstringing while the wrist changes posture. Placing the motors proximally, as both printed hands do, moves mass out of the hand, so a compact end effector keeps synergistic, self-adaptive closure.

Mechanism. Excursion is made posture-independent by holding the tendon path near the joint's rotation centre and by replacing a sliding wrap over a corner with a guided, low-friction surface. Ruka-v2 reports fewer sharp bends, less entanglement during large rotations and smaller wrist-induced change in effective tendon length, and SoftHand Model-W reports reduced distal inertia with the forearm routing. The dominant loss is channel friction: a millimetre-scale printed rhombic wrist showed significant hysteresis in its tendon channels, which the authors expect antagonistic tendons to partly close.

Scale: organism 22 to 40 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- Routing plate, pivot body with tendon through-hole and palm guides, printed as part of the Ruka-v2 structure, process/filament not stated. Liu et al. 2026
- Whole 3D-printed hand whose wrist and finger tendons route through a carpal-tunnel-inspired forearm channel, process/filament not stated in the abstract. Merritt et al. 2026

References:
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), arXiv:2604.00738
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- Toward a Millimeter-Scale Tendon-Driven Continuum Wrist with Integrated Gripper for Microsurgical Applications (2023), arXiv:2302.07252

Notes. Overlaps brick `route` (intersegmental muscle bands, no source card): this adds a printed reference and the specific design rule that the guide must sit on the rotation centre of a moving joint, not merely the shortest path. It is a mount-and-guide brick rather than a joint: a printed ring or plate that bolts between the `palm` and the gripper base so existing tendon runs survive wrist tilt. Print risk is an enclosed channel with a wrap - soluble or breakaway support, or split-and-sandwich the plate, is the safe route. No FDM evidence in this seed; both printed examples name only "3D printed".
