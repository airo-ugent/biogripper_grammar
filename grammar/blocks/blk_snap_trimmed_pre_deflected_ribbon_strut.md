---
id: blk_snap_trimmed_pre_deflected_ribbon_strut
name: Snap-trimmed pre-deflected ribbon strut
organism: None in source (elastically buckled ribbon-wire interconnect between printed
  circuit boards); no biological model claimed
structure: A short compliant ribbon held between two fixed anchor pads and deliberately
  deflected out of its straight line, so it rests in one of two buckled shapes chosen
  at assembly while the anchors stay put.
function: Not applicable to an organism; it sets and then holds an assembled stand-off
  geometry that can still be changed after the ends are fixed, in the source trading
  one stable shape for the other to retune a link's electrical behaviour.
mechanism: 'The deflected ribbon is a bistable buckled elastica: a snap-through between
  two buckled states changes its out-of-plane shape without disturbing the end anchors,
  so geometry is trimmed post-assembly and then held at zero power. The authors back
  the shape claim with analytical partial and mutual inductance of buckled wires validated
  against magneto-quasistatic field simulation and test structures, and demonstrate
  a two-to-one tunable range (25 nH to 50 nH at 10 MHz) from the two snap states,
  measured over 100 kHz to 100 MHz. For a brick the transferable content is only the
  mechanism: a compliant link whose rest geometry is set by which snap state it is
  pushed into, not the inductance.'
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: anchor-to-anchor span
  min: 25
  max: 70
  unit: mm
  note: proposed for a finger-to-palm or palm-to-instrument strut; the source gives
    no linear dimensions in the abstract
- name: out-of-plane deflection (buckle height)
  min: null
  max: null
  unit: mm
  note: the quantity that snaps between two states; no value published in the abstract
- name: stable states per strut
  min: 2
  max: 2
  unit: count
  note: bistable snapping mechanism between two deflected geometries
- name: post-assembly tuning ratio
  min: 1
  max: 2
  unit: x
  note: 'the only legible measure of how far the geometry moves: 2x inductance (25
    to 50 nH at 10 MHz) between the two snap states'
- name: ribbon width
  min: 4
  max: 15
  unit: mm
  note: proposed; width sets the second moment and therefore which snap state is reachable
    by hand or by jaw closure
- name: ribbon wall thickness
  min: 1
  max: 3
  unit: mm
  note: proposed for PETG at a 0.4 mm nozzle so the snap force stays thumb-pressable;
    no thickness in the source
references:
- doi: 10.1109/emccompo61192.2024.10742066
  arxiv: null
  title: Reconfigurable Board-to-Board Interconnect Utilizing Bistable Compliant Ribbon
    Wires
  year: 2024
  resolved: true
tags:
- lock
- conform
- stiffen
confidence: 0.3
status: verified
restricted: false
notes: 'WEAKEST CARD OF THE SEED, kept because it is the only hit that treats a snap
  ribbon as a post-assembly adjustment rather than an actuator. FALSE-POSITIVE GUARD:
  the word ''printed'' in this title means printed circuit board, and nothing in the
  source is additively manufactured - the mechanism is a deformed ribbon wire - so
  both evidence lists are deliberately empty and no material claim may be inherited
  from this brick by a template. OVERLAP: blk_bistable_snap_through_wrist_orientation
  (two-position snap latch at a wrist) and blk_preload_tuned_buckling_beam_constant
  (post-buckling beam as a constant-force mount) cover the latch and the compliance;
  blk_bug_druckknopf_snap_knob_fastener covers a press-fit snap. What is new here
  is only the claim that a compliant link''s rest geometry can be re-snapped AFTER
  its ends are fixed, with a stated 2x adjustment range, which is a real need if one
  printed finger is to be trimmed for a 63 mm pipe and then for a flat panel without
  reprinting. The gripper reading is entirely my extrapolation - the paper tunes inductance
  for impedance matching and says nothing about loads, contacts or force. SCALES:
  bio_scale_mm [5,30] is my estimate of a board-level ribbon pitch (nothing in mm
  is reported); print_scale_mm [25,70] is a strut between two brick interfaces. Confidence
  0.3: the physics is well supported and printable, but no load case, no stiffness
  and no material is transferable from this source.'
provenance:
  query: PETG bistable strip snap ribbon printed
  seed: j015
  source: s2
  worker: j015
  batch: 3
---

# Snap-trimmed pre-deflected ribbon strut

Organism: None in source (elastically buckled ribbon-wire interconnect between printed circuit boards); no biological model claimed.

Structure. A short compliant ribbon held between two fixed anchor pads and deliberately deflected out of its straight line, so it rests in one of two buckled shapes chosen at assembly while the anchors stay put.

Function. Not applicable to an organism; it sets and then holds an assembled stand-off geometry that can still be changed after the ends are fixed, in the source trading one stable shape for the other to retune a link's electrical behaviour.

Mechanism. The deflected ribbon is a bistable buckled elastica: a snap-through between two buckled states changes its out-of-plane shape without disturbing the end anchors, so geometry is trimmed post-assembly and then held at zero power. The authors back the shape claim with analytical partial and mutual inductance of buckled wires validated against magneto-quasistatic field simulation and test structures, and demonstrate a two-to-one tunable range (25 nH to 50 nH at 10 MHz) from the two snap states, measured over 100 kHz to 100 MHz. For a brick the transferable content is only the mechanism: a compliant link whose rest geometry is set by which snap state it is pushed into, not the inductance.

Scale: organism 5 to 30 mm; proposed brick 25 to 70 mm.

References:
- Reconfigurable Board-to-Board Interconnect Utilizing Bistable Compliant Ribbon Wires (2024), doi:10.1109/emccompo61192.2024.10742066

Notes. WEAKEST CARD OF THE SEED, kept because it is the only hit that treats a snap ribbon as a post-assembly adjustment rather than an actuator. FALSE-POSITIVE GUARD: the word 'printed' in this title means printed circuit board, and nothing in the source is additively manufactured - the mechanism is a deformed ribbon wire - so both evidence lists are deliberately empty and no material claim may be inherited from this brick by a template. OVERLAP: blk_bistable_snap_through_wrist_orientation (two-position snap latch at a wrist) and blk_preload_tuned_buckling_beam_constant (post-buckling beam as a constant-force mount) cover the latch and the compliance; blk_bug_druckknopf_snap_knob_fastener covers a press-fit snap. What is new here is only the claim that a compliant link's rest geometry can be re-snapped AFTER its ends are fixed, with a stated 2x adjustment range, which is a real need if one printed finger is to be trimmed for a 63 mm pipe and then for a flat panel without reprinting. The gripper reading is entirely my extrapolation - the paper tunes inductance for impedance matching and says nothing about loads, contacts or force. SCALES: bio_scale_mm [5,30] is my estimate of a board-level ribbon pitch (nothing in mm is reported); print_scale_mm [25,70] is a strut between two brick interfaces. Confidence 0.3: the physics is well supported and printable, but no load case, no stiffness and no material is transferable from this source.
