---
id: blk_thumb_abduction_pays_out_two_cables
name: Thumb abduction pays out two cables
organism: Homo sapiens / Primates (thumb carpometacarpal saddle ray and its shared
  extrinsic flexor excursion)
structure: A four-joint thumb ray - CMC abduction, CMC flexion, MCP, IP - driven by
  two cables plus a short local linkage at the abduction axis instead of a long cable.
  Both flexion cables cross the abduction axis over a cluster of wrapping pulleys
  on the carpometacarpal base link, so their effective lengths depend on how far the
  thumb is swung out.
function: Abduction sets the working plane by swinging the thumb across the palm;
  the two flexion cables then close the ray against the fingers to produce opposition
  and the thumb-against-fingers torque balance that most human tools assume. It buys
  three mobile joints out of the thumb's share of a fixed motor count.
mechanism: 'The three channels share routing, so they are mutually coupled: swinging
  the thumb out pays cable out on both flexion channels, and CMC flexion feeds the
  two channels with opposite signs. The coupling is a fixed geometric sign pattern,
  which is why it can be identified as a chain of linear maps channel by channel and
  reproduced in simulation from the CAD wrapping bodies. Because the coupling is not
  commanded, the thumb''s posture is solved by the transmission from two inputs.'
bio_scale_mm:
- 50.0
- 80.0
print_scale_mm:
- 60.0
- 95.0
fdm_evidence:
- 'Aero Hand Open thumb ray: CMC base link with the pulley cluster, MCP and IP links,
  plus the abduction linkage, printed in PLA on a Bambu Lab X1C, Wang 2026'
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: Thumb joints
  min: 4
  max: 4
  unit: count
  note: CMC abduction, CMC flexion, MCP, IP (paper).
- name: Thumb cables
  min: 2
  max: 2
  unit: count
  note: CMC flexion cable and a flexor cable spanning MCP and IP; abduction is linkage-driven
    (paper).
- name: CMC abduction range
  min: null
  max: null
  unit: rad
  note: Paper gives a signed radian range for the swing across the palm; the value
    is blanked in our extraction.
- name: Coupling sign pattern
  min: null
  max: null
  unit: sign matrix
  note: Abduction pays out on both flexion channels; CMC flexion enters them with
    opposite signs (paper). This is the parameter a template must preserve, not a
    length.
- name: Pulleys crossed by the two cables
  min: null
  max: null
  unit: count
  note: A 'cluster' on the CMC base link in the model figure; the paper gives no count
    or diameter.
- name: Hand-level motor budget
  min: 7
  max: 7
  unit: count
  note: 'Six cables plus the abduction linkage from seven servos for sixteen revolute
    joints (paper, Table 1: 7 actuated DoFs, 374 g, USD 314).'
- name: Abduction linkage length
  min: 8
  max: 25
  unit: mm
  note: 'Proposed: the point is a short local linkage rather than a long cable, so
    the brick keeps this joint directly commandable; no figure in the source.'
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.55
status: parked
restricted: false
notes: 'Overlap: directly on blk_saddle_thumb_with_cable_crossed (parked), which is
  the same mechanism; also blk_thumb_saddle_cmc_opposition_joint (merged), blk_coaxial_direct_driven_thumb_cmc
  (a source of the dxl_wrist brick), blk_thumb_abduction_palm_plane_scoop and finger_root.
  The increment is the identified sign structure of the three-way coupling plus a
  printed, working thumb that reproduces it - the parked card should be revisited
  with this reference. bio_scale_mm is the adult thumb ray from CMC to IP, print_scale_mm
  a printed thumb module; neither is given by the source (hand dimensions blanked
  in the extraction). Confidence 0.55: the printed geometry is easy, but getting the
  coupling signs and travels right needs the released CAD routing, and the paper supplies
  no numeric ranges to span a template with.'
provenance:
  query: Aero Hand Open
  seed: f04
  source: arxiv
  worker: f04
  batch: 2
---

# Thumb abduction pays out two cables

Organism: Homo sapiens / Primates (thumb carpometacarpal saddle ray and its shared extrinsic flexor excursion).

Structure. A four-joint thumb ray - CMC abduction, CMC flexion, MCP, IP - driven by two cables plus a short local linkage at the abduction axis instead of a long cable. Both flexion cables cross the abduction axis over a cluster of wrapping pulleys on the carpometacarpal base link, so their effective lengths depend on how far the thumb is swung out.

Function. Abduction sets the working plane by swinging the thumb across the palm; the two flexion cables then close the ray against the fingers to produce opposition and the thumb-against-fingers torque balance that most human tools assume. It buys three mobile joints out of the thumb's share of a fixed motor count.

Mechanism. The three channels share routing, so they are mutually coupled: swinging the thumb out pays cable out on both flexion channels, and CMC flexion feeds the two channels with opposite signs. The coupling is a fixed geometric sign pattern, which is why it can be identified as a chain of linear maps channel by channel and reproduced in simulation from the CAD wrapping bodies. Because the coupling is not commanded, the thumb's posture is solved by the transmission from two inputs.

Scale: organism 50 to 80 mm; proposed brick 60 to 95 mm.

FDM evidence:
- Aero Hand Open thumb ray: CMC base link with the pulley cluster, MCP and IP links, plus the abduction linkage, printed in PLA on a Bambu Lab X1C, Wang 2026

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578

Notes. Overlap: directly on blk_saddle_thumb_with_cable_crossed (parked), which is the same mechanism; also blk_thumb_saddle_cmc_opposition_joint (merged), blk_coaxial_direct_driven_thumb_cmc (a source of the dxl_wrist brick), blk_thumb_abduction_palm_plane_scoop and finger_root. The increment is the identified sign structure of the three-way coupling plus a printed, working thumb that reproduces it - the parked card should be revisited with this reference. bio_scale_mm is the adult thumb ray from CMC to IP, print_scale_mm a printed thumb module; neither is given by the source (hand dimensions blanked in the extraction). Confidence 0.55: the printed geometry is easy, but getting the coupling signs and travels right needs the released CAD routing, and the paper supplies no numeric ranges to span a template with.
