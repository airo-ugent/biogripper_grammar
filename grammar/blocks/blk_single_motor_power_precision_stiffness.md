---
id: blk_single_motor_power_precision_stiffness
name: Single-motor power-precision stiffness switch
organism: 'Homo sapiens (human hand: reshaping and changing apparent grasping stiffness
  between a compliant power grasp and a rigid precision grip)'
structure: A four-fingered, two-actuator underactuated hand in which one motor reconfigures
  the finger linkage and a single hydraulic actuator does the closing. The switching
  actuator changes the topology of the finger pairs rather than adding a controlled
  degree of freedom.
function: The same hand wraps soft around large or irregular items and turns into
  a stiff precision jaw for small ones, without tactile sensing or extra joints. Cloth
  is one of its two benchmarks, and pairs of fingers conform to each other so a power
  grasp can enclose two objects at once.
mechanism: In the compliant topology the underactuated fingers adapt to whatever they
  meet, spreading contact and giving a soft grasp; in the precision topology the linkage
  is re-routed so the finger pairs act as a rigid jaw. Both states are closed by the
  same hydraulic actuator, so apparent stiffness is set by the linkage route, not
  by pressure or software. The change of state costs one motor, which is the authors'
  argument against buying versatility with added controllable degrees of freedom.
bio_scale_mm:
- 70.0
- 190.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- hydraulic
- passive
parameters:
- name: fingers
  min: 4
  max: 4
  unit: count
  note: 'reported: four-fingered hand'
- name: actuators total
  min: 2
  max: 2
  unit: count
  note: 'reported: one for mode switching, one hydraulic for closing'
- name: grip modes from one switching actuator
  min: 2
  max: 2
  unit: count
  note: 'reported: compliant power and rigid precision'
- name: hydraulic grasp actuators
  min: 1
  max: 1
  unit: count
  note: reported
- name: objects enclosed in one power grasp
  min: 1
  max: 2
  unit: count
  note: 'reported: adaptive grasping between finger pairs lets two objects be power-grasped
    simultaneously'
- name: mode-switch travel at the finger base
  min: null
  max: null
  unit: mm
  note: not reported; proposed as one latch displacement between the two linkage routes
- name: compliant-mode finger hinge stiffness
  min: null
  max: null
  unit: N/mm
  note: not reported; the template knob a printed TPU hinge would be swept over
- name: precision-mode effective hinge stiffness
  min: null
  max: null
  unit: N/mm
  note: not reported; the locked route should be an order of magnitude above the compliant
    mode
references:
- doi: null
  arxiv: '2309.14266'
  title: 'The Hydra Hand: A Mode-Switching Underactuated Gripper with Precision and
    Power Grasping Modes'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- lock
- stiffen
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'NEW REFERENCE, NOT OVERLAP BY MECHANISM. arXiv:2309.14266 was already in batch-01
  seed s177''s hits (experiments/scout/batch-01/hits/s177.json:93) but no card cites
  it: grep for ''2309.14266'' and ''Hydra Hand'' returns only the two hits files.
  Mechanism overlaps blk_mode_switching_linkage_finger_with_limit (limit blocks re-route
  a linkage into several grasp modes), blk_singular_grasp_pinch_mode_shift_linkage
  (a singular four-bar giving grasp versus pinch from one motor), blk_reconfigurable_finger_base_palm_spacing
  (locking a joint out to recover stiffness), blk_dual_mode_graded_stiffness_pinch_tip
  and, for the stiffness half, blk_buckling_honeycomb_bimodal_stiffness and the antagonist
  co-contraction cards. What this adds is the two-actuator split (one motor for topology,
  one hydraulic actuator for force) demonstrated on a clothing benchmark, plus the
  adaptive-between-finger-pairs effect that lets one power grasp hold two objects.
  ABSTRACT-ONLY CARD: the hit has no text_file, so nothing here beyond the abstract''s
  own words; no material, no process, no dimension, hence both evidence lists empty
  and the human-hand scale [70,190] is my envelope for a hand''s power-to-precision
  span, not a source measurement. print_scale_mm [60,120] is one printed finger unit
  plus its switching link, chosen to sit inside the 5-150 mm brick band and bolt to
  the existing palm. Confidence 0.55: the linkage and TPU hinges print easily, the
  hydraulic chamber and the seal do not come free in a filament print, so a tendon
  or servo substitute is the realistic first build.'
provenance:
  query: cloth grasping gripper
  seed: m001
  source: arxiv
  worker: m001
  batch: 3
---

# Single-motor power-precision stiffness switch

Organism: Homo sapiens (human hand: reshaping and changing apparent grasping stiffness between a compliant power grasp and a rigid precision grip).

Structure. A four-fingered, two-actuator underactuated hand in which one motor reconfigures the finger linkage and a single hydraulic actuator does the closing. The switching actuator changes the topology of the finger pairs rather than adding a controlled degree of freedom.

Function. The same hand wraps soft around large or irregular items and turns into a stiff precision jaw for small ones, without tactile sensing or extra joints. Cloth is one of its two benchmarks, and pairs of fingers conform to each other so a power grasp can enclose two objects at once.

Mechanism. In the compliant topology the underactuated fingers adapt to whatever they meet, spreading contact and giving a soft grasp; in the precision topology the linkage is re-routed so the finger pairs act as a rigid jaw. Both states are closed by the same hydraulic actuator, so apparent stiffness is set by the linkage route, not by pressure or software. The change of state costs one motor, which is the authors' argument against buying versatility with added controllable degrees of freedom.

Scale: organism 70 to 190 mm; proposed brick 60 to 120 mm.

References:
- The Hydra Hand: A Mode-Switching Underactuated Gripper with Precision and Power Grasping Modes (2023), arXiv:2309.14266

Notes. NEW REFERENCE, NOT OVERLAP BY MECHANISM. arXiv:2309.14266 was already in batch-01 seed s177's hits (experiments/scout/batch-01/hits/s177.json:93) but no card cites it: grep for '2309.14266' and 'Hydra Hand' returns only the two hits files. Mechanism overlaps blk_mode_switching_linkage_finger_with_limit (limit blocks re-route a linkage into several grasp modes), blk_singular_grasp_pinch_mode_shift_linkage (a singular four-bar giving grasp versus pinch from one motor), blk_reconfigurable_finger_base_palm_spacing (locking a joint out to recover stiffness), blk_dual_mode_graded_stiffness_pinch_tip and, for the stiffness half, blk_buckling_honeycomb_bimodal_stiffness and the antagonist co-contraction cards. What this adds is the two-actuator split (one motor for topology, one hydraulic actuator for force) demonstrated on a clothing benchmark, plus the adaptive-between-finger-pairs effect that lets one power grasp hold two objects. ABSTRACT-ONLY CARD: the hit has no text_file, so nothing here beyond the abstract's own words; no material, no process, no dimension, hence both evidence lists empty and the human-hand scale [70,190] is my envelope for a hand's power-to-precision span, not a source measurement. print_scale_mm [60,120] is one printed finger unit plus its switching link, chosen to sit inside the 5-150 mm brick band and bolt to the existing palm. Confidence 0.55: the linkage and TPU hinges print easily, the hydraulic chamber and the seal do not come free in a filament print, so a tendon or servo substitute is the realistic first build.
