---
id: blk_single_tendon_claw_splay_and_hook
name: Single-tendon claw splay and hook
organism: Coleoptera pretarsus (flower beetle Mecynorhina torquata; unguitractor apparatus)
structure: A pair of sharp recurved claws hinged at the end of the last tarsomere
  and joined by a flexible membrane, with the unguitractor tendon organ linking one
  muscle to both claws at once.
function: 'Attachment on substrates too coarse for adhesive pads: where the mean radius
  of surface protrusions exceeds the claw-tip diameter the beetle hooks on by frictional
  self-lock, and it detaches just by relaxing the muscle, which is why it walks smoothly
  over mesh and even over wool cloth.'
mechanism: 'One tendon pull drives the claw base through the membrane, which splays
  the pair apart and rotates both tips downward into a bar or mesh strand; release
  lets the joint elasticity return them to a closed, trailing pose. Under withdrawal
  the recurved tip jams against the asperity, so load rises until either the claw
  slips out or the structure fails - form closure with a single degree of actuation.
  The source''s printed version made exactly this coupling: claws open and rotate
  down on a string pull, and hooking force was measured against a 5 mm stainless rod.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- 'Resin-printed (ABS-like, ANYCUBIC Photon Mono) pretarsal element on the artificial
  tarsus: string pull opens the claws and rotates them down, release returns them;
  tested hooking a 5 mm stainless rod, Tran-Ngoc 2022'
actuation:
- tendon
- passive
- servo
parameters:
- name: claws per tip
  min: 2
  max: 2
  unit: count
  note: paired claws splayed together by the one unguitractor tendon
- name: engageable protrusion diameter
  min: 5
  max: 25
  unit: mm
  note: 5 mm rod in the printed hook test, 25 mm nylon mesh in the walking test
- name: claw tip diameter
  min: null
  max: 2.0
  unit: mm
  note: not reported numerically; the beetle hooks a mesh with 2 mm gaps, so its tips
    are well under 2 mm - ceiling only, and the self-lock rule is tip radius smaller
    than asperity radius
- name: claw return elasticity
  min: 0.54
  max: 0.54
  unit: N/mm
  note: spring constant used at the printed claw and tarsal joints for the open-and-return
    action
- name: tendon pulls per tip
  min: 1
  max: 1
  unit: count
  note: one line drives both claws; alternative to independently sprung hooks
- name: withdrawal force to release
  min: null
  max: null
  unit: N
  note: measured with a 100 N gauge at 0.05 N resolution up to slip or failure; the
    value itself is past the 20k-character extract
- name: tip radius of curvature
  min: null
  max: null
  unit: mm
  note: recurved in the source; no radius given - sweep it as the main template variable
references:
- doi: 10.1088/1748-3190/ac78b5
  arxiv: '2203.10918'
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
tags:
- grasp
- lock
- capture
- reach
- conform
confidence: 0.7
status: parked
restricted: false
notes: 'OVERLAP: same mechanism family as blk_insect_claw_frictional_self_lock_on
  (Pachnoda, Serica), blk_paired_elastically_connected_pretarsal (paired claws joined
  by a membrane) and blk_beetle_claw_spiny_interlocking_grip; hook form closure also
  sits near blk_perching_claw_hook_form_closure and blk_squirrel_claw_asperity_hook_lock.
  The new content is the coupling rule (one tendon simultaneously splays and rotates
  the claws down, then self-returns) shown working on a print, and the 5 mm rod /
  25 mm mesh engagement sizes - the existing cards carry the biology and the claw-shape
  rule, this one carries the actuation kinematics. Useful against the cloth-holding
  class: the source notes sharp-clawed beetles walk on wool cloth smoothly, so a coarse
  recurved claw need not snag a wiping cloth badly. BIO SCALE: claws as a fraction
  of a 2-12 mm tarsus on a 5-7 cm beetle, inferred, not stated. PRINT SCALE: my proposal,
  a fingertip-mounted claw pair 12-40 mm sized to engage 5-25 mm asperities; the source
  scaled its tarsus 8x but gives no claw dimension. FDM: none stated - resin print
  only. The paper also discusses DIGbot''s springed passive tarsus (2 cm screen mesh,
  spine slippage when turning) but I did not read that source, so it is not cited.'
provenance:
  query: insect claw
  seed: b011
  source: arxiv
  worker: b011
  batch: 3
---

# Single-tendon claw splay and hook

Organism: Coleoptera pretarsus (flower beetle Mecynorhina torquata; unguitractor apparatus).

Structure. A pair of sharp recurved claws hinged at the end of the last tarsomere and joined by a flexible membrane, with the unguitractor tendon organ linking one muscle to both claws at once.

Function. Attachment on substrates too coarse for adhesive pads: where the mean radius of surface protrusions exceeds the claw-tip diameter the beetle hooks on by frictional self-lock, and it detaches just by relaxing the muscle, which is why it walks smoothly over mesh and even over wool cloth.

Mechanism. One tendon pull drives the claw base through the membrane, which splays the pair apart and rotates both tips downward into a bar or mesh strand; release lets the joint elasticity return them to a closed, trailing pose. Under withdrawal the recurved tip jams against the asperity, so load rises until either the claw slips out or the structure fails - form closure with a single degree of actuation. The source's printed version made exactly this coupling: claws open and rotate down on a string pull, and hooking force was measured against a 5 mm stainless rod.

Scale: organism 0.5 to 3 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- Resin-printed (ABS-like, ANYCUBIC Photon Mono) pretarsal element on the artificial tarsus: string pull opens the claws and rotates them down, release returns them; tested hooking a 5 mm stainless rod, Tran-Ngoc 2022

References:
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5

Notes. OVERLAP: same mechanism family as blk_insect_claw_frictional_self_lock_on (Pachnoda, Serica), blk_paired_elastically_connected_pretarsal (paired claws joined by a membrane) and blk_beetle_claw_spiny_interlocking_grip; hook form closure also sits near blk_perching_claw_hook_form_closure and blk_squirrel_claw_asperity_hook_lock. The new content is the coupling rule (one tendon simultaneously splays and rotates the claws down, then self-returns) shown working on a print, and the 5 mm rod / 25 mm mesh engagement sizes - the existing cards carry the biology and the claw-shape rule, this one carries the actuation kinematics. Useful against the cloth-holding class: the source notes sharp-clawed beetles walk on wool cloth smoothly, so a coarse recurved claw need not snag a wiping cloth badly. BIO SCALE: claws as a fraction of a 2-12 mm tarsus on a 5-7 cm beetle, inferred, not stated. PRINT SCALE: my proposal, a fingertip-mounted claw pair 12-40 mm sized to engage 5-25 mm asperities; the source scaled its tarsus 8x but gives no claw dimension. FDM: none stated - resin print only. The paper also discusses DIGbot's springed passive tarsus (2 cm screen mesh, spine slippage when turning) but I did not read that source, so it is not cited.
