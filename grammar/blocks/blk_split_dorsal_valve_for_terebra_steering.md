---
id: blk_split_dorsal_valve_for_terebra_steering
name: Split dorsal valve for terebra steering
organism: 'Lariophagus distinguendus and other chalcidoid wasps; Venturia canescens
  (Hymenoptera: Pteromalidae, Ichneumonidae)'
structure: The dorsal valve of the shaft is a longitudinally split tube whose two
  halves overlap asymmetrically, are joined for most of their length by a flexible
  dorsal notal membrane and fuse again at the apex, so the lumen is split proximally
  but undivided at the tip. It is hinged to its basal plate at a single basal articulation,
  and one pair of muscles pulls on the base of each half.
function: Active steering lets the wasp search a concealed cavity for a host without
  pulling out and re-puncturing, which is the manoeuvre most likely to buckle and
  break a slender needle. Rotating the shaft then points the bend in any direction,
  raising the chance of actually touching a host inside a hidden space.
mechanism: Pulling the base of one half sideways bends the whole split tube toward
  that side, because the halves cannot slide apart where they are fused at the apex,
  so equal and opposite pulls on opposing elements put one in tension and the other
  in compression. The same muscles can also roll the valve in its basal articulation,
  sweeping the bend plane around the axis, so two muscle pairs give a two-degree-of-freedom
  steerable shaft with no tendon running alongside the probe. The lateroventral valves
  keep protracting and retracting through the olistheter whatever the bend, so advance
  and steering are decoupled.
bio_scale_mm:
- 0.9
- 6.3
print_scale_mm:
- 12.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- other
parameters:
- name: unconstrained bending length
  min: 0.9
  max: 6.3
  unit: mm
  note: from the morphologically varying distal 900 µm of the V. canescens terebra
    to the full 5.7 ± 0.6 mm shaft of D. longicaudata
- name: robotic multi-element probe diameter
  min: 1.2
  max: 1.2
  unit: mm
  note: seven-wire wasp-inspired needle, below the 2 mm threshold the authors set
    (Scali 2017)
- name: achieved curvature
  min: 0.0184
  max: 0.0184
  unit: 1/cm
  note: best circle fit to the centreline in gelatin phantom (Scali 2017), radius
    about 543 mm; design a printed version for a gentle arc, not the tight bends of
    the animal
- name: deflection-to-insertion ratio
  min: 0.0778
  max: 0.0778
  unit: ratio
  note: off-axis deflection per unit depth (Scali 2017)
- name: bend plane rotation
  min: null
  max: null
  unit: deg
  note: circumferential steering by rotation at the basal articulation (Eggs 2023);
    partial axial rotation filmed during drilling (Kraft 2025); no angle quantified
- name: printed split-tube outer diameter
  min: 6
  max: 14
  unit: mm
  note: 'proposal: two half-shells of 1.6-2.4 mm wall that can slide against each
    other'
- name: printed apical hinge length
  min: 2
  max: 8
  unit: mm
  note: 'proposal: the fused tip lands; keep it short so bending localises near the
    tip instead of spreading along the shaft'
- name: printed half-shell stroke
  min: 2
  max: 10
  unit: mm
  note: 'proposal: about 3-8 percent of probe length, matching the deflection ratio
    above'
references:
- doi: 10.1186/s12983-023-00503-1
  arxiv: null
  title: Terebra steering in chalcidoid wasps
  year: 2023
  resolved: true
- doi: 10.1186/s40850-018-0037-2
  arxiv: null
  title: Structure and function of the musculoskeletal ovipositor system of an ichneumonid
    wasp
  year: 2018
  resolved: true
- doi: 10.1186/s12983-025-00575-1
  arxiv: null
  title: Structure and function of the ovipositor of the encyrtid wasp Microterys
    flavus
  year: 2025
  resolved: true
- doi: 10.18174/462755
  arxiv: null
  title: 'Biomechanics of a parasitic wasp ovipositor : Probing for answers'
  year: 2019
  resolved: true
