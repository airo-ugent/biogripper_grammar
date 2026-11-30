---
id: blk_tendon_routed_through_joint_centres
name: Tendon routed through joint centres
organism: Homo sapiens (finger flexor and extensor tendons crossing three joints)
structure: In a human finger the long flexor tendons run along the volar side and
  the extensor mechanism along the dorsal side, each crossing the metacarpophalangeal,
  proximal and distal joints at a nearly constant moment arm. The printed equivalent
  is a three-segment finger chain in which two cords are anchored on opposite sides
  of every joint frame, 90 degrees out of phase about that joint's rotation axis,
  and every cord path is laid through the centres of rotation of the joints it passes.
function: One forearm muscle flexes all three joints in a fixed order while the antagonistic
  extensor returns them, so the nervous system commands a curl instead of three angles.
  In a robotic finger the same routing gives a back-drivable, sensor-free adaptive
  curl and removes the pulleys, sheaves and shafts that a prosthetic hand has no room
  or mass budget for.
mechanism: Because the cord's line of action passes through the centre of rotation
  of each joint it serves, its moment arm does not change as the neighbouring joint
  turns, so the cord neither goes slack nor runs over-taut and one cord can drive
  three joints reliably without a take-up spring. Extension is passive, from an extending
  spring at each joint or the antagonistic dorsal cord, leaving a compliant back-drivable
  finger that adapts to shape. In the Ryu build the distal joint is driven directly
  while the two proximal joints add spring-compliant passive DoF, and the tendon diameter
  is set equal to every joint-pin diameter so all moment arms match.
bio_scale_mm:
- 70.0
- 95.0
print_scale_mm:
- 70.0
- 120.0
fdm_evidence: []
other_print_evidence:
- InMoov cable-driven hand used as the mechanical plant, 3D-printed and assembled
  for under 100 US dollars, with high-density polyethylene cables as tendon proxies
  each flexing MCP, DIP and PIP together and an extending spring in each joint for
  passive extension; print process not stated, Niu 2020
- 'Finger modules printed in nylon by multi-jet-fusion: tendon-driven distal joint,
  spring-passive proximal and middle joints, tendon and joint-pin diameters set equal;
  process is MJF, not filament, Ryu 2020'
actuation:
- tendon
- passive
- servo
- host_jaw
parameters:
- name: joints driven by one cord
  min: 2
  max: 3
  unit: count
  note: MCP, PIP and DIP in both printed builds
- name: anchor phase offset about joint axis
  min: 90
  max: 90
  unit: deg
  note: flexor and extensor cord ends fixed on opposite sides of each joint frame
- name: tendon to joint-pin diameter ratio
  min: 1
  max: 1
  unit: none
  note: Ryu sets d1 equal to d2 equal to d3 equal to d4 so every joint shares one
    moment arm; absolute diameter falls beyond the fetched text cut
- name: flexion range
  min: 0
  max: 90
  unit: deg
  note: actuated coupled motion
- name: self-adaptive extra rotation
  min: 0
  max: 25
  unit: deg
  note: spring-compliant joints past the coupled range
- name: passive joint return stiffness
  min: 60
  max: 640
  unit: N/m
  note: range the printed InMoov hand reached under the reflex controller; a printed
    element sets only the passive floor of it
- name: sustained grasp load
  min: 40
  max: 40
  unit: N
  note: Niu 2020 with the 3D-printed cable-driven hand; adult human 95 N
- name: cord material
  min: null
  max: null
  unit: none
  note: high-density polyethylene cable used as the tendon proxy; an in-situ printed
    TPU cord or a braid is the FDM route
references:
- doi: 10.3390/app10103536
  arxiv: null
  title: Development of a Lightweight Prosthetic Hand for Patients with Amputated
    Fingers
  year: 2020
  resolved: true
