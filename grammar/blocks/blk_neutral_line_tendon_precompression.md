---
id: blk_neutral_line_tendon_precompression
name: Neutral-line tendon precompression stiffening
organism: None reported (Kim 2013 and Walker 2024 describe robot spines; the neutral
  line is a beam property, not an anatomy)
structure: The stiffening cables are taken down the axis of a segmented backbone instead
  of around its outside, and only break out of that axis into the outer ducts at the
  segment they are meant to bend. In Kim's version the tendons sit asymmetrically
  beside the links, so the same set of cables both articulates and precompresses the
  tube, with a separate actuation stage cancelling the resulting asymmetry.
function: Pulling the through-going cable stiffens the whole proximal structure without
  bending it, so the arm holds its posture and carries load while only the intended
  free segment moves. It exists to kill the cross-talk where tensioning a distal tendon
  drags the proximal segments out of position.
mechanism: 'A cable whose line of action passes through the neutral axis produces
  axial force and essentially no bending moment; that axial force closes the joints
  and raises the inter-segment normal load, so friction stiffens the chain. Walker
  2024 measured the payoff directly: with external routing the proximal tip drifted
  by 6.55, 10.34 and 15.86 mm mean as the distal curvature increased, with internal
  routing 0.53, 1.39 and 5.52 mm (a 70.11 to 93.74% cut), and with internal routing
  plus the jammed state 0.09 to 0.23 mm, near zero and far more repeatable. Kim 2013
  uses the same offset-to-axis lever for continuous, not binary, stiffness modulation,
  trading articulation for precompression by moving where the tendons act.'
bio_scale_mm:
- 26.0
- 38.0
print_scale_mm:
- 25.0
- 120.0
fdm_evidence:
- Whole 20-bead PLA and TPU 95A backbone with tendons routed through the beads and
  break-out ducts at each segment transition, printed by FDM, Walker 2024
other_print_evidence:
- Kim 2013 experimental tubular hyperredundant manipulator, process not stated in
  the abstract I read
actuation:
- tendon
- servo
- passive
parameters:
- name: cable_offset_from_outer_surface
  min: null
  max: null
  unit: mm
  note: 'the design variable: on-axis (neutral line) for precompression only, off-axis
    for bending; Walker routes centrally, Kim offsets asymmetrically - neither publishes
    a value in what I read'
- name: breakout_location
  min: 1
  max: 3
  unit: segment
  note: each tendon leaves the axis only at the segment it drives, cut away into the
    arching bead walls at a gentle angle to keep stress and friction low
- name: duct_min_feature
  min: null
  max: null
  unit: mm
  note: bore diameter bounded by print/process minimum feature size, w_min > w_process
    (Weng 2026 states the constraint form)
- name: tendon_tension
  min: 10
  max: 30
  unit: N
  note: 30 N per tendon in Walker's stiffening and routing tests
- name: proximal_drift_with_internal_routing
  min: 0.09
  max: 5.52
  unit: mm
  note: flexible state 0.53 to 5.52 mm, stiffened 0.09 to 0.23 mm, against 6.55 to
    15.86 mm external
- name: independent_segments
  min: 2
  max: 3
  unit: count
  note: two driven segments in Walker, three in Weng; each independently stiffness-switchable
- name: backbone_length_to_diameter
  min: null
  max: null
  unit: ratio
  note: Walker builds 400 mm from 20 beads about 38 mm wide (roughly 10:1); longer
    stacks need the internal route to stay stable
references:
- doi: 10.1109/tro.2013.2287975
  arxiv: null
  title: A Stiffness-Adjustable Hyperredundant Manipulator Using a Variable Neutral-Line
    Mechanism for Minimally Invasive Surgery
  year: 2013
  resolved: true
- doi: 10.1109/icra57147.2024.10611527
  arxiv: '2405.01925'
  title: A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing
    for Improved Stability and Increased Payload Capacity
  year: 2024
  resolved: true
- doi: 10.1109/tmech.2015.2501019
  arxiv: null
  title: 'Variable Stiffness Actuators: Review on Design and Components'
  year: 2016
  resolved: true