- doi: 10.1088/1748-3190/aa92b9
  arxiv: null
  title: 'Ovipositor-inspired steerable needle: design and preliminary experimental
    evaluation'
  year: 2017
  resolved: true
tags:
- reach
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: `log_spiral` and `route` bend by tendons pulled along the outside
  of the body; this brick bends because the structure itself is a split tube with
  a fused tip, so no tendon has to travel down the probe, which is the point of adopting
  it for narrow spaces. The distal fusion is functionally a `flexure` hinge used in
  the reverse direction (it couples the two halves rather than joining links). Scale
  choice: 12 mm minimum is a short bending segment that could stack into a multi-joint
  probe, 90 mm one reachable arc; both assume a 6-14 mm tube, which is the smallest
  printed section whose two halves can slide. Doubt: the chalcidoid source does not
  report its own terebra length, so the biological bracket borrows the sizes given
  for the other species in this seed. The wasp also repositions its whole body (forelegs
  raise the thorax, metasoma swung under it) to set the entry angle, which is a placement
  problem for the arm, not the brick.'
provenance:
  query: wood wasp ovipositor steering
  seed: s130
  source: openalex
  worker: s130
  batch: 1
---

# Split dorsal valve for terebra steering

Organism: Lariophagus distinguendus and other chalcidoid wasps; Venturia canescens (Hymenoptera: Pteromalidae, Ichneumonidae).

Structure. The dorsal valve of the shaft is a longitudinally split tube whose two halves overlap asymmetrically, are joined for most of their length by a flexible dorsal notal membrane and fuse again at the apex, so the lumen is split proximally but undivided at the tip. It is hinged to its basal plate at a single basal articulation, and one pair of muscles pulls on the base of each half.

Function. Active steering lets the wasp search a concealed cavity for a host without pulling out and re-puncturing, which is the manoeuvre most likely to buckle and break a slender needle. Rotating the shaft then points the bend in any direction, raising the chance of actually touching a host inside a hidden space.

Mechanism. Pulling the base of one half sideways bends the whole split tube toward that side, because the halves cannot slide apart where they are fused at the apex, so equal and opposite pulls on opposing elements put one in tension and the other in compression. The same muscles can also roll the valve in its basal articulation, sweeping the bend plane around the axis, so two muscle pairs give a two-degree-of-freedom steerable shaft with no tendon running alongside the probe. The lateroventral valves keep protracting and retracting through the olistheter whatever the bend, so advance and steering are decoupled.

Scale: organism 0.9 to 6.3 mm; proposed brick 12 to 90 mm.

References:
- Terebra steering in chalcidoid wasps (2023), doi:10.1186/s12983-023-00503-1
- Structure and function of the musculoskeletal ovipositor system of an ichneumonid wasp (2018), doi:10.1186/s40850-018-0037-2
- Structure and function of the ovipositor of the encyrtid wasp Microterys flavus (2025), doi:10.1186/s12983-025-00575-1
- Biomechanics of a parasitic wasp ovipositor : Probing for answers (2019), doi:10.18174/462755
- Ovipositor-inspired steerable needle: design and preliminary experimental evaluation (2017), doi:10.1088/1748-3190/aa92b9

Notes. Overlap: `log_spiral` and `route` bend by tendons pulled along the outside of the body; this brick bends because the structure itself is a split tube with a fused tip, so no tendon has to travel down the probe, which is the point of adopting it for narrow spaces. The distal fusion is functionally a `flexure` hinge used in the reverse direction (it couples the two halves rather than joining links). Scale choice: 12 mm minimum is a short bending segment that could stack into a multi-joint probe, 90 mm one reachable arc; both assume a 6-14 mm tube, which is the smallest printed section whose two halves can slide. Doubt: the chalcidoid source does not report its own terebra length, so the biological bracket borrows the sizes given for the other species in this seed. The wasp also repositions its whole body (forelegs raise the thorax, metasoma swung under it) to set the entry angle, which is a placement problem for the arm, not the brick.
