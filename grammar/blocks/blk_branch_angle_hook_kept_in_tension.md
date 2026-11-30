---
id: blk_branch_angle_hook_kept_in_tension
name: Branch-angle hook kept in tension
organism: Branch-angle and petiole-angle hook climbers (Hattermann, Rowe et al. 2022
  category), with rose (Rosa) stem prickles and grape (Vitis) tendrils as the engineered
  comparison
structure: A stout outward- or upward-projecting branch, prickle or petiole that forms
  a fixed open hook, with no coiling, adhesive or thigmotropic movement; some climbers
  differentiate and deploy such hooks before any contact with a support.
function: Lands on a host branch, twig or rim and carries the shoot's weight while
  the plant keeps growing, so a climber can be anchored without spending tissue on
  a searching organ.
mechanism: 'Retention is purely geometric: the hook drops over a convexity or edge
  and resists pull-out in one direction, while the plant''s own weight and continued
  growth keep the contact loaded in tension. Hattermann et al. state that hooks, branches
  and petiole-angle attachments anchor passively but must remain in tension to stay
  reliably attached, so slack equals release. Gallentine''s team built such passive
  hooks on a thin continuum stem inspired by rose prickles and grape tendrils and
  found attaching them to environmental features non-trivial, which is why they moved
  to actively deployed tendrils.'
bio_scale_mm:
- 20.0
- 300.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook throat opening
  min: 5
  max: 40
  unit: mm
  note: design proposal; must exceed the support diameter to seat and be small enough
    to hold
- name: hook depth (reach beyond the mount face)
  min: null
  max: null
  unit: mm
  note: not reported
- name: entry ramp angle
  min: 20
  max: 70
  unit: deg
  note: design proposal; governs free seating one way and bite the other
- name: tip radius
  min: 0.4
  max: 2.5
  unit: mm
  note: design proposal; sharp tips dig into foam, blunt tips skid
- name: support diameter range
  min: 5
  max: 60
  unit: mm
  note: from twigs and rims a cleaning brick would hook
- name: holding tension
  min: null
  max: null
  unit: N
  note: the controlling variable - Rowe and Speck compare the forces different attachment
    types withstand, values not in the abstract
- name: hooks per brick
  min: 1
  max: 6
  unit: count
  note: design proposal
- name: hook shaft wall thickness
  min: 1.6
  max: 4.8
  unit: mm
  note: design proposal for PETG stiffness at 3-4 perimeters
references:
- doi: 10.3389/ffgc.2022.836247
  arxiv: null
  title: 'Mind the Gap: Reach and Mechanical Diversity of Searcher Shoots in Climbing
    Plants'
  year: 2022
  resolved: true
- doi: 10.1002/9781118392409.ch23
  arxiv: null
  title: Stem biomechanics, strength of attachment, and developmental plasticity of
    vines and lianas
  year: 2014
  resolved: true
- doi: 10.3389/frobt.2020.00118
  arxiv: null
  title: 'Searching and Intertwining: Climbing Plants and GrowBots'
  year: 2020
  resolved: true
- doi: 10.1093/aobpla/plv013
  arxiv: null
  title: The behavioural ecology of climbing plants
  year: 2015
  resolved: true
tags:
- adhere
- capture
- reach
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: closest to blk_sloth_hook_claw_passive_anchor, blk_perching_claw_hook_form_closure
  and blk_hooked_toes_for_dynamic_perch_capture (single large hook, animal-derived),
  but adds the plant-side rule that a passive hook only stays attached while the jaw
  keeps it in tension, which is a control requirement for a host_jaw brick, and Gallentine''s
  negative result that passive artificial hooks were hard to seat. Bio scale: [20,
  300] is my estimate for a branch-angle hook span; none of the three sources report
  hook dimensions in the text I read. print_scale_mm [30, 120] is a hook bracket on
  a finger or wrist that can hang on a rim or edge in a cleaning task. Gianoli 2015
  and Rowe and Speck 2014 cited for attachment-mode classification and comparative
  holding forces (abstract level only for both).'
provenance:
  query: climbing plant hooks attachment mechanics
  seed: r122
  source: openalex
  worker: r122
  batch: 2
---

# Branch-angle hook kept in tension

Organism: Branch-angle and petiole-angle hook climbers (Hattermann, Rowe et al. 2022 category), with rose (Rosa) stem prickles and grape (Vitis) tendrils as the engineered comparison.

Structure. A stout outward- or upward-projecting branch, prickle or petiole that forms a fixed open hook, with no coiling, adhesive or thigmotropic movement; some climbers differentiate and deploy such hooks before any contact with a support.

Function. Lands on a host branch, twig or rim and carries the shoot's weight while the plant keeps growing, so a climber can be anchored without spending tissue on a searching organ.

Mechanism. Retention is purely geometric: the hook drops over a convexity or edge and resists pull-out in one direction, while the plant's own weight and continued growth keep the contact loaded in tension. Hattermann et al. state that hooks, branches and petiole-angle attachments anchor passively but must remain in tension to stay reliably attached, so slack equals release. Gallentine's team built such passive hooks on a thin continuum stem inspired by rose prickles and grape tendrils and found attaching them to environmental features non-trivial, which is why they moved to actively deployed tendrils.

Scale: organism 20 to 300 mm; proposed brick 30 to 120 mm.

References:
- Mind the Gap: Reach and Mechanical Diversity of Searcher Shoots in Climbing Plants (2022), doi:10.3389/ffgc.2022.836247
- Stem biomechanics, strength of attachment, and developmental plasticity of vines and lianas (2014), doi:10.1002/9781118392409.ch23
- Searching and Intertwining: Climbing Plants and GrowBots (2020), doi:10.3389/frobt.2020.00118
- The behavioural ecology of climbing plants (2015), doi:10.1093/aobpla/plv013

Notes. Overlap: closest to blk_sloth_hook_claw_passive_anchor, blk_perching_claw_hook_form_closure and blk_hooked_toes_for_dynamic_perch_capture (single large hook, animal-derived), but adds the plant-side rule that a passive hook only stays attached while the jaw keeps it in tension, which is a control requirement for a host_jaw brick, and Gallentine's negative result that passive artificial hooks were hard to seat. Bio scale: [20, 300] is my estimate for a branch-angle hook span; none of the three sources report hook dimensions in the text I read. print_scale_mm [30, 120] is a hook bracket on a finger or wrist that can hang on a rim or edge in a cleaning task. Gianoli 2015 and Rowe and Speck 2014 cited for attachment-mode classification and comparative holding forces (abstract level only for both).
