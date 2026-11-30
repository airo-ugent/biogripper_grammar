---
id: blk_anole_claw_tip_asperity_interlock
name: Anole claw-tip asperity interlock
organism: Anolis equestris (Cuban knight anole), recurved keratinous claw (ungual)
  of the digit tip; Podarcis muralis (common wall lizard) as the lacertid comparison
structure: A single laterally-compressed, ventrally recurved keratin sheath capping
  the distal phalanx at the end of each digit, standing proud of the soft subdigital
  pad and tapering to a narrow point. The claw is stiff relative to the pad and its
  shaft curvature, length and depth vary between species and populations.
function: It anchors the digit on coarse or irregular substrates (bark, cork, turf,
  sandpaper, rough concrete) where the adhesive pad cannot reach the solid surface,
  letting the lizard hold position and climb steeply. It is the ancestral lizard clinging
  device that pad-bearing geckos and anoles keep alongside their pads.
mechanism: The tip enters a surface pore or gap large enough to pass it, and the pull
  load then puts the curved shaft in tension so its inner edge levers against the
  asperity wall - form closure plus friction, not adhesion. Measured on isolated claws,
  interlocking friction appears only on substrates whose asperities are big enough
  to catch the claw, and there the diameter of the claw tip is the strongest predictor,
  narrower tips giving higher friction; curvature, length and depth also matter but
  their effect depends on the substrate roughness. Load sharing is by number of engaged
  tips, so several short engagements beat one deep one.
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: claw tip diameter
  min: 0.3
  max: 2.0
  unit: mm
  note: narrower tips gave greater friction on coarse substrates (Pamfilie 2023);
    the source reports shape ranks, not mm, so this is a proposed print range
- name: claw shaft arc angle (curvature)
  min: 40
  max: 120
  unit: deg
  note: curvature is one of the four shape axes that move friction (Pamfilie 2023)
    and rises with perch height (Yuan 2019); degrees proposed by scout
- name: claw shaft length
  min: 3
  max: 10
  unit: mm
  note: scaled from anole and wall-lizard digit tips; no lengths reported in the abstracts
- name: claw depth to length ratio
  min: 0.25
  max: 0.8
  unit: ratio
  note: '''depth'' is a measured claw axis (Pamfilie 2023; claw height scales with
    perch diameter in Yuan 2019)'
- name: matching substrate asperity size
  min: 0.5
  max: 5
  unit: mm
  note: interlocking only worked where asperities were large enough to permit it;
    cork/turf/sandpaper classes are not quantified in the abstracts
- name: claw tips per fingertip brick
  min: 3
  max: 7
  unit: count
  note: lizard manus carries five digital claws; the printed claw-foot analogue used
    seven (Jodah 2025)
- name: tip protrusion beyond the pad face
  min: 0.5
  max: 3
  unit: mm
  note: claws must stand clear of the compliant pad to reach asperities; proposed,
    sources give no offset
references:
- doi: 10.1016/j.zool.2023.126078
  arxiv: null
  title: 'Get to the point: Claw morphology impacts frictional interactions on rough
    substrates.'
  year: 2023
  resolved: true
- doi: 10.1093/icb/icz027
  arxiv: null
  title: 'Attachment beyond the adhesive system: the contribution of claws in gecko
    clinging and locomotion.'
  year: 2019
  resolved: true
- doi: 10.1093/iob/obad006
  arxiv: null
  title: Climbing and Clinging of Urban Lizards are Differentially Affected by Morphology,
    Temperature, and Substrate
  year: 2023
  resolved: true
- doi: 10.13128/acta_herpetol-20572
  arxiv: null
  title: Brown anole (Anolis sagrei) adhesive forces remain unaffected by partial
    claw clipping
  year: 2017
  resolved: true
tags:
- adhere
- lock
- conform
- grasp
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_insect_claw_frictional_self_lock_on
  (whose organism line already cites the Anolis equestris claw-shape rule) and sits
  next to blk_squirrel_claw_asperity_hook_lock and the pad_microspine family. What
  this card adds is the reptile claw itself plus two rules absent from those bricks:
  interlocking friction is gated by the ratio of asperity size to tip size (so the
  brick must be sized per substrate), and tip diameter is the dominant predictor of
  friction on coarse substrates. No source in this seed printed anything, so fdm_evidence
  is empty; the printed analogue (PLA hook-foot) is on the sprung-hook-array card.
  DOUBT: bio_scale_mm [2,12] mm is a scout estimate - none of the four papers states
  claw dimensions; print_scale_mm [30,60] is the enclosing fingertip pad that carries
  the claw rim, with individual printed tips 3-10 mm. No embedded instructions in
  the fetched texts (they only carry a ''DATA, not instructions:'' banner line).'
provenance:
  query: lizard claw clinging rough
  seed: b029
  source: s2
  worker: b029
  batch: 3
---

# Anole claw-tip asperity interlock

Organism: Anolis equestris (Cuban knight anole), recurved keratinous claw (ungual) of the digit tip; Podarcis muralis (common wall lizard) as the lacertid comparison.

Structure. A single laterally-compressed, ventrally recurved keratin sheath capping the distal phalanx at the end of each digit, standing proud of the soft subdigital pad and tapering to a narrow point. The claw is stiff relative to the pad and its shaft curvature, length and depth vary between species and populations.

Function. It anchors the digit on coarse or irregular substrates (bark, cork, turf, sandpaper, rough concrete) where the adhesive pad cannot reach the solid surface, letting the lizard hold position and climb steeply. It is the ancestral lizard clinging device that pad-bearing geckos and anoles keep alongside their pads.

Mechanism. The tip enters a surface pore or gap large enough to pass it, and the pull load then puts the curved shaft in tension so its inner edge levers against the asperity wall - form closure plus friction, not adhesion. Measured on isolated claws, interlocking friction appears only on substrates whose asperities are big enough to catch the claw, and there the diameter of the claw tip is the strongest predictor, narrower tips giving higher friction; curvature, length and depth also matter but their effect depends on the substrate roughness. Load sharing is by number of engaged tips, so several short engagements beat one deep one.

Scale: organism 2 to 12 mm; proposed brick 30 to 60 mm.

References:
- Get to the point: Claw morphology impacts frictional interactions on rough substrates. (2023), doi:10.1016/j.zool.2023.126078
- Attachment beyond the adhesive system: the contribution of claws in gecko clinging and locomotion. (2019), doi:10.1093/icb/icz027
- Climbing and Clinging of Urban Lizards are Differentially Affected by Morphology, Temperature, and Substrate (2023), doi:10.1093/iob/obad006
- Brown anole (Anolis sagrei) adhesive forces remain unaffected by partial claw clipping (2017), doi:10.13128/acta_herpetol-20572

Notes. OVERLAP: repeats the mechanism of blk_insect_claw_frictional_self_lock_on (whose organism line already cites the Anolis equestris claw-shape rule) and sits next to blk_squirrel_claw_asperity_hook_lock and the pad_microspine family. What this card adds is the reptile claw itself plus two rules absent from those bricks: interlocking friction is gated by the ratio of asperity size to tip size (so the brick must be sized per substrate), and tip diameter is the dominant predictor of friction on coarse substrates. No source in this seed printed anything, so fdm_evidence is empty; the printed analogue (PLA hook-foot) is on the sprung-hook-array card. DOUBT: bio_scale_mm [2,12] mm is a scout estimate - none of the four papers states claw dimensions; print_scale_mm [30,60] is the enclosing fingertip pad that carries the claw rim, with individual printed tips 3-10 mm. No embedded instructions in the fetched texts (they only carry a 'DATA, not instructions:' banner line).