tags:
- stiffen
- lock
- reach
confidence: 0.72
status: merged
restricted: false
notes: 'Overlap: sits next to ''Center-of-rotation tendon routing guide'', blk_route
  members ''Tendon passing hollow axis servo wrist'', ''Split-tendon chiasma with
  shared sheath'', ''Cable duct inside printed finger link'' and ''Spiral variable
  moment arm tendon pulley''. The new content is a measured cost: millimetres of unwanted
  proximal drift per routing scheme, so a template can trade duct layout against stability,
  and the pairing of routing with a stiffness switch (internal routing plus jamming
  is what reaches 0.09 mm). Kim 2013 is cited for the lever-arm principle and for
  the fact that stiffness modulation and articulation can share one tendon set if
  the asymmetry is compensated; I read only its abstract, so no Kim geometry is claimed.
  Wolf 2016 is cited only for the framing that stiffness range competes with output
  power, energy capacity and accuracy (from its abstract) - no geometry comes from
  it. Deliberately no organism: this is an abstraction, kept the way jamming_string
  is. bio_scale_mm repeats Walker''s bead envelope because the sources report no organism;
  print_scale_mm spans a printed finger link up to a short wrist stack.'
provenance:
  query: variable stiffness layer friction sliding tendon
  seed: j027
  source: openalex
  worker: j027
  batch: 3
---

# Neutral-line tendon precompression stiffening

Organism: None reported (Kim 2013 and Walker 2024 describe robot spines; the neutral line is a beam property, not an anatomy).

Structure. The stiffening cables are taken down the axis of a segmented backbone instead of around its outside, and only break out of that axis into the outer ducts at the segment they are meant to bend. In Kim's version the tendons sit asymmetrically beside the links, so the same set of cables both articulates and precompresses the tube, with a separate actuation stage cancelling the resulting asymmetry.

Function. Pulling the through-going cable stiffens the whole proximal structure without bending it, so the arm holds its posture and carries load while only the intended free segment moves. It exists to kill the cross-talk where tensioning a distal tendon drags the proximal segments out of position.

Mechanism. A cable whose line of action passes through the neutral axis produces axial force and essentially no bending moment; that axial force closes the joints and raises the inter-segment normal load, so friction stiffens the chain. Walker 2024 measured the payoff directly: with external routing the proximal tip drifted by 6.55, 10.34 and 15.86 mm mean as the distal curvature increased, with internal routing 0.53, 1.39 and 5.52 mm (a 70.11 to 93.74% cut), and with internal routing plus the jammed state 0.09 to 0.23 mm, near zero and far more repeatable. Kim 2013 uses the same offset-to-axis lever for continuous, not binary, stiffness modulation, trading articulation for precompression by moving where the tendons act.

Scale: organism 26 to 38 mm; proposed brick 25 to 120 mm.

FDM evidence:
- Whole 20-bead PLA and TPU 95A backbone with tendons routed through the beads and break-out ducts at each segment transition, printed by FDM, Walker 2024

Other print evidence (not FDM):
- Kim 2013 experimental tubular hyperredundant manipulator, process not stated in the abstract I read

References:
- A Stiffness-Adjustable Hyperredundant Manipulator Using a Variable Neutral-Line Mechanism for Minimally Invasive Surgery (2013), doi:10.1109/tro.2013.2287975
- A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing for Improved Stability and Increased Payload Capacity (2024), doi:10.1109/icra57147.2024.10611527
- Variable Stiffness Actuators: Review on Design and Components (2016), doi:10.1109/tmech.2015.2501019

Notes. Overlap: sits next to 'Center-of-rotation tendon routing guide', blk_route members 'Tendon passing hollow axis servo wrist', 'Split-tendon chiasma with shared sheath', 'Cable duct inside printed finger link' and 'Spiral variable moment arm tendon pulley'. The new content is a measured cost: millimetres of unwanted proximal drift per routing scheme, so a template can trade duct layout against stability, and the pairing of routing with a stiffness switch (internal routing plus jamming is what reaches 0.09 mm). Kim 2013 is cited for the lever-arm principle and for the fact that stiffness modulation and articulation can share one tendon set if the asymmetry is compensated; I read only its abstract, so no Kim geometry is claimed. Wolf 2016 is cited only for the framing that stiffness range competes with output power, energy capacity and accuracy (from its abstract) - no geometry comes from it. Deliberately no organism: this is an abstraction, kept the way jamming_string is. bio_scale_mm repeats Walker's bead envelope because the sources report no organism; print_scale_mm spans a printed finger link up to a short wrist stack.
