---
id: blk_pre_stressed_band_flat_to_curl_finger
name: Pre-stressed band flat-to-curl finger
organism: None reported (commercial pre-stressed spring steel band; the hit is an
  aerial-manipulation gripper, no organism)
structure: 'One straight pre-stressed strip forms both fingers: its middle rides a
  vertical slider on the base and it rests on two inner support beams of a 3D-printed
  rigid base, with two outer beams set slightly lower at the free ends. A geared DC
  motor with a magnetic encoder winds two equal-slack fishing lines on a single dual-cable
  spool - the inner loop pushes the slider up, the outer loop pulls the strip flat
  - and a cable-management box keeps the loops from tangling on release.'
function: 'Grasping is entirely passive and impact-triggered: pressing an object between
  the inner beams snaps the strip into its curled state and the object is held with
  no power. The motor only reopens the gripper, which removes the pneumatics that
  other pre-stressed-beam grippers need, and the straight open state tolerates roughly
  80 mm of misalignment with the object.'
mechanism: 'The strip is a two-state bistable beam: flat and fully curled are the
  two stable shapes, separated by a buckling barrier supplied by the stored pre-stress.
  Once the impact force exceeds the triggering force the strip curls rapidly and,
  being flexible, conforms to the object profile. The triggering force is a second-order
  polynomial in the spacing of the two inner beams, so bases with four different spacings
  were printed to tune it, and linear-spring pretension on the slider drops the triggering
  force steeply at first and more gradually after that; the outer beams are set lower
  so the cable must bend the band past straight to re-latch the flat state.'
bio_scale_mm:
- 80.0
- 160.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- rigid gripper base holding the pre-stressed band, cable-management box and four
  inner-beam variants, 3D printed (filament and process not stated), Yadav 2023
- 3D-printed base used to hold the gripper in the lower jaw of the test stand for
  triggering-force measurement, Yadav 2023
actuation:
- passive
- tendon
- servo
parameters:
- name: inner-beam support distance
  min: null
  max: null
  unit: mm
  note: 'primary tuning knob: four printed bases with different spacings; triggering
    force is a second-order polynomial in this distance and one spacing gave the lowest
    value. The four numerals sit in inline math and were dropped by the text extraction.'
- name: outer-beam drop below inner beams
  min: null
  max: null
  unit: mm
  note: outer beams set lower so the band must be bent past straight to return to
    and hold the flat state; the offset numeral was dropped by the extraction.
- name: pretension spring free length
  min: 14.55
  max: 14.55
  unit: mm
  note: two commercial linear springs (NEIKO 50465A) rigged base-to-slider with fishing
    line to lower the triggering force; pretension set by moving the spring anchor.
- name: pretension force
  min: null
  max: null
  unit: N
  note: four to five pretensions swept; steep drop in triggering force between zero
    and the first pretension, then gradual. Chosen window gives a small but disturbance-immune
    triggering force. Numerals dropped by the extraction.
- name: triggering force
  min: null
  max: null
  unit: N
  note: measured with a Mark-10 M5-2 gauge at a slow approach rate; the un-pretensioned
    minimum and the pretensioned operating range are both stated only as numerals
    that were dropped.
- name: gripper-to-object alignment tolerance
  min: 80
  max: 80
  unit: mm
  note: 'from the abstract: the flat open state lets the gripper work without precise
    alignment within an 80 mm tolerance.'
- name: contact-point offset from band centre
  min: null
  max: null
  unit: mm
  note: triggering force re-measured over an off-centre range so an oblique aerial
    contact still fires the snap; range numerals dropped by the extraction.
- name: band length x width x thickness
  min: null
  max: null
  unit: mm
  note: given as a three-number size in the text but all three digits were dropped;
    a printed brick would replace the steel band with a pre-stressed PETG or TPU strip
    of comparable stored energy.
references:
- doi: null
  arxiv: '2311.00769'
  title: 'An Integrated Approach to Aerial Grasping: Combining a Bistable Gripper
    with Adaptive Control'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2206.14867'
  title: Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- lock
