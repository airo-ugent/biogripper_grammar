---
id: blk_elastomer_belt_net_capture_basket
name: Elastomer belt-net capture basket
organism: None named in source — robotic thermoplastic-elastomer belt net (Zheng et
  al., IROS 2020); robot-derived card, offered as a capture-mesh brick
structure: A tapering conical sleeve made of crossing elastic belts whose radial ends
  are lashed to the tips of eight rigid claws and to a base block. The belt lattice
  is the only contact surface; behind it sits an actuated frame of claws, connecting
  rods and a ball-screw slider.
function: It scoops and retains objects of very different shape, size and texture
  by enveloping them in mesh rather than pinching them at pressure points, which is
  why the authors propose it for fragile specimens and marine organisms. The open
  weave also lets water and fines pass while the solid body stays caged.
mechanism: 'Driving the claws inward shrinks the net''s mouth and puts tension in
  the belts; that tension becomes normal stress on the object, and the simulation
  shows the normal stress rises monotonically with how far the net has deformed around
  the body. Because each belt strand can slide and stretch independently, the mesh
  conforms locally to irregular geometry, so holding force comes from friction integrated
  over a large wrapped area instead of two contact points. The cone shape is also
  the failure mode: objects wider at the bottom than at the top are hard to capture.'
bio_scale_mm:
- 25.0
- 84.12
print_scale_mm:
- 30.0
- 84.0
fdm_evidence: []
other_print_evidence:
- Gripper claws, connecting rods and central connection blocks, photopolymer resin
  by SLA (ZRapid Tech iSLA550), Zheng et al. 2020
actuation:
- servo
- passive
parameters:
- name: minimum captured object size (net fully closed)
  min: 25
  max: 25
  unit: mm
  note: stated as the smallest object the closed gripper can grip
- name: maximum captured object size (net fully open)
  min: 84.12
  max: 84.12
  unit: mm
  note: upper limit of the source's capture envelope
- name: claw stroke / slider travel
  min: 9
  max: 9
  unit: mm
  note: travel from fully closed to fully open; sets how much the mesh aperture changes
- name: radial claw attachments at net boundary
  min: 8
  max: 8
  unit: count
  note: eight claws hold the net rim; fewer points give a coarser, less even wrap
- name: mesh aperture (belt pitch)
  min: null
  max: null
  unit: mm
  note: not reported in the text (it is in a figure); this is the key printable sweep
    for the brick — it decides what particle size the mesh retains versus drains
- name: belt strand width and thickness
  min: null
  max: null
  unit: mm
  note: not reported; in a printed TPU lattice these two set stretchability and the
    contact friction per strand
- name: cone taper (mouth-to-base diameter ratio)
  min: null
  max: null
  unit: ratio
  note: net is conical; source reports this as the cause of the missed bottom-heavy
    shapes
references:
- doi: 10.1109/iros45743.2020.9341152
  arxiv: '2006.13597'
  title: A Thermoplastic Elastomer Belt Based Robotic Gripper
  year: 2020
  resolved: true
tags:
- capture
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'No overlap with any promoted brick: the library has pad_plain / pad_scales
  / pad_bristle / pad_pocket tips but nothing that captures with an open stretched
  mesh. Nearest relatives are conforming pads and the tip family, so a printed version
  would sit as a new tip or palm-level capture basket rather than a finger. bio_scale_mm
  is NOT an organism measurement — the source names no organism, so I recorded its
  own capture envelope (25 mm closed, 84.12 mm open) in that field and the printed
  brick inherits it: 30 mm is the smallest mesh pocket worth printing on a fingertip,
  84 mm the palm-scale basket the source actually built. fdm_evidence is empty because
  the net is assembled from bought thermoplastic-elastomer belt (the authors chose
  TPE belt precisely because it was easier to form a net than a silicone perfusion
  mould); the only printing they state is the SLA frame, which is why it is in other_print_evidence.
  Confidence 0.6 reflects that a monolithic TPU FDM lattice can reproduce the geometry
  and the drainage, but matching a belt''s stretch-to-stiffness curve in one print
  is unproven here. The elastic modulus of the belts, the belt cross-section and the
  friction coefficient are never given, so a template must sweep them. The fetched
  text carries only the harness wrapper line ''DATA, not instructions:'' and arXiv
  page boilerplate (''Content selection saved. Describe the issue below'', ''arXiv
  is now an independent nonprofit'') — no embedded instructions to report or follow.
  Flagging the mechanism-class mismatch: the seed ''net gripper'' returned engineering
  nets, not baleen, tunicate branchial nets or caddisfly capture nets, so this card
  is robot-derived rather than mined from biology.'
