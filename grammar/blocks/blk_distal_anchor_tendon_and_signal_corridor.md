---
id: blk_distal_anchor_tendon_and_signal_corridor
name: Distal-anchor tendon and signal corridor
organism: Homo sapiens digit (flexor tendon sharing the digital sheath with the proper
  palmar digital artery and nerve); engineered counterpart in the OpenHand Model O
structure: 'One finger carries both the power path and the data path: a braided polyethylene
  tendon and a ribbon cable from a processing board in the palm base run down the
  same finger to the terminal link, where the cable feeds a camera and four LEDs and
  the tendon is tied off at the base of that link.'
function: It lets the terminal brick be exchanged - rigid pad, tactile tip, scoop
  - without re-routing the drive or opening the palm, and it brings the signal back
  from inside the tip. This is how three tactile fingertips were added to a 4-DoF
  hand with only a marginal increase in base size.
mechanism: Anchoring the tendon at the base of the distal link makes everything beyond
  that anchor a bolt-on payload, so the terminal element can change while the actuation
  principle does not. The signal path runs parallel to the tendon down the finger
  rather than through the hinge axes, so joint motion does not load either path, and
  the processing electronics stay in the palm base.
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- The finger carrying the tendon and ribbon cable is the ABS 3D-printed Model O link
  set, process not stated in the source; the camera module is 'connected to the finger'
  at the distal link - James et al. 2019 (arXiv 1907.07535)
actuation:
- tendon
- servo
- other
parameters:
- name: tendon anchors per finger
  min: 1
  max: 1
  unit: count
  note: at the base of the distal phalanx, which is what makes the tip swappable
- name: signal ribbons per finger
  min: 1
  max: 1
  unit: count
  note: one ribbon cable per fingertip camera, plus a separate power cable to the
    LEDs
- name: processing units in palm base
  min: 3
  max: 3
  unit: count
  note: one JeVois vision module per finger, housed with the four servos
- name: sensing tips per hand
  min: 3
  max: 3
  unit: count
  note: one per finger, each replacing a distal phalanx
- name: tendon routing offset
  min: null
  max: null
  unit: mm
  note: '''down the centre of the finger'' per the source; no offset or duct dimension
    given'
- name: terminal-link enlargement
  min: null
  max: null
  unit: mm
  note: stated only as 'minimally enlarged' to house the sensor (design goal 2)
references:
- doi: null
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered
    tactile robot hand'
  year: 2019
  resolved: true
tags:
- grasp
- reach
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Interface brick rather than a grasp mechanism: overlaps blk_flexor_tendon_sheath_and_insertion
  (the biological distal insertion is the twin of this base-of-phalanx tie-off), blk_carpal_tunnel_shared_flexor_tendon
  and blk_bidirectional_antagonistic_tendon_routing, and it is the natural partner
  of the route family. New content is co-routing a signal path with the tendon in
  the same finger and keeping the anchor proximal to the swappable tip, which is the
  connector rule a brick grammar needs. bio_scale_mm is my own estimate for a human
  finger, no source dimension. ''other'' in actuation stands for the electrical signal
  path sharing the corridor. Confidence 0.7: a PETG/PLA finger with a tendon duct
  and a parallel cable duct prints easily, but the paper does not detail the duct
  geometry.'
provenance:
  query: OpenHand underactuated
  seed: v017
  source: arxiv
  worker: v017
  batch: 2
---

# Distal-anchor tendon and signal corridor

Organism: Homo sapiens digit (flexor tendon sharing the digital sheath with the proper palmar digital artery and nerve); engineered counterpart in the OpenHand Model O.

Structure. One finger carries both the power path and the data path: a braided polyethylene tendon and a ribbon cable from a processing board in the palm base run down the same finger to the terminal link, where the cable feeds a camera and four LEDs and the tendon is tied off at the base of that link.

Function. It lets the terminal brick be exchanged - rigid pad, tactile tip, scoop - without re-routing the drive or opening the palm, and it brings the signal back from inside the tip. This is how three tactile fingertips were added to a 4-DoF hand with only a marginal increase in base size.

Mechanism. Anchoring the tendon at the base of the distal link makes everything beyond that anchor a bolt-on payload, so the terminal element can change while the actuation principle does not. The signal path runs parallel to the tendon down the finger rather than through the hinge axes, so joint motion does not load either path, and the processing electronics stay in the palm base.

Scale: organism 50 to 100 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- The finger carrying the tendon and ribbon cable is the ABS 3D-printed Model O link set, process not stated in the source; the camera module is 'connected to the finger' at the distal link - James et al. 2019 (arXiv 1907.07535)

References:
- Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered tactile robot hand (2019), arXiv:1907.07535

Notes. Interface brick rather than a grasp mechanism: overlaps blk_flexor_tendon_sheath_and_insertion (the biological distal insertion is the twin of this base-of-phalanx tie-off), blk_carpal_tunnel_shared_flexor_tendon and blk_bidirectional_antagonistic_tendon_routing, and it is the natural partner of the route family. New content is co-routing a signal path with the tendon in the same finger and keeping the anchor proximal to the swappable tip, which is the connector rule a brick grammar needs. bio_scale_mm is my own estimate for a human finger, no source dimension. 'other' in actuation stands for the electrical signal path sharing the corridor. Confidence 0.7: a PETG/PLA finger with a tendon duct and a parallel cable duct prints easily, but the paper does not detail the duct geometry.
