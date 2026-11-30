---
id: blk_drawstring_cinch_envelope_pocket
name: Drawstring cinch envelope pocket
organism: None reported (drawstring-bag cinch; the source gives a robot, not an organism)
structure: A pair of facing TPU pockets, each a curved band about 61 mm of arc carrying
  two hollow cushion tubes of 6.5 mm outer diameter with a steel wire threaded through
  them and the far ends crimped together. Wall thickness is 0.4 mm, part of the webbing
  between the tubes is perforated to soften the band, and the pockets sit on a rigid
  mount that routes the wires.
function: It envelops soft fruit of varying size and holds it with pressure spread
  over the whole band instead of concentrated contact points, so tomato harvesting
  ran with 0% immediate damage and under 9% bruising after five days. The tubes at
  the top and bottom of the band also stop the fruit sliding out during the lift.
mechanism: Pulling the wire shortens the band's effective length, so the fixed-length
  tube gathers the pocket edges inward and the ring cinches on the object as a drawstring
  closes a bag. The compliant TPU conforms to the surface, and any attempt to pull
  the object out tensions the upper cable run, increasing its inward force component
  so the grasp tightens against escape. A separate wire pair pulls the pockets apart
  to open, and a servo current set-point (100 mA in the source) fixes how tight the
  cinch becomes, the motor's rotational velocity decaying to zero when the grip is
  complete.
bio_scale_mm:
- 6.5
- 61.0
print_scale_mm:
- 6.5
- 120.0
fdm_evidence: []
other_print_evidence:
- Cinching pockets in TPU 95A, 0.4 mm wall, 3.94 g total (print process unstated by
  the paper), Patel et al. 2025
- Upper pocket mount, motor base and electronics mount in PLA (print process unstated),
  Patel et al. 2025
actuation:
- servo
- tendon
- passive
parameters:
- name: cushion tube outer diameter
  min: 6.5
  max: 6.5
  unit: mm
  note: single reported value; the source states a softer touch is obtained by increasing
    tube number or diameter
- name: cushion tubes per pocket
  min: 2
  max: null
  unit: count
  note: source builds two and says the number can be raised
- name: pocket arc length
  min: 61
  max: 61
  unit: mm
  note: reported as 6.1 cm
- name: pocket curvature
  min: 35
  max: 35
  unit: degrees
  note: given as the design curvature that widens contact area and evens the pressure
- name: pocket wall thickness
  min: 0.4
  max: 0.4
  unit: mm
  note: gives the 3.94 g pocket mass
- name: perforated fraction of the binding web
  min: 0
  max: 100
  unit: '%'
  note: 'source shows three variants: solid fill between tubes for contact area, partial
    perforation, perforation over the whole contact area for flexure'
- name: pocket material hardness
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A chosen for flexibility
- name: servo grip set-point current
  min: 100
  max: 100
  unit: mA
  note: not geometric; above it the source risked fruit damage, below it grasps were
    slower
references:
- doi: null
  arxiv: '2510.18127'
  title: 'ANGEL: A Novel Gripper for Versatile and Light-touch Fruit Harvesting'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: same purse-string constriction principle as blk_anemone_sphincter_volume_trap_lock,
  and the self-tightening-against-pull-out behaviour already covered by blk_constrictor_loop_against_high_friction
  and blk_snake_constriction_coil_loops; it is also an envelope rather than bending
  variant of blk_cable_underactuated_soft_bending_finger. What it adds is a printed
  TPU reference with a complete dimension set (tube OD, arc, wall, curvature, perforation
  variants). SCALE CAVEAT: bio_scale_mm is not an organism size - the source reports
  no organism, so I give its own functional unit (cushion-tube OD 6.5 mm to pocket
  arc 61 mm); print_scale_mm keeps the 6.5 mm tube and proposes band arcs up to 120
  mm for a cobot-sized envelope, since the source''s 61 mm band is already brick-sized.
  PROCESS: fdm_evidence is deliberately empty - the paper says ''3D-printed TPU 95A''
  and ''PLA'' but never names fused filament, so by the no-inference rule the prints
  sit in other_print_evidence. DOUBT: the perforation fraction range is my reading
  of three illustrated variants, and the pocket''s open/closed envelope diameters
  are only shown in a figure (Fig. 6) whose values are not in the text.'
provenance:
  query: printed gripper servo
  seed: v009
  source: arxiv
  worker: v009
  batch: 2
---

# Drawstring cinch envelope pocket

Organism: None reported (drawstring-bag cinch; the source gives a robot, not an organism).

Structure. A pair of facing TPU pockets, each a curved band about 61 mm of arc carrying two hollow cushion tubes of 6.5 mm outer diameter with a steel wire threaded through them and the far ends crimped together. Wall thickness is 0.4 mm, part of the webbing between the tubes is perforated to soften the band, and the pockets sit on a rigid mount that routes the wires.

Function. It envelops soft fruit of varying size and holds it with pressure spread over the whole band instead of concentrated contact points, so tomato harvesting ran with 0% immediate damage and under 9% bruising after five days. The tubes at the top and bottom of the band also stop the fruit sliding out during the lift.

Mechanism. Pulling the wire shortens the band's effective length, so the fixed-length tube gathers the pocket edges inward and the ring cinches on the object as a drawstring closes a bag. The compliant TPU conforms to the surface, and any attempt to pull the object out tensions the upper cable run, increasing its inward force component so the grasp tightens against escape. A separate wire pair pulls the pockets apart to open, and a servo current set-point (100 mA in the source) fixes how tight the cinch becomes, the motor's rotational velocity decaying to zero when the grip is complete.

Scale: organism 6.5 to 61 mm; proposed brick 6.5 to 120 mm.

Other print evidence (not FDM):
- Cinching pockets in TPU 95A, 0.4 mm wall, 3.94 g total (print process unstated by the paper), Patel et al. 2025
- Upper pocket mount, motor base and electronics mount in PLA (print process unstated), Patel et al. 2025

References:
- ANGEL: A Novel Gripper for Versatile and Light-touch Fruit Harvesting (2025), arXiv:2510.18127

Notes. OVERLAP: same purse-string constriction principle as blk_anemone_sphincter_volume_trap_lock, and the self-tightening-against-pull-out behaviour already covered by blk_constrictor_loop_against_high_friction and blk_snake_constriction_coil_loops; it is also an envelope rather than bending variant of blk_cable_underactuated_soft_bending_finger. What it adds is a printed TPU reference with a complete dimension set (tube OD, arc, wall, curvature, perforation variants). SCALE CAVEAT: bio_scale_mm is not an organism size - the source reports no organism, so I give its own functional unit (cushion-tube OD 6.5 mm to pocket arc 61 mm); print_scale_mm keeps the 6.5 mm tube and proposes band arcs up to 120 mm for a cobot-sized envelope, since the source's 61 mm band is already brick-sized. PROCESS: fdm_evidence is deliberately empty - the paper says '3D-printed TPU 95A' and 'PLA' but never names fused filament, so by the no-inference rule the prints sit in other_print_evidence. DOUBT: the perforation fraction range is my reading of three illustrated variants, and the pocket's open/closed envelope diameters are only shown in a figure (Fig. 6) whose values are not in the text.
