---
id: blk_damselfly_pestle_loop_release_lock
name: Damselfly pestle-loop release lock
organism: Ischnura elegans (blue-tailed damselfly, Zygoptera), pestle-shaped cilia
  of the wing arrester and their loop counterparts
structure: The arrester is a row of pestle-shaped cilia - a slim neck carrying a blunt
  bulbous head - that seat into loops or cones on the opposing wing surface; the engineered
  copy is a pestle-and-loop mechanical interlocker with a blunt head on a compliant
  stalk.
function: Parks the folded wings so they cannot shift or shear at rest, releases them
  in one stroke for flight, and protects the thin neck of the pestle from breaking
  under constant interlock and unlock.
mechanism: 'The bulb is pulled past the loop rim and then bears on the loop underside,
  so pull-out requires the loop to ride back over the head. Release is set by geometry
  rather than force: changing the angle between the vertical and the loop slides the
  pestle out at one angle and locks harder at another, which is how the mimic achieves
  a switchable peeling force. Because the head is blunt instead of sharp, it engages
  textile loops without cutting them and outlasted both a sharp hook and a mushroom
  tip over repeated cycling.'
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pestle_head_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed FDM value; no dimensions given for either the natural cilia or the
    interlocker
- name: neck_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: the slim neck is the compliance element and the wear-critical section
- name: head_to_neck_ratio
  min: 1.5
  max: 4.0
  unit: ratio
  note: proposed; the head must overhang the loop rim to bear on its underside
- name: loop_aperture_mm
  min: 0.9
  max: 3.0
  unit: mm
  note: counter-loop the pestle seats into; on a cleaning brick the terry or microfibre
    loop pile can be the counter-face
- name: engagement_angle_deg
  min: 0
  max: 90
  unit: deg
  note: 'the source''s switch: angle between vertical and loop sets the peeling force
    over 0.4-6.5 N'
- name: cycle_life
  min: 13
  max: 13
  unit: cycles
  note: the durability comparison in the source was made over 13 attachment-detachment
    cycles
- name: pitch_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed spacing for an array of pestle-loop pairs on a fingertip
references:
- doi: 10.3389/fnano.2021.667287
  arxiv: null
  title: Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion
  year: 2021
  resolved: true
tags:
- lock
- adhere
- capture
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'MEASURED VALUES: the pestle-loop mechanical interlocker (Jiao 2018, as reported
  in this review) gives a switchable peeling force from 0.4 to 6.5 N by changing the
  angle between the vertical and the loop, and the shape comparison found the pestle
  more durable than the hook and than the mushroom tip before and after 13 attachment-detachment
  cycles. No dimensions, cycle forces or stiffness values are reported for the natural
  damselfly arrester. The tenebrionid beetle Tenebrio molitor elytra-to-body lock
  in the same figure is the sister mechanism (Gorb and Popov 2002: numerous microhairs
  in contact give high lateral shear friction with minimal vertical lift-off), which
  is why this card is the release-controlled interlock rather than a raw hook. OVERLAP:
  pad_microspine and the ratchet lock; this is the non-cutting alternative to the
  hook bricks, useful where the gripper must hold terry cloth without pulling its
  loops out. It does not restate tip_bistable or any other snap brick - the pestle
  seat is passive. FDM VERDICT: no print process is named for the pestle-loop interlocker
  in the text I read, so both evidence lists are empty; a two-part TPU pestle plus
  a printed loop is the test build. Scales: bio unit taken as the arrester field at
  the wing base (source gives no numerals); printed brick 15-40 mm.'
provenance:
  query: bioinspired microhook 3D printing
  seed: h015
  source: openalex
  worker: h015
  batch: 4
---

# Damselfly pestle-loop release lock

Organism: Ischnura elegans (blue-tailed damselfly, Zygoptera), pestle-shaped cilia of the wing arrester and their loop counterparts.

Structure. The arrester is a row of pestle-shaped cilia - a slim neck carrying a blunt bulbous head - that seat into loops or cones on the opposing wing surface; the engineered copy is a pestle-and-loop mechanical interlocker with a blunt head on a compliant stalk.

Function. Parks the folded wings so they cannot shift or shear at rest, releases them in one stroke for flight, and protects the thin neck of the pestle from breaking under constant interlock and unlock.

Mechanism. The bulb is pulled past the loop rim and then bears on the loop underside, so pull-out requires the loop to ride back over the head. Release is set by geometry rather than force: changing the angle between the vertical and the loop slides the pestle out at one angle and locks harder at another, which is how the mimic achieves a switchable peeling force. Because the head is blunt instead of sharp, it engages textile loops without cutting them and outlasted both a sharp hook and a mushroom tip over repeated cycling.

Scale: organism 2 to 12 mm; proposed brick 15 to 40 mm.

References:
- Bioinspired Smart Materials With Externally-Stimulated Switchable Adhesion (2021), doi:10.3389/fnano.2021.667287

Notes. MEASURED VALUES: the pestle-loop mechanical interlocker (Jiao 2018, as reported in this review) gives a switchable peeling force from 0.4 to 6.5 N by changing the angle between the vertical and the loop, and the shape comparison found the pestle more durable than the hook and than the mushroom tip before and after 13 attachment-detachment cycles. No dimensions, cycle forces or stiffness values are reported for the natural damselfly arrester. The tenebrionid beetle Tenebrio molitor elytra-to-body lock in the same figure is the sister mechanism (Gorb and Popov 2002: numerous microhairs in contact give high lateral shear friction with minimal vertical lift-off), which is why this card is the release-controlled interlock rather than a raw hook. OVERLAP: pad_microspine and the ratchet lock; this is the non-cutting alternative to the hook bricks, useful where the gripper must hold terry cloth without pulling its loops out. It does not restate tip_bistable or any other snap brick - the pestle seat is passive. FDM VERDICT: no print process is named for the pestle-loop interlocker in the text I read, so both evidence lists are empty; a two-part TPU pestle plus a printed loop is the test build. Scales: bio unit taken as the arrester field at the wing base (source gives no numerals); printed brick 15-40 mm.
