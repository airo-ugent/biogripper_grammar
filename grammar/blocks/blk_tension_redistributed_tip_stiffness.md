---
id: blk_tension_redistributed_tip_stiffness
name: Tension-redistributed tip stiffness modulation
organism: none (multi-tendon continuum manipulator under tension control; the source
  makes no biological claim)
structure: A soft continuum body with several independently tensioned tendons running
  along it from a base winch set; the mechanism is the distribution of pre-tension
  inside the body, not a new shape or a locking insert. Nothing in the abstract fixes
  its size, diameter or tendon count.
function: Keeps the tip on target while it presses an unknown load, so a wiping or
  scraping contact force does not push the arm off course. The same tendon set raises
  or lowers the arm's stiffness on command without any structural clutch or layer
  jamming.
mechanism: Tendon pre-tension stiffens the compliant body, so changing how tension
  is shared among the tendons changes the stiffness profile along it. The controller
  places a virtual spring between the deviated tip position and the desired one and
  solves the tendon tensions that minimise the error across that spring, which improves
  tension distribution and raises achieved stiffness. Task-space stiffness and condition
  number are both reported to improve under the scheme versus unmodulated tension.
bio_scale_mm:
- 60.0
- 200.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: tendon_count
  min: 3
  max: 6
  unit: count
  note: proposed; the abstract says tendons plural under tension control but gives
    no count
- name: tendon_preload_N
  min: null
  max: null
  unit: N
  note: no force values in the abstract; must be measured before a template range
    can be set
- name: segment_length_mm
  min: 30
  max: 75
  unit: mm
  note: proposed for one printed module of a two-module reach column
- name: body_diameter_mm
  min: 8
  max: 20
  unit: mm
  note: proposed; not reported
- name: web_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: proposed; sets how much of the stiffness range tension can actually cover
- name: tip_error_target_pct
  min: 0
  max: 5
  unit: '%'
  note: performance target only; the abstract reports improvement, not a number
references:
- doi: 10.2139/ssrn.4395385
  arxiv: null
  title: Controlling Tendons to Modulate Stiffness of a Planar-to-Spatial Tendon-Driven
    Continuum Manipulator Under External Uncertain Forces
  year: 2023
  resolved: true
- doi: 10.1017/s0263574725102191
  arxiv: null
  title: A comparison of monolithic 3D-printed tendon-driven continuum robot designs
  year: 2025
  resolved: true
tags:
- stiffen
- reach
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'The stiffness law, not a geometry: printed TPU tendon columns are the body
  it acts on. Kierbel 2025 is carried as the second reference solely because it supplies
  a printable multi-tendon body for this scheme; the tension-modulation source itself
  printed nothing, so both evidence lists are empty. Overlaps blk_antagonistic_tendon_co_contraction,
  blk_antagonistic_bowden_cable_stiffness_co and blk_elephant_trunk_active_envelope_stiffness
  (all: shared tension raises stiffness); what it adds is a quantitative selection
  rule for the tensions - aim a virtual spring at the tip error and pick the distribution
  that pulls hardest on it - which is directly useful for holding contact force while
  wiping a corner, and which the batch-01 cards do not state. Scale fields are scout
  proposals; the source reports no anatomy and no robot dimensions. Confidence is
  held down by the absence of any geometry or printed build in the primary source,
  and because a companion SSRRN paper of the same authors (Design and Modeling of
  a Planar-to-Spatial Tendon-Driven Continuum Manipulator Subjected to Uncertain Forces)
  came back with no abstract, so the underlying manipulator geometry could not be
  read.'
provenance:
  query: tapered tendon-driven continuum manipulator 3D printed
  seed: c022
  source: crossref
  worker: c022
  batch: 2
---

# Tension-redistributed tip stiffness modulation

Organism: none (multi-tendon continuum manipulator under tension control; the source makes no biological claim).

Structure. A soft continuum body with several independently tensioned tendons running along it from a base winch set; the mechanism is the distribution of pre-tension inside the body, not a new shape or a locking insert. Nothing in the abstract fixes its size, diameter or tendon count.

Function. Keeps the tip on target while it presses an unknown load, so a wiping or scraping contact force does not push the arm off course. The same tendon set raises or lowers the arm's stiffness on command without any structural clutch or layer jamming.

Mechanism. Tendon pre-tension stiffens the compliant body, so changing how tension is shared among the tendons changes the stiffness profile along it. The controller places a virtual spring between the deviated tip position and the desired one and solves the tendon tensions that minimise the error across that spring, which improves tension distribution and raises achieved stiffness. Task-space stiffness and condition number are both reported to improve under the scheme versus unmodulated tension.

Scale: organism 60 to 200 mm; proposed brick 60 to 150 mm.

References:
- Controlling Tendons to Modulate Stiffness of a Planar-to-Spatial Tendon-Driven Continuum Manipulator Under External Uncertain Forces (2023), doi:10.2139/ssrn.4395385
- A comparison of monolithic 3D-printed tendon-driven continuum robot designs (2025), doi:10.1017/s0263574725102191

Notes. The stiffness law, not a geometry: printed TPU tendon columns are the body it acts on. Kierbel 2025 is carried as the second reference solely because it supplies a printable multi-tendon body for this scheme; the tension-modulation source itself printed nothing, so both evidence lists are empty. Overlaps blk_antagonistic_tendon_co_contraction, blk_antagonistic_bowden_cable_stiffness_co and blk_elephant_trunk_active_envelope_stiffness (all: shared tension raises stiffness); what it adds is a quantitative selection rule for the tensions - aim a virtual spring at the tip error and pick the distribution that pulls hardest on it - which is directly useful for holding contact force while wiping a corner, and which the batch-01 cards do not state. Scale fields are scout proposals; the source reports no anatomy and no robot dimensions. Confidence is held down by the absence of any geometry or printed build in the primary source, and because a companion SSRRN paper of the same authors (Design and Modeling of a Planar-to-Spatial Tendon-Driven Continuum Manipulator Subjected to Uncertain Forces) came back with no abstract, so the underlying manipulator geometry could not be read.
