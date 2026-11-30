---
id: blk_scott_linkage_scooping_finger_with
name: Scott-linkage scooping finger with spring float
organism: None surveyed (engineered linkage finger; the sources claim no biological
  analogue)
structure: An adaptive finger built by coupling Scott linkages to passive elastic
  elements and driving the whole thing from one linear device, with a spring-loaded
  limit that lets the finger deflect vertically when the environment gets in the way.
  The abstract describes it as more concise than prior mechanisms and mountable on
  an existing commercial arm at lower production cost.
function: One actuator delivers pinching, symmetrical scooping, asymmetrical scooping
  and adaptive enveloping, so the same finger can lift a large thin object such as
  a card off a surface and, in the tilted asymmetric configuration, hold a sheet more
  stably. The spring-limited vertical flexibility is what lets it keep working when
  a table, wall or bin edge constrains the motion, across objects of different shape,
  material and position.
mechanism: A Scott linkage traces an exact straight line at its apex point, and the
  authors exploit that linear-motion characteristic plus the linkage's geometric constraints
  to keep the finger square to the surface it scoops along. Where the finger is stopped
  by an object or a surface, the elastic element takes up the difference instead of
  jamming the bars, and motion continues into the enveloping configuration. The symmetric
  and asymmetric scooping modes come from the configuration of the two fingers rather
  than from a second actuator, with the gripper tilted in the asymmetric case.
bio_scale_mm:
- 80.0
- 150.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: linear driving devices per gripper
  min: 1
  max: 1
  unit: count
  note: '''single linear driving device''; type and model not stated in the abstract'
- name: grasp modes from that one drive
  min: 3
  max: 4
  unit: count
  note: pinch, symmetrical scoop, asymmetrical scoop, adaptive enveloping
- name: spring-limit vertical compliance stiffness
  min: null
  max: null
  unit: N/mm
  note: the elastic element behind the vertical flexibility; no value in the abstract
- name: scooped sheet thickness
  min: null
  max: null
  unit: mm
  note: '''large thin objects such as cards''; no dimensions given'
- name: gripper tilt in the asymmetric scoop
  min: null
  max: null
  unit: deg
  note: stated to improve sheet-grasp stability; angle not reported
references:
- doi: 10.23919/iccas66577.2025.11301297
  arxiv: null
  title: A Novel Robot Gripper with Scott Linkage for Scooping and Self-Adaptive Grasp
    in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract-only card - the hit had no text_file, so structure/mechanism come
  from the abstract and the topology statement about Scott linkages (parallelogram
  plus isosceles three-bar tracing an exact line) is standard mechanism textbook,
  not from the source. FUNCTIONAL OVERLAP with the scooping bricks blk_human_fingertip_scoop_under_wedge,
  blk_nail_backed_slanted_peeling_lip and blk_teleost_jaws_scoop_pinch_from_substrate
  - those get the under-sheet scoop from a lip or nail geometry, this one gets it
  from a straight-line trajectory plus a spring float, so it is a mechanism-level
  variant worth keeping beside them, not a duplicate. Mechanism-level overlap with
  cards 1, 2 and 4 (straight-line fingertip) and with blk_single_dof_four_bar_finger_linkage.
  The genuinely new ingredient for the library is the spring-limited vertical compliance
  - a finger that can be pushed flat onto an uneven surface and still close - which
  is the property gap 5 of the brief wants a printed TPU/PETG element for. PRINT:
  no process or material stated anywhere in the abstract, so both evidence lists are
  empty. ACTUATION: recorded as ''other'' because the source says only ''single linear
  driving device''; it does not name a servo. SCALES: no organism and no reported
  dimension, so bio_scale_mm mirrors the proposed 80-150 mm brick bracket - derived,
  not reported.'
provenance:
  query: self-adaptive linkage finger parallel grasp servo
  seed: k009
  source: s2
  worker: k009
  batch: 2
---

# Scott-linkage scooping finger with spring float

Organism: None surveyed (engineered linkage finger; the sources claim no biological analogue).

Structure. An adaptive finger built by coupling Scott linkages to passive elastic elements and driving the whole thing from one linear device, with a spring-loaded limit that lets the finger deflect vertically when the environment gets in the way. The abstract describes it as more concise than prior mechanisms and mountable on an existing commercial arm at lower production cost.

Function. One actuator delivers pinching, symmetrical scooping, asymmetrical scooping and adaptive enveloping, so the same finger can lift a large thin object such as a card off a surface and, in the tilted asymmetric configuration, hold a sheet more stably. The spring-limited vertical flexibility is what lets it keep working when a table, wall or bin edge constrains the motion, across objects of different shape, material and position.

Mechanism. A Scott linkage traces an exact straight line at its apex point, and the authors exploit that linear-motion characteristic plus the linkage's geometric constraints to keep the finger square to the surface it scoops along. Where the finger is stopped by an object or a surface, the elastic element takes up the difference instead of jamming the bars, and motion continues into the enveloping configuration. The symmetric and asymmetric scooping modes come from the configuration of the two fingers rather than from a second actuator, with the gripper tilted in the asymmetric case.

Scale: organism 80 to 150 mm; proposed brick 80 to 150 mm.

References:
- A Novel Robot Gripper with Scott Linkage for Scooping and Self-Adaptive Grasp in Environmental Constraints (2025), doi:10.23919/iccas66577.2025.11301297

Notes. Abstract-only card - the hit had no text_file, so structure/mechanism come from the abstract and the topology statement about Scott linkages (parallelogram plus isosceles three-bar tracing an exact line) is standard mechanism textbook, not from the source. FUNCTIONAL OVERLAP with the scooping bricks blk_human_fingertip_scoop_under_wedge, blk_nail_backed_slanted_peeling_lip and blk_teleost_jaws_scoop_pinch_from_substrate - those get the under-sheet scoop from a lip or nail geometry, this one gets it from a straight-line trajectory plus a spring float, so it is a mechanism-level variant worth keeping beside them, not a duplicate. Mechanism-level overlap with cards 1, 2 and 4 (straight-line fingertip) and with blk_single_dof_four_bar_finger_linkage. The genuinely new ingredient for the library is the spring-limited vertical compliance - a finger that can be pushed flat onto an uneven surface and still close - which is the property gap 5 of the brief wants a printed TPU/PETG element for. PRINT: no process or material stated anywhere in the abstract, so both evidence lists are empty. ACTUATION: recorded as 'other' because the source says only 'single linear driving device'; it does not name a servo. SCALES: no organism and no reported dimension, so bio_scale_mm mirrors the proposed 80-150 mm brick bracket - derived, not reported.
