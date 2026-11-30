---
id: blk_protrusion_threshold_sequencing_latch
name: Protrusion-threshold sequencing latch
organism: None named by the sources - load-gated link sequencing and clip latch (engineering
  element) from the same folding finger
structure: A slotted hole in one link carries a protrusion that its own connect pin
  must climb over, while a spring clip on the neighbouring link snaps onto a clip
  pin, with stoppers set between the link pairs. All three elements are small features
  living inside a blade that is under 10 mm thick.
function: It forces a multi-link body to change shape in one fixed order from a single
  motor, so that a deployable claw latches before it is allowed to seat and cannot
  finish half-open inside the gap it was threaded into. Unfolding obeys the same gate
  in reverse.
mechanism: Each link stage stops until the applied load exceeds the threshold needed
  to lift the pin over the protrusion, which turns continuous slide motion into a
  sequence of discrete, ordered steps. The ordering is designed by moment balance
  on the middle link about its joint, l_clip times f_clip equals l_23 times f_3, so
  the clip only snaps first if its required snap force stays below the protrusion
  force scaled by the two moment arms. Stoppers absorb the remaining degrees of freedom
  so the latched posture is held without motor torque.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 1.5
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: clip moment-arm ratio l_23 over l_clip
  min: null
  max: null
  unit: ratio
  note: governs the ordering condition f_clip = l_23*f_3/l_clip; no numeric values
    inside the fetched text
- name: clip snap force f_clip^snap
  min: null
  max: null
  unit: N
  note: must satisfy f_clip^snap < l_23*f_3(i->g)/l_clip; not quantified before the
    20k-char cut
- name: protrusion climb-over threshold force f_3
  min: null
  max: null
  unit: N
  note: the load gate; value depends on the printed bump radius and pin preload, free
    for a template
- name: latch carrier thickness
  min: 1.0
  max: 10.0
  unit: mm
  note: clip, bump and stoppers must all fit the finger's insertion-mode thickness
- name: gates per actuation stroke
  min: 2
  max: 2
  unit: count
  note: protrusion gate plus spring-clip latch, with stoppers as a separate element
references:
- doi: 10.1109/lra.2022.3192653
  arxiv: '2211.05257'
  title: Single-fingered reconfigurable robotic gripper with a folding mechanism for
    narrow working spaces
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: the locking side is well covered by blk_bird_tendon_lock / the ratchet
  brick, blk_brittle_star_lock, blk_owl_zygapophyseal_protrusion_end_stops, blk_revolute_zygapophyseal_shear_interlock,
  blk_echinoderm_joint_catch_ligament, blk_spring_pawl_with_cable_release and the
  snap-through pair blk_stag_beetle_localized_snap_through / blk_venus_flytrap_bistable_snapping_lobe.
  What none of them carries is sequencing: a load threshold that orders the deployment
  stages of one mechanism from one motor, rather than holding a finished grasp. Useful
  as a small printed insert (bump-in-slot plus printed compliant clip) that any fold-out
  or morphing brick in the library could borrow. EVIDENCE: empty, process unstated.
  SCALE CHOICE: bio_scale_mm is the host blade''s 1.0 mm to 10 mm thickness window
  because the paper gives no measured clip or bump dimensions; print_scale_mm spans
  a 1.5 mm printed clip throat to a 25 mm latch module. DOUBT: three of five parameters
  are unquantified in the fetched text, so thresholds must come from a bench measurement;
  a TPU clip will creep and soften the gate, so this brick is PETG/nylon first. RESTRICTED=false:
  third-party IEEE RA-L letter.'
provenance:
  query: narrow space gripper
  seed: c001
  source: arxiv
  worker: c001
  batch: 2
---

# Protrusion-threshold sequencing latch

Organism: None named by the sources - load-gated link sequencing and clip latch (engineering element) from the same folding finger.

Structure. A slotted hole in one link carries a protrusion that its own connect pin must climb over, while a spring clip on the neighbouring link snaps onto a clip pin, with stoppers set between the link pairs. All three elements are small features living inside a blade that is under 10 mm thick.

Function. It forces a multi-link body to change shape in one fixed order from a single motor, so that a deployable claw latches before it is allowed to seat and cannot finish half-open inside the gap it was threaded into. Unfolding obeys the same gate in reverse.

Mechanism. Each link stage stops until the applied load exceeds the threshold needed to lift the pin over the protrusion, which turns continuous slide motion into a sequence of discrete, ordered steps. The ordering is designed by moment balance on the middle link about its joint, l_clip times f_clip equals l_23 times f_3, so the clip only snaps first if its required snap force stays below the protrusion force scaled by the two moment arms. Stoppers absorb the remaining degrees of freedom so the latched posture is held without motor torque.

Scale: organism 1 to 10 mm; proposed brick 1.5 to 25 mm.

References:
- Single-fingered reconfigurable robotic gripper with a folding mechanism for narrow working spaces (2022), doi:10.1109/lra.2022.3192653

Notes. OVERLAP: the locking side is well covered by blk_bird_tendon_lock / the ratchet brick, blk_brittle_star_lock, blk_owl_zygapophyseal_protrusion_end_stops, blk_revolute_zygapophyseal_shear_interlock, blk_echinoderm_joint_catch_ligament, blk_spring_pawl_with_cable_release and the snap-through pair blk_stag_beetle_localized_snap_through / blk_venus_flytrap_bistable_snapping_lobe. What none of them carries is sequencing: a load threshold that orders the deployment stages of one mechanism from one motor, rather than holding a finished grasp. Useful as a small printed insert (bump-in-slot plus printed compliant clip) that any fold-out or morphing brick in the library could borrow. EVIDENCE: empty, process unstated. SCALE CHOICE: bio_scale_mm is the host blade's 1.0 mm to 10 mm thickness window because the paper gives no measured clip or bump dimensions; print_scale_mm spans a 1.5 mm printed clip throat to a 25 mm latch module. DOUBT: three of five parameters are unquantified in the fetched text, so thresholds must come from a bench measurement; a TPU clip will creep and soften the gate, so this brick is PETG/nylon first. RESTRICTED=false: third-party IEEE RA-L letter.
