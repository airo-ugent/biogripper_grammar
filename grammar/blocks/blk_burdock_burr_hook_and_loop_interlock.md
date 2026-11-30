---
id: blk_burdock_burr_hook_and_loop_interlock
name: Burdock burr hook-and-loop interlock
organism: Arctium lappa / Arctium minus (burdock), seed-burr bract hooks
structure: 'The burr is a globe of stiff interlocking bracts whose tips split into
  slender, inward-curved hooks with blunt-rounded arc geometry. The counterface in
  the engineered version is a loop pile: a hook tape of many elastic J-hooks facing
  a loop tape of fine closed fibre loops, like terry or needle-loop fabric.'
function: 'Seed dispersal by attachment: the burr catches on fur and clothing and
  stays on through walking and brushing contact, then is removed by combing or peeling.
  For a gripper the same pair lets a fingertip don, hold and shed a microfibre or
  terry wipe without glue.'
mechanism: Hooks sink between the loops with little resistance under a normal press;
  under tensile load the loops are trapped behind the hook tips and the joint carries
  load until hooks straighten, loops slip off, or hooks plastically set. Hook shape
  recovery after unloading is what makes the fastener reusable, and the failure mode
  (permanently opened hooks) is what limits its life.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed for FDM; no hook dimension reported in the fetched text (source calls
    them only 'microscopic hooks')
- name: hook_pitch_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed; pitch must exceed the loop spacing of the target cloth (terry, microfibre)
- name: hook_tip_opening_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed lower bound set by a 0.4 mm FDM nozzle; too small and the hook cannot
    trap a loop
- name: hook_shank_diameter_mm
  min: 0.6
  max: 2.0
  unit: mm
  note: proposed; sets whether the hook elastically recovers or permanently straightens
- name: backing_thickness_mm
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed; stiff enough to react peel loads from a wiping stroke
- name: patch_size_mm
  min: 15
  max: 40
  unit: mm
  note: fingertip patch; library tip pads run 8-30 mm long
- name: loop_counterface_pile_height_mm
  min: 1.0
  max: 8.0
  unit: mm
  note: terry / needle-loop side, i.e. the cloth the brick must grip
- name: hooks_per_patch
  min: 40
  max: 400
  unit: count
  note: proposed, derived from patch size and pitch
references:
- doi: 10.3390/biomimetics9070390
  arxiv: null
  title: 'From Nature to Technology: Exploring the Potential of Plant-Based Materials
    and Modified Plants in Biomimetics, Bionics, and Green Innovations'
  year: 2024
  resolved: true
tags:
- adhere
- lock
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Read as narrative review (Barbinta-Patrascu 2024, Figs. 1-3): burdock (Arctium
  lappa) burr hooks inspired Velcro; hook tape + loop tape described, loop tape ''looks
  like animal fur'' and consists of fine closed loops trapped in the hooks; Velcro
  straps used to fasten wearable sleeves and postural braces. It gives no hook dimensions,
  no force and no print process, so fdm_evidence and other_print_evidence are empty.
  The fetched full text of this seed ends at the lotus section (20,000-character cap).
  Extra numbers from the same seed''s other review (Șan 2025, IJANSER 9(12):492-503)
  which has no DOI in the seed record and therefore cannot appear in references: steel
  hook-and-loop fastener ''Metaklett'' (TU Munich) withstands up to 800 °C and 35
  tons/m² tensile load (≈343 kPa), i.e. hook interlocks can be made in high-modulus
  metal, and the review lists additive manufacturing only as a future route, not an
  executed print. bio_scale_mm [8, 15] is my own estimate for a whole burr as photographed
  in the source, not a reported measurement; print_scale_mm is a fingertip patch sized
  to tile a pad. Overlap: pad_microspine (hooked spines in a soft pad) - this card
  differs because the counterface is a textile loop pile rather than a wall asperity,
  and it adds the loop-side (terry) counterface needed to carry a cleaning cloth;
  the loop side itself could be printed as pad_bristle''s bridged tufts. Confidence
  is for a macro TPU/PLA hook patch gripping real fabric, not for reproducing burr
  micro-geometry: nothing in these hits prints hooks by filament.'
provenance:
  query: burr-inspired hooks attachment fabric
  seed: h008
  source: openalex
  worker: h008
  batch: 4
---

# Burdock burr hook-and-loop interlock

Organism: Arctium lappa / Arctium minus (burdock), seed-burr bract hooks.

Structure. The burr is a globe of stiff interlocking bracts whose tips split into slender, inward-curved hooks with blunt-rounded arc geometry. The counterface in the engineered version is a loop pile: a hook tape of many elastic J-hooks facing a loop tape of fine closed fibre loops, like terry or needle-loop fabric.

Function. Seed dispersal by attachment: the burr catches on fur and clothing and stays on through walking and brushing contact, then is removed by combing or peeling. For a gripper the same pair lets a fingertip don, hold and shed a microfibre or terry wipe without glue.

Mechanism. Hooks sink between the loops with little resistance under a normal press; under tensile load the loops are trapped behind the hook tips and the joint carries load until hooks straighten, loops slip off, or hooks plastically set. Hook shape recovery after unloading is what makes the fastener reusable, and the failure mode (permanently opened hooks) is what limits its life.

Scale: organism 8 to 15 mm; proposed brick 15 to 40 mm.

References:
- From Nature to Technology: Exploring the Potential of Plant-Based Materials and Modified Plants in Biomimetics, Bionics, and Green Innovations (2024), doi:10.3390/biomimetics9070390

Notes. Read as narrative review (Barbinta-Patrascu 2024, Figs. 1-3): burdock (Arctium lappa) burr hooks inspired Velcro; hook tape + loop tape described, loop tape 'looks like animal fur' and consists of fine closed loops trapped in the hooks; Velcro straps used to fasten wearable sleeves and postural braces. It gives no hook dimensions, no force and no print process, so fdm_evidence and other_print_evidence are empty. The fetched full text of this seed ends at the lotus section (20,000-character cap). Extra numbers from the same seed's other review (Șan 2025, IJANSER 9(12):492-503) which has no DOI in the seed record and therefore cannot appear in references: steel hook-and-loop fastener 'Metaklett' (TU Munich) withstands up to 800 °C and 35 tons/m² tensile load (≈343 kPa), i.e. hook interlocks can be made in high-modulus metal, and the review lists additive manufacturing only as a future route, not an executed print. bio_scale_mm [8, 15] is my own estimate for a whole burr as photographed in the source, not a reported measurement; print_scale_mm is a fingertip patch sized to tile a pad. Overlap: pad_microspine (hooked spines in a soft pad) - this card differs because the counterface is a textile loop pile rather than a wall asperity, and it adds the loop-side (terry) counterface needed to carry a cleaning cloth; the loop side itself could be printed as pad_bristle's bridged tufts. Confidence is for a macro TPU/PLA hook patch gripping real fabric, not for reproducing burr micro-geometry: nothing in these hits prints hooks by filament.
