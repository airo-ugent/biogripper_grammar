---
id: blk_spring_preloaded_pin_array_socket
name: Spring-preloaded pin-array socket
organism: None reported (the source is an engineering gripper; it states only that
  the pin array mimics the behaviour of soft grippers and names no organism)
structure: A gripping face built from many independent pins, each riding on its own
  compression spring in a prismatic bore, so the face is a comb of sliding styluses
  rather than a solid pad.
function: It gives a rigid gripper the conformability of a soft one and many more
  support points, so it can seize objects of arbitrary outline and then actually use
  them; the source demonstrates hammering and filing on a mobile manipulator rather
  than only pick-and-place.
mechanism: 'Each pin is semi-automatic: the spring pushes it out and the object pushes
  it back locally, so the array settles into a negative of the object silhouette and
  shares the load over the whole envelope instead of one or two tips. The reported
  comparison is a 2400 g payload against 800 g for a conventional RG2-FT and 400 g
  for a friction flat gripper, with grasping forces 1.17x and up to 23x higher, and
  6.6-21.7x fewer tool-manipulation errors with a hammer.'
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: pin diameter
  min: 3
  max: 8
  unit: mm
  note: my proposal; no dimensions in the abstract
- name: pin pitch
  min: 4
  max: 12
  unit: mm
  note: my proposal; pitch sets the smallest conformable feature radius
- name: pin stroke
  min: 5
  max: 20
  unit: mm
  note: my proposal for the spring return travel
- name: pins per face
  min: 25
  max: 200
  unit: count
  note: the mechanism is about support-point count, so this is the knob that matters
    most
- name: array face size
  min: 40
  max: 90
  unit: mm
  note: my proposal for a cobot fingertip/palm insert
- name: payload
  min: 400
  max: 2400
  unit: g
  note: 'measured: 2400 g pin array vs 800 g RG2-FT and 400 g friction flat gripper'
references:
- doi: 10.1109/tro.2025.3626656
  arxiv: null
  title: Frictional and Prismatic Pin-Array Gripper for Universal Gripping and Stable
    Tool Manipulation
  year: 2025
  resolved: true
tags:
- grasp
- conform
- lock
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps: ''Independently sprung hook cassette'' and ''Internal pin-array
  optical tactile fingertip'' are the sprung-array cousins already in the library,
  and ''Hook puncture anchor in foam'' is the engagement analogue once the pins are
  long enough to enter a sponge. The new content is the quantitative tool-use side
  (payload and grasping-force ratios versus two commercial grippers, and manipulation
  error while hammering and filing), which is the strongest argument in this batch
  for an array face that holds a wiping tool by many points. Only the abstract was
  available (no oa_url and no text_file), so every size here is my proposal, bio_scale_mm
  is really the plausible pin-field envelope of a 2.4 kg gripper rather than an organism,
  and the print claim is untested: FDM printing of the bores plus steel springs is
  my engineering judgement, not source evidence. Worth a follow-up fetch of the full
  text if dimensional data is needed.'
provenance:
  query: gripper tool holding wiping task robot
  seed: m027
  source: s2
  worker: m027
  batch: 3
---

# Spring-preloaded pin-array socket

Organism: None reported (the source is an engineering gripper; it states only that the pin array mimics the behaviour of soft grippers and names no organism).

Structure. A gripping face built from many independent pins, each riding on its own compression spring in a prismatic bore, so the face is a comb of sliding styluses rather than a solid pad.

Function. It gives a rigid gripper the conformability of a soft one and many more support points, so it can seize objects of arbitrary outline and then actually use them; the source demonstrates hammering and filing on a mobile manipulator rather than only pick-and-place.

Mechanism. Each pin is semi-automatic: the spring pushes it out and the object pushes it back locally, so the array settles into a negative of the object silhouette and shares the load over the whole envelope instead of one or two tips. The reported comparison is a 2400 g payload against 800 g for a conventional RG2-FT and 400 g for a friction flat gripper, with grasping forces 1.17x and up to 23x higher, and 6.6-21.7x fewer tool-manipulation errors with a hammer.

Scale: organism 50 to 150 mm; proposed brick 40 to 90 mm.

References:
- Frictional and Prismatic Pin-Array Gripper for Universal Gripping and Stable Tool Manipulation (2025), doi:10.1109/tro.2025.3626656

Notes. Overlaps: 'Independently sprung hook cassette' and 'Internal pin-array optical tactile fingertip' are the sprung-array cousins already in the library, and 'Hook puncture anchor in foam' is the engagement analogue once the pins are long enough to enter a sponge. The new content is the quantitative tool-use side (payload and grasping-force ratios versus two commercial grippers, and manipulation error while hammering and filing), which is the strongest argument in this batch for an array face that holds a wiping tool by many points. Only the abstract was available (no oa_url and no text_file), so every size here is my proposal, bio_scale_mm is really the plausible pin-field envelope of a 2.4 kg gripper rather than an organism, and the print claim is untested: FDM printing of the bores plus steel springs is my engineering judgement, not source evidence. Worth a follow-up fetch of the full text if dimensional data is needed.
