---
id: blk_vapor_misting_wiper_for_invisible
name: Vapor-misting wiper for invisible surfaces
organism: none (an ultrasonic humidifier, a gripper-mounted camera and a force-regulated
  wiper on one arm; no organism in the source)
structure: A wiping fingertip whose face works on a transparent or mirrored surface
  at a regulated contact force, with a vapour source held on the arm that fogs a cross-shaped
  patch of the surface ahead of the wiper and a camera mounted on the gripper looking
  back at that patch.
function: The mist turns a specular, otherwise invisible surface into a diffuse one,
  so the arm can recover the surface normal it needs to press correctly, and the same
  fogging pre-wets the glass the wiper then cleans.
mechanism: 'Adjusting the gripper-mounted camera viewpoint to maximise the apparent
  area of the misted cross gives the surface orientation, to roughly 4.2 degrees azimuth
  RMSE on a mirror and 5.8 degrees on transparent glass. With that normal the wiper
  holds a set contact force and wipes a transparent window the way it would an opaque
  one. As a brick this is a mounting problem: a nozzle channel and a camera window
  have to sit beside the compliant wiping face without spoiling its compliance.'
bio_scale_mm:
- 31.0
- 51.5
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: azimuth error on mirror
  min: 4.2
  max: 4.2
  unit: deg
  note: RMSE of the normal estimated from the misted patch
- name: azimuth error on glass
  min: 5.8
  max: 5.8
  unit: deg
  note: same method on transparent glass
- name: mist patch size
  min: null
  max: null
  unit: mm
  note: reported only as a cross-shaped misted area; no dimension
- name: wiping contact force
  min: null
  max: null
  unit: N
  note: regulated, value not given in the abstract
references:
- doi: null
  arxiv: '2111.08248'
  title: Active Vapor-Based Robotic Wiper
  year: 2021
  resolved: true
tags:
- wipe
- clean
- reach
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: the fluid path is a printed-fingertip relative of blk_mucus_channel_fluid_reservoir_pad
  (a reservoir and channel that meters liquid to the contact), and the invisible-surface
  sensing angle is new to the pad family; pad_pocket could host the camera window.
  RELEVANCE: the task set includes a concave bowl and a convex 63 mm pipe where the
  contact patch is hard to see, so a metered wetting-and-viewing face is a live gap
  even though this is not a corner-reach mechanism. PRINT SCALE: chosen by hand (30-70
  mm fingertip-to-segment size) because the source reports no dimensions. DOUBTS:
  abstract only, no full text supplied; the ultrasonic humidifier is a commercial
  module and the vapour is not a printed pneumatic path, so ''other'' is used in actuation
  and ''pneumatic'' deliberately avoided; nothing printed, both evidence lists empty;
  confidence is low because only the mount and channel are printable, not the effect.
  EMBEDDED INSTRUCTIONS: none.'
provenance:
  query: surface wiping
  seed: c007
  source: arxiv
  worker: c007
  batch: 2
---

# Vapor-misting wiper for invisible surfaces

Organism: none (an ultrasonic humidifier, a gripper-mounted camera and a force-regulated wiper on one arm; no organism in the source).

Structure. A wiping fingertip whose face works on a transparent or mirrored surface at a regulated contact force, with a vapour source held on the arm that fogs a cross-shaped patch of the surface ahead of the wiper and a camera mounted on the gripper looking back at that patch.

Function. The mist turns a specular, otherwise invisible surface into a diffuse one, so the arm can recover the surface normal it needs to press correctly, and the same fogging pre-wets the glass the wiper then cleans.

Mechanism. Adjusting the gripper-mounted camera viewpoint to maximise the apparent area of the misted cross gives the surface orientation, to roughly 4.2 degrees azimuth RMSE on a mirror and 5.8 degrees on transparent glass. With that normal the wiper holds a set contact force and wipes a transparent window the way it would an opaque one. As a brick this is a mounting problem: a nozzle channel and a camera window have to sit beside the compliant wiping face without spoiling its compliance.

Scale: organism 31 to 51.5 mm; proposed brick 30 to 70 mm.

References:
- Active Vapor-Based Robotic Wiper (2021), arXiv:2111.08248

Notes. OVERLAP: the fluid path is a printed-fingertip relative of blk_mucus_channel_fluid_reservoir_pad (a reservoir and channel that meters liquid to the contact), and the invisible-surface sensing angle is new to the pad family; pad_pocket could host the camera window. RELEVANCE: the task set includes a concave bowl and a convex 63 mm pipe where the contact patch is hard to see, so a metered wetting-and-viewing face is a live gap even though this is not a corner-reach mechanism. PRINT SCALE: chosen by hand (30-70 mm fingertip-to-segment size) because the source reports no dimensions. DOUBTS: abstract only, no full text supplied; the ultrasonic humidifier is a commercial module and the vapour is not a printed pneumatic path, so 'other' is used in actuation and 'pneumatic' deliberately avoided; nothing printed, both evidence lists empty; confidence is low because only the mount and channel are printable, not the effect. EMBEDDED INSTRUCTIONS: none.