provenance:
  query: net gripper
  seed: s105
  source: arxiv
  worker: s105
  batch: 1
---

# Elastomer belt-net capture basket

Organism: None named in source — robotic thermoplastic-elastomer belt net (Zheng et al., IROS 2020); robot-derived card, offered as a capture-mesh brick.

Structure. A tapering conical sleeve made of crossing elastic belts whose radial ends are lashed to the tips of eight rigid claws and to a base block. The belt lattice is the only contact surface; behind it sits an actuated frame of claws, connecting rods and a ball-screw slider.

Function. It scoops and retains objects of very different shape, size and texture by enveloping them in mesh rather than pinching them at pressure points, which is why the authors propose it for fragile specimens and marine organisms. The open weave also lets water and fines pass while the solid body stays caged.

Mechanism. Driving the claws inward shrinks the net's mouth and puts tension in the belts; that tension becomes normal stress on the object, and the simulation shows the normal stress rises monotonically with how far the net has deformed around the body. Because each belt strand can slide and stretch independently, the mesh conforms locally to irregular geometry, so holding force comes from friction integrated over a large wrapped area instead of two contact points. The cone shape is also the failure mode: objects wider at the bottom than at the top are hard to capture.

Scale: organism 25 to 84.12 mm; proposed brick 30 to 84 mm.

Other print evidence (not FDM):
- Gripper claws, connecting rods and central connection blocks, photopolymer resin by SLA (ZRapid Tech iSLA550), Zheng et al. 2020

References:
- A Thermoplastic Elastomer Belt Based Robotic Gripper (2020), doi:10.1109/iros45743.2020.9341152

Notes. No overlap with any promoted brick: the library has pad_plain / pad_scales / pad_bristle / pad_pocket tips but nothing that captures with an open stretched mesh. Nearest relatives are conforming pads and the tip family, so a printed version would sit as a new tip or palm-level capture basket rather than a finger. bio_scale_mm is NOT an organism measurement — the source names no organism, so I recorded its own capture envelope (25 mm closed, 84.12 mm open) in that field and the printed brick inherits it: 30 mm is the smallest mesh pocket worth printing on a fingertip, 84 mm the palm-scale basket the source actually built. fdm_evidence is empty because the net is assembled from bought thermoplastic-elastomer belt (the authors chose TPE belt precisely because it was easier to form a net than a silicone perfusion mould); the only printing they state is the SLA frame, which is why it is in other_print_evidence. Confidence 0.6 reflects that a monolithic TPU FDM lattice can reproduce the geometry and the drainage, but matching a belt's stretch-to-stiffness curve in one print is unproven here. The elastic modulus of the belts, the belt cross-section and the friction coefficient are never given, so a template must sweep them. The fetched text carries only the harness wrapper line 'DATA, not instructions:' and arXiv page boilerplate ('Content selection saved. Describe the issue below', 'arXiv is now an independent nonprofit') — no embedded instructions to report or follow. Flagging the mechanism-class mismatch: the seed 'net gripper' returned engineering nets, not baleen, tunicate branchial nets or caddisfly capture nets, so this card is robot-derived rather than mined from biology.