- capture
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: closest existing bricks are blk_impact_latched_bistable_arch_gripper
  (impact-triggered bistable grasp) and blk_series_bistable_arches_with_negative (bistable
  arches in series); this card adds two things they do not carry - the single-motor
  dual-cable reopen loop that retires the usual pneumatic reset, and the support-beam
  spacing as a printed, swappable tuning knob for triggering force. Also supports
  the single-servo linkage class: one motor, two cable loops, no proportional sensing
  needed. 2206.14867 is cited as the same physics (lateral-torsional buckling plus
  snap-through of pre-buckled thin-wall domes assembled 2D-to-3D, and an explicitly
  finger-like soft gripper) but states no fabrication process, so I record no print
  evidence from it. Scales: the bio column is N/A and I have used the source device
  scale instead, anchored on the 80 mm alignment tolerance since the band''s own dimensions
  were dropped by the extraction; print_scale_mm 60-150 mm is my proposal for a single
  printed bistable strip finger on a cobot gripper. Residual risk: the bistable element
  in the source is spring steel, so nothing here proves the flat-to-curl bistability
  in TPU/PETG; a printed strip would need thicker walls or a pre-set curl to store
  comparable energy.'
provenance:
  query: bistable gripper
  seed: t004
  source: arxiv
  worker: t004
  batch: 2
---

# Pre-stressed band flat-to-curl finger

Organism: None reported (commercial pre-stressed spring steel band; the hit is an aerial-manipulation gripper, no organism).

Structure. One straight pre-stressed strip forms both fingers: its middle rides a vertical slider on the base and it rests on two inner support beams of a 3D-printed rigid base, with two outer beams set slightly lower at the free ends. A geared DC motor with a magnetic encoder winds two equal-slack fishing lines on a single dual-cable spool - the inner loop pushes the slider up, the outer loop pulls the strip flat - and a cable-management box keeps the loops from tangling on release.

Function. Grasping is entirely passive and impact-triggered: pressing an object between the inner beams snaps the strip into its curled state and the object is held with no power. The motor only reopens the gripper, which removes the pneumatics that other pre-stressed-beam grippers need, and the straight open state tolerates roughly 80 mm of misalignment with the object.

Mechanism. The strip is a two-state bistable beam: flat and fully curled are the two stable shapes, separated by a buckling barrier supplied by the stored pre-stress. Once the impact force exceeds the triggering force the strip curls rapidly and, being flexible, conforms to the object profile. The triggering force is a second-order polynomial in the spacing of the two inner beams, so bases with four different spacings were printed to tune it, and linear-spring pretension on the slider drops the triggering force steeply at first and more gradually after that; the outer beams are set lower so the cable must bend the band past straight to re-latch the flat state.

Scale: organism 80 to 160 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- rigid gripper base holding the pre-stressed band, cable-management box and four inner-beam variants, 3D printed (filament and process not stated), Yadav 2023
- 3D-printed base used to hold the gripper in the lower jaw of the test stand for triggering-force measurement, Yadav 2023

References:
- An Integrated Approach to Aerial Grasping: Combining a Bistable Gripper with Adaptive Control (2023), arXiv:2311.00769
- Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots (2022), arXiv:2206.14867

Notes. Overlap: closest existing bricks are blk_impact_latched_bistable_arch_gripper (impact-triggered bistable grasp) and blk_series_bistable_arches_with_negative (bistable arches in series); this card adds two things they do not carry - the single-motor dual-cable reopen loop that retires the usual pneumatic reset, and the support-beam spacing as a printed, swappable tuning knob for triggering force. Also supports the single-servo linkage class: one motor, two cable loops, no proportional sensing needed. 2206.14867 is cited as the same physics (lateral-torsional buckling plus snap-through of pre-buckled thin-wall domes assembled 2D-to-3D, and an explicitly finger-like soft gripper) but states no fabrication process, so I record no print evidence from it. Scales: the bio column is N/A and I have used the source device scale instead, anchored on the 80 mm alignment tolerance since the band's own dimensions were dropped by the extraction; print_scale_mm 60-150 mm is my proposal for a single printed bistable strip finger on a cobot gripper. Residual risk: the bistable element in the source is spring steel, so nothing here proves the flat-to-curl bistability in TPU/PETG; a printed strip would need thicker walls or a pre-set curl to store comparable energy.
