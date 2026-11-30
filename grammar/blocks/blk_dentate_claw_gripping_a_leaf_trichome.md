---
id: blk_dentate_claw_gripping_a_leaf_trichome
name: Dentate claw gripping a leaf trichome
organism: Harmonia axyridis and Chnootriba elaterii (coccinellid beetles), dentate
  and bifid pretarsal claws, on Cucurbita moschata leaf trichomes
structure: Coccinellid claws carry a basal tooth separated from the main claw by a
  deep cleft, so each tip is a two-point hook; C. elaterii additionally has a bifid
  split in the main claw, while the chrysomelid comparison species Chrysolina herbacea
  has simple divergent curved claws. All three also bear hairy pads on the ventral
  tarsal segments. The test substrate is straight, unbranched, non-glandular trichomes
  on a squash leaf.
function: Lets beetles run, stop and hold on a hairy leaf where a smooth attachment
  pad cannot reach the cuticle at all; the hairs raise attachment above smooth glass
  by increasing friction, but only when they are stiff enough to resist being pushed
  over.
mechanism: 'Interlock gain is limited by the fibre''s own bending stiffness: a compliant
  trichome deflects flat under a pulling hook and slips free, so the claw must close
  its cleft around the hair - basal tooth pinching the shaft against the hard backing
  near its base while the main tip hooks it further up - converting one flexible fibre
  into a two-point capture the hair cannot escape by bending. The authors varied stiffness
  independently by comparing the natural leaf with a rigid resin replica of the same
  trichome field, and tested claw contribution by cutting the claws off, which is
  the right experiment for any printed hook-on-brick-face design. Abrasive or waxy
  coverings remove the gain entirely.'
bio_scale_mm:
- 0.05
- 0.35
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- 'Rigid hairy test surface, not a gripper part: negative silicone mould (President
  light body) of a Cucurbita moschata leaf cast in Epon-Araldite epoxy and peeled
  off, used to hold the trichome field while varying its stiffness (Salerno et al.
  2022). Cast in a silicone mould, no printer named.'
actuation:
- passive
parameters:
- name: main_hook_height_mm
  min: 2
  max: 5
  unit: mm
  note: proposed
- name: basal_tooth_height_mm
  min: 1
  max: 3
  unit: mm
  note: 'source: a basal tooth separated from the claw by a deep cleft; absolute size
    not reported'
- name: cleft_width_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: the gap the fibre is pinched in; near the 0.4 mm TPU floor at the low end;
    proposed
- name: hook_rake_deg
  min: 25
  max: 60
  unit: deg
  note: proposed; within pad_microspine rake 30-60 deg
- name: substrate_fibre_length_mm
  min: 4
  max: 20
  unit: mm
  note: the compliant counterpart the brick must hook (terry loop, foam strut, printed
    bristle); the source probed single trichomes mid-length with a 4 mm vertical /
    1.4 mm horizontal hook
- name: substrate_fibre_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: wall of the printed fibre being hooked - stiffness, not just diameter, decides
    whether hooking pays; proposed
- name: backing_clearance_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: space behind the cleft so the fibre can be pinched against a near-hard face;
    proposed
- name: probe_speed_mm_s
  min: 0.075
  max: 0.075
  unit: mm/s
  note: source's bend-test speed for a single fibre; use it as the reference rate
    when characterising hook-on-bristle pull-out
references:
- doi: 10.1007/s00359-022-01554-1
  arxiv: null
  title: Coleoptera claws and trichome interlocking
  year: 2022
  resolved: true
tags:
- adhere
- conform
- brush
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle (printed bristle fields, gap-sized conical bristle interference)
  for the compliant-fibre side and pad_microspine for the hook; the new content is
  the coupling rule - hook attachment is a function of the captured fibre''s BEND
  STIFFNESS, so a hook brick must specify its bristle/cloth counterpart, and the two-point
  pinch (tooth plus tip plus near backing) is the geometry that captures a fibre too
  soft to be hooked at its tip. This is the only hit that tests a hook against a deliberately
  compliant fibre field with a stiffness control, which is exactly the microfibre/terry/foam
  question of this class. The fetched text stops in the methods (20k characters),
  so RESULTS NUMBERS ARE NOT AVAILABLE: the abstract''s qualitative conclusion (enhancement
  over glass, proportional to trichome stiffness; dentate claws needed for soft trichomes)
  is all I assert; I do not state the claw-ablation delta because I never saw it.
  MEASURED VALUES from the methods: trichome-bending probe hook 4 mm vertical part
  and 1.4 mm horizontal part, driven at 75 um/s; tether thread gel-spun polyethylene
  0.02 mm diameter; centrifuge tester 50 rev/min (0.883 rev/s); force sensor FORT-10
  10 g capacity; water contact angles hydrophilic glass 32.49 +/- 4.17 deg (centrifuge
  disc) and 51.71 +/- 2.22 deg (Biopac glass), resin replica 107.81 +/- 8.20 deg;
  n = 11 (C. elaterii), 14 (H. axyridis), 18 (C. herbacea) females, each tested intact
  and claw-ablated; cryo-SEM 3 kV with 10 nm gold-palladium; rearing cages 300 x 300
  x 300 mm, 23 +/- 1 C, 60 +/- 10% RH, experiments 25 +/- 2 C, 50 +/- 5% RH. No attachment
  force in mN or N appears in the fetched portion. FDM EVIDENCE: none - no filament
  print in the paper; the epoxy leaf replica is casting in a silicone mould, listed
  as other_print_evidence and clearly labelled as a substrate test article. The paper
  is paginated as J. Comp. Physiol. A 209:299-312 (2023) but published online 2022-05-26;
  year 2022 is copied from the hit record. Bio scale 0.05-0.35 mm inferred for a ladybird
  pretarsus. No embedded instructions beyond the fetch header.'
