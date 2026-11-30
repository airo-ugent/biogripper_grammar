---
id: blk_drape_fold_pinch_hold_over_a_bar
name: Drape-fold pinch hold over a bar
organism: None reported (quasi-static cloth-folding robots). The library's press-and-drag
  soft mouth-part and wipe-pad bricks are my nearest analogue, not the papers'
structure: Two separated cloth nips connected by a rounded, cloth-facing band, so
  the sheet between them hangs free over a bar-like contact. The band is the only
  hard surface touching the cloth; the cloth slides on it rather than being dragged
  across the table.
function: Carries the two ends of a fold while gravity closes the gap between them,
  which is how a towel gets folded with a minimal number of grippers and without pressing
  the cloth flat. For a wiping tool the same geometry holds a sheet taut over a rigid
  core while the pad is dragged across a surface.
mechanism: 'Folding is reduced to moving two pinch points together and letting the
  cloth take its own equilibrium shape between them, so the gripper never has to command
  a crease. The hold must therefore grip in the normal direction and release in the
  sliding direction - a rounded band with a high-friction face supplies that: cloth
  is pinched against the bar, and as the hand moves it peels off the band one point
  at a time instead of being torn. The quasi-static model in Miller 2011 is what licenses
  this reasoning - dynamics are neglected over most of the state space, so weight
  plus two nips is the whole force budget.'
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: drape chord (pinch-point spacing)
  min: 40
  max: 200
  unit: mm
  note: set by the article being folded; towel and shirt fold sequences are parametrised
    per category in Miller 2011, no mm given
- name: bar radius
  min: 4
  max: 20
  unit: mm
  note: proposed; sets peel angle at the release line
- name: wrap angle of cloth on the band
  min: 30
  max: 180
  unit: deg
  note: proposed; governs how much the hold resists sliding
- name: cloth-facing band width
  min: 8
  max: 25
  unit: mm
  note: proposed; wide enough to hold a crease line without cutting in
- name: number of parallel bands
  min: 1
  max: 3
  unit: count
  note: one band per live fold line; my proposal
- name: band face depth (soft layer on hard core)
  min: 2
  max: 8
  unit: mm
  note: TPU skin over a PETG/PLA core, proposed to raise normal grip without raising
    sliding drag
references:
- doi: 10.1177/0278364911430417
  arxiv: null
  title: A geometric approach to robotic laundry folding
  year: 2011
  resolved: true
- doi: 10.1007/978-3-642-17452-0_24
  arxiv: null
  title: Gravity-Based Robotic Cloth Folding
  year: 2010
  resolved: true
- doi: 10.1109/robot.2010.5509439
  arxiv: null
  title: Cloth grasp point detection based on multiple-view geometric cues with application
    to robotic towel folding
  year: 2010
  resolved: true
tags:
- wrap
- conform
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'The most brick-useful finding of the seed: cloth can be held and folded by
  two nips plus its own weight, so a wipe holder does not need an active cloth tensioner.
  OVERLAP: blk_pivoting_sheet_clamp_grid_for_draping (sheet clamp grid, no organism),
  blk_substrate_anvil_wedge_grasp_of_limp, blk_gather_lip_and_absorbent_wiper_body,
  blk_wrap_angle_sized_compliant_finger; the biological press-and-drag comparisons
  blk_limpet_buccal_mass_press_and_drag_stroke, blk_giraffe_tongue_licking_wipe_stroke
  and blk_sloth_forelimb_footpad_wipe are my analogy only. Caveats: van den Berg 2010
  is a title-only record (empty abstract), so the only thing I claim from it is that
  gravity is the named folding actuator; Maitin-Shepard 2010 independently reports
  manipulations performed ''partially in the air, partially on the table'', which
  is what I read as evidence for free-drape holding. No source printed or FDM-fabricated
  any of this. print_scale_mm spans a finger-wide band to a palm-mounted bar, chosen
  from the 5-150 mm envelope.'
provenance:
  query: towel folding robot
  seed: m030
  source: openalex
  worker: m030
  batch: 3
---

# Drape-fold pinch hold over a bar

Organism: None reported (quasi-static cloth-folding robots). The library's press-and-drag soft mouth-part and wipe-pad bricks are my nearest analogue, not the papers'.

Structure. Two separated cloth nips connected by a rounded, cloth-facing band, so the sheet between them hangs free over a bar-like contact. The band is the only hard surface touching the cloth; the cloth slides on it rather than being dragged across the table.

Function. Carries the two ends of a fold while gravity closes the gap between them, which is how a towel gets folded with a minimal number of grippers and without pressing the cloth flat. For a wiping tool the same geometry holds a sheet taut over a rigid core while the pad is dragged across a surface.

Mechanism. Folding is reduced to moving two pinch points together and letting the cloth take its own equilibrium shape between them, so the gripper never has to command a crease. The hold must therefore grip in the normal direction and release in the sliding direction - a rounded band with a high-friction face supplies that: cloth is pinched against the bar, and as the hand moves it peels off the band one point at a time instead of being torn. The quasi-static model in Miller 2011 is what licenses this reasoning - dynamics are neglected over most of the state space, so weight plus two nips is the whole force budget.

Scale: organism 30 to 90 mm; proposed brick 40 to 120 mm.

References:
- A geometric approach to robotic laundry folding (2011), doi:10.1177/0278364911430417
- Gravity-Based Robotic Cloth Folding (2010), doi:10.1007/978-3-642-17452-0_24
- Cloth grasp point detection based on multiple-view geometric cues with application to robotic towel folding (2010), doi:10.1109/robot.2010.5509439

Notes. The most brick-useful finding of the seed: cloth can be held and folded by two nips plus its own weight, so a wipe holder does not need an active cloth tensioner. OVERLAP: blk_pivoting_sheet_clamp_grid_for_draping (sheet clamp grid, no organism), blk_substrate_anvil_wedge_grasp_of_limp, blk_gather_lip_and_absorbent_wiper_body, blk_wrap_angle_sized_compliant_finger; the biological press-and-drag comparisons blk_limpet_buccal_mass_press_and_drag_stroke, blk_giraffe_tongue_licking_wipe_stroke and blk_sloth_forelimb_footpad_wipe are my analogy only. Caveats: van den Berg 2010 is a title-only record (empty abstract), so the only thing I claim from it is that gravity is the named folding actuator; Maitin-Shepard 2010 independently reports manipulations performed 'partially in the air, partially on the table', which is what I read as evidence for free-drape holding. No source printed or FDM-fabricated any of this. print_scale_mm spans a finger-wide band to a palm-mounted bar, chosen from the 5-150 mm envelope.