- doi: 10.1007/s10439-020-02596-9
  arxiv: null
  title: Neuromorphic Model of Reflex for Realtime Human-Like Compliant Control of
    Prosthetic Hand
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: strongest candidate source card for route (registry gap, biology
  listed as intersegmental muscle bands) and it also supports return_strip, the passive
  extension spring standing in for the extensor mechanism, and dxl_joint, one servo
  at the base with passive joints distal. Seeds s200 and s207 run in this same batch
  and will probably produce near-duplicates, so the curator should merge. Print scale:
  a full three-segment finger, 70 to 120 mm, matching the printed prosthetic fingers
  these sources built rather than a single segment. Caveats: both print records are
  non-filament (unstated process and MJF nylon), the absolute tendon and pin diameters
  and the per-joint spring rates sit beyond the 20k-character cut of the fetched texts,
  and the 60 to 640 N/m figure is a controller-produced hand stiffness, not a printed
  part property, so read it as a target envelope rather than a template span.'
provenance:
  query: adaptive prosthetic hand compliant fingers
  seed: s202
  source: openalex
  worker: s202
  batch: 1
---

# Tendon routed through joint centres

Organism: Homo sapiens (finger flexor and extensor tendons crossing three joints).

Structure. In a human finger the long flexor tendons run along the volar side and the extensor mechanism along the dorsal side, each crossing the metacarpophalangeal, proximal and distal joints at a nearly constant moment arm. The printed equivalent is a three-segment finger chain in which two cords are anchored on opposite sides of every joint frame, 90 degrees out of phase about that joint's rotation axis, and every cord path is laid through the centres of rotation of the joints it passes.

Function. One forearm muscle flexes all three joints in a fixed order while the antagonistic extensor returns them, so the nervous system commands a curl instead of three angles. In a robotic finger the same routing gives a back-drivable, sensor-free adaptive curl and removes the pulleys, sheaves and shafts that a prosthetic hand has no room or mass budget for.

Mechanism. Because the cord's line of action passes through the centre of rotation of each joint it serves, its moment arm does not change as the neighbouring joint turns, so the cord neither goes slack nor runs over-taut and one cord can drive three joints reliably without a take-up spring. Extension is passive, from an extending spring at each joint or the antagonistic dorsal cord, leaving a compliant back-drivable finger that adapts to shape. In the Ryu build the distal joint is driven directly while the two proximal joints add spring-compliant passive DoF, and the tendon diameter is set equal to every joint-pin diameter so all moment arms match.

Scale: organism 70 to 95 mm; proposed brick 70 to 120 mm.

Other print evidence (not FDM):
- InMoov cable-driven hand used as the mechanical plant, 3D-printed and assembled for under 100 US dollars, with high-density polyethylene cables as tendon proxies each flexing MCP, DIP and PIP together and an extending spring in each joint for passive extension; print process not stated, Niu 2020
- Finger modules printed in nylon by multi-jet-fusion: tendon-driven distal joint, spring-passive proximal and middle joints, tendon and joint-pin diameters set equal; process is MJF, not filament, Ryu 2020

References:
- Development of a Lightweight Prosthetic Hand for Patients with Amputated Fingers (2020), doi:10.3390/app10103536
- Neuromorphic Model of Reflex for Realtime Human-Like Compliant Control of Prosthetic Hand (2020), doi:10.1007/s10439-020-02596-9

Notes. Overlap: strongest candidate source card for route (registry gap, biology listed as intersegmental muscle bands) and it also supports return_strip, the passive extension spring standing in for the extensor mechanism, and dxl_joint, one servo at the base with passive joints distal. Seeds s200 and s207 run in this same batch and will probably produce near-duplicates, so the curator should merge. Print scale: a full three-segment finger, 70 to 120 mm, matching the printed prosthetic fingers these sources built rather than a single segment. Caveats: both print records are non-filament (unstated process and MJF nylon), the absolute tendon and pin diameters and the per-joint spring rates sit beyond the 20k-character cut of the fetched texts, and the 60 to 640 N/m figure is a controller-produced hand stiffness, not a printed part property, so read it as a target envelope rather than a template span.