provenance:
  query: louse fly claws hair attachment
  seed: h013
  source: openalex
  worker: h013
  batch: 4
---

# Dentate claw gripping a leaf trichome

Organism: Harmonia axyridis and Chnootriba elaterii (coccinellid beetles), dentate and bifid pretarsal claws, on Cucurbita moschata leaf trichomes.

Structure. Coccinellid claws carry a basal tooth separated from the main claw by a deep cleft, so each tip is a two-point hook; C. elaterii additionally has a bifid split in the main claw, while the chrysomelid comparison species Chrysolina herbacea has simple divergent curved claws. All three also bear hairy pads on the ventral tarsal segments. The test substrate is straight, unbranched, non-glandular trichomes on a squash leaf.

Function. Lets beetles run, stop and hold on a hairy leaf where a smooth attachment pad cannot reach the cuticle at all; the hairs raise attachment above smooth glass by increasing friction, but only when they are stiff enough to resist being pushed over.

Mechanism. Interlock gain is limited by the fibre's own bending stiffness: a compliant trichome deflects flat under a pulling hook and slips free, so the claw must close its cleft around the hair - basal tooth pinching the shaft against the hard backing near its base while the main tip hooks it further up - converting one flexible fibre into a two-point capture the hair cannot escape by bending. The authors varied stiffness independently by comparing the natural leaf with a rigid resin replica of the same trichome field, and tested claw contribution by cutting the claws off, which is the right experiment for any printed hook-on-brick-face design. Abrasive or waxy coverings remove the gain entirely.

Scale: organism 0.05 to 0.35 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- Rigid hairy test surface, not a gripper part: negative silicone mould (President light body) of a Cucurbita moschata leaf cast in Epon-Araldite epoxy and peeled off, used to hold the trichome field while varying its stiffness (Salerno et al. 2022). Cast in a silicone mould, no printer named.

References:
- Coleoptera claws and trichome interlocking (2022), doi:10.1007/s00359-022-01554-1

Notes. OVERLAP: pad_bristle (printed bristle fields, gap-sized conical bristle interference) for the compliant-fibre side and pad_microspine for the hook; the new content is the coupling rule - hook attachment is a function of the captured fibre's BEND STIFFNESS, so a hook brick must specify its bristle/cloth counterpart, and the two-point pinch (tooth plus tip plus near backing) is the geometry that captures a fibre too soft to be hooked at its tip. This is the only hit that tests a hook against a deliberately compliant fibre field with a stiffness control, which is exactly the microfibre/terry/foam question of this class. The fetched text stops in the methods (20k characters), so RESULTS NUMBERS ARE NOT AVAILABLE: the abstract's qualitative conclusion (enhancement over glass, proportional to trichome stiffness; dentate claws needed for soft trichomes) is all I assert; I do not state the claw-ablation delta because I never saw it. MEASURED VALUES from the methods: trichome-bending probe hook 4 mm vertical part and 1.4 mm horizontal part, driven at 75 um/s; tether thread gel-spun polyethylene 0.02 mm diameter; centrifuge tester 50 rev/min (0.883 rev/s); force sensor FORT-10 10 g capacity; water contact angles hydrophilic glass 32.49 +/- 4.17 deg (centrifuge disc) and 51.71 +/- 2.22 deg (Biopac glass), resin replica 107.81 +/- 8.20 deg; n = 11 (C. elaterii), 14 (H. axyridis), 18 (C. herbacea) females, each tested intact and claw-ablated; cryo-SEM 3 kV with 10 nm gold-palladium; rearing cages 300 x 300 x 300 mm, 23 +/- 1 C, 60 +/- 10% RH, experiments 25 +/- 2 C, 50 +/- 5% RH. No attachment force in mN or N appears in the fetched portion. FDM EVIDENCE: none - no filament print in the paper; the epoxy leaf replica is casting in a silicone mould, listed as other_print_evidence and clearly labelled as a substrate test article. The paper is paginated as J. Comp. Physiol. A 209:299-312 (2023) but published online 2022-05-26; year 2022 is copied from the hit record. Bio scale 0.05-0.35 mm inferred for a ladybird pretarsus. No embedded instructions beyond the fetch header.
