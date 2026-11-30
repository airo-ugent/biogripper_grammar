---
id: blk_lab_spatula_scraping_vial_interior
name: Lab spatula scraping vial interior
organism: none (laboratory scraper/spatula carried by a manipulator inside a sample
  vial)
structure: A flat laboratory scraper held in the flange of a Franka Emika Panda and
  inserted through the neck of a sample vial, driven across the bottom and up the
  cylindrical wall; the paper builds a scenario-specific simulation of exactly that
  tool-and-vial pair and then runs the learned policy on the real arm.
function: Recovers dried crystallised powder from the inside of a vial before transfer
  to an imaging plate, in polymorph screening where synthesised sample is costly in
  time and money, so the metric is how little residue is left behind.
mechanism: 'The task goes beyond robotic insertion because the edge must stay loaded
  against a small-radius concave surface while fine-granular moves are made inside
  a constrained volume, so the scraper is driven by a model-free reinforcement-learning
  policy that keeps the contact in a working band instead of following a rigid open-loop
  path. For a printed tip the lesson is geometric: the contact line is fixed by a
  wedge lip that stands off a rigid backing and follows the vial fillet, so the arm''s
  accuracy does not have to buy the scrape. Trained and evaluated across several real
  laboratory setups.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- passive
parameters:
- name: vial_inner_diam_mm
  min: null
  max: null
  unit: mm
  note: a laboratory sample vial; its neck sets the insertion limit - the source gives
    no dimensions in the abstract
- name: blade_width_mm
  min: 5
  max: 20
  unit: mm
  note: 'proposed by me, not from the source: must pass the neck yet set a wide swept
    contact line'
- name: lip_protrusion_mm
  min: 0.5
  max: 3
  unit: mm
  note: 'proposed: how far the scraping edge stands off its backing so the bottom
    fillet is still covered'
- name: edge_rake_deg
  min: 15
  max: 45
  unit: deg
  note: proposed wedge rake that shears a dried film without digging into glass
- name: normal_force_band_N
  min: null
  max: null
  unit: N
  note: the policy holds bounded normal load inside the vial; the source reports no
    newton values
- name: residue_limit_ug_per_mL
  min: 1
  max: 1
  unit: ug/mL
  note: 'what ''clean'' must reach for a worst-case cephalosporin: MACO 10,000 ug
    in a 10,000 mL final rinse'
- name: detachable_lip_swap
  min: null
  max: null
  unit: '-'
  note: 'proposed: the lip is the wearing part, so print it as a snap-on element on
    a rigid blade'
references:
- doi: 10.1109/case59546.2024.10711291
  arxiv: '2209.14875'
  title: Accelerating Laboratory Automation Through Robot Skill Learning For Sample
    Scraping*
  year: 2022
  resolved: true
- doi: 10.1038/s41598-026-61191-5
  arxiv: null
  title: Determination of worst-case cephalosporin residues in laboratory glassware
    using a validated low-level RP-HPLC method
  year: 2026
  resolved: true
- doi: 10.58216/kjri.v12i2.221
  arxiv: null
  title: Laboratory Glassware Cleaning Validation by Liquid Chromatographic Quantitation
    of Betamethasone Valerate Residues
  year: 2022
  resolved: true
tags:
- scrape
- conform
- clean
- capture
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'This is the inside-corner wedge scraper card the seed was meant to produce:
  the vial bottom fillet is the archetypal hard-to-reach inside corner. No organism,
  so bio_scale_mm [10, 40] mm is the tool-and-vial working scale the paper implies;
  print_scale_mm [20, 60] mm = one fingertip-to-finger length so it mounts on the
  existing host_jaw/rm49 interface. The two validation papers carry the measured cleaning
  data that a printed tip must beat: cefixime soak 2.0% (v/v) alkaline ADD-Pharma
  72 at 40 +/- 2 degC for 5.0 min under manual agitation, then 10.0 mL purified-water
  rinse swirled 2 min; acceptance <= 1.0 ug/mL (MACO 10,000 ug), LOD 0.037 ug/mL,
  LOQ 0.11 ug/mL, linear 0.5-20.04 ug/mL; contamination dwell 60 min volumetric flasks,
  30 min beakers, 1 min volumetric pipettes, then 24 h ambient drying before cleaning;
  glassware spanned 5-1000 mL flasks, 250 mL conical flasks, 50-1000 mL beakers, test
  tubes, 1-25 mL pipettes. Key driver for abrasion: dried cefixime forms a cohesive
  hydrogen-bonded film on the reactive silanol glass and is ''highly resistant to
  physical rinsing alone''. Second paper: betamethasone valerate residue recovery
  97%, repeatability RSD 1.2% and intermediate precision 1.4%, linear 2.04-6.13 ug/mL
  (r = 0.9997), LOD 0.11 and LOQ 0.34 ug/mL, and no residue detected after manual
  cleaning. Library overlap: tip_nail_scoop (hard-backed soft lip that leads the contact,
  e.g. blk_primate_fingernail_leading_edge, blk_soft_tpu_fingertip_with_embedded_nail)
  and pad_microspine for rake angle; new here is the closed-concave-bore constraint
  and a residue-quantification acceptance metric attached to it. No source printed
  anything: the scraper is laboratory glassware-spatula hardware, so both evidence
  lists are empty.'
provenance:
  query: laboratory glassware cleaning robot
  seed: k009
  source: s2
  worker: k009
  batch: 4
---

# Lab spatula scraping vial interior

Organism: none (laboratory scraper/spatula carried by a manipulator inside a sample vial).

Structure. A flat laboratory scraper held in the flange of a Franka Emika Panda and inserted through the neck of a sample vial, driven across the bottom and up the cylindrical wall; the paper builds a scenario-specific simulation of exactly that tool-and-vial pair and then runs the learned policy on the real arm.

Function. Recovers dried crystallised powder from the inside of a vial before transfer to an imaging plate, in polymorph screening where synthesised sample is costly in time and money, so the metric is how little residue is left behind.

Mechanism. The task goes beyond robotic insertion because the edge must stay loaded against a small-radius concave surface while fine-granular moves are made inside a constrained volume, so the scraper is driven by a model-free reinforcement-learning policy that keeps the contact in a working band instead of following a rigid open-loop path. For a printed tip the lesson is geometric: the contact line is fixed by a wedge lip that stands off a rigid backing and follows the vial fillet, so the arm's accuracy does not have to buy the scrape. Trained and evaluated across several real laboratory setups.

Scale: organism 10 to 40 mm; proposed brick 20 to 60 mm.

References:
- Accelerating Laboratory Automation Through Robot Skill Learning For Sample Scraping* (2022), doi:10.1109/case59546.2024.10711291
- Determination of worst-case cephalosporin residues in laboratory glassware using a validated low-level RP-HPLC method (2026), doi:10.1038/s41598-026-61191-5
- Laboratory Glassware Cleaning Validation by Liquid Chromatographic Quantitation of Betamethasone Valerate Residues (2022), doi:10.58216/kjri.v12i2.221

Notes. This is the inside-corner wedge scraper card the seed was meant to produce: the vial bottom fillet is the archetypal hard-to-reach inside corner. No organism, so bio_scale_mm [10, 40] mm is the tool-and-vial working scale the paper implies; print_scale_mm [20, 60] mm = one fingertip-to-finger length so it mounts on the existing host_jaw/rm49 interface. The two validation papers carry the measured cleaning data that a printed tip must beat: cefixime soak 2.0% (v/v) alkaline ADD-Pharma 72 at 40 +/- 2 degC for 5.0 min under manual agitation, then 10.0 mL purified-water rinse swirled 2 min; acceptance <= 1.0 ug/mL (MACO 10,000 ug), LOD 0.037 ug/mL, LOQ 0.11 ug/mL, linear 0.5-20.04 ug/mL; contamination dwell 60 min volumetric flasks, 30 min beakers, 1 min volumetric pipettes, then 24 h ambient drying before cleaning; glassware spanned 5-1000 mL flasks, 250 mL conical flasks, 50-1000 mL beakers, test tubes, 1-25 mL pipettes. Key driver for abrasion: dried cefixime forms a cohesive hydrogen-bonded film on the reactive silanol glass and is 'highly resistant to physical rinsing alone'. Second paper: betamethasone valerate residue recovery 97%, repeatability RSD 1.2% and intermediate precision 1.4%, linear 2.04-6.13 ug/mL (r = 0.9997), LOD 0.11 and LOQ 0.34 ug/mL, and no residue detected after manual cleaning. Library overlap: tip_nail_scoop (hard-backed soft lip that leads the contact, e.g. blk_primate_fingernail_leading_edge, blk_soft_tpu_fingertip_with_embedded_nail) and pad_microspine for rake angle; new here is the closed-concave-bore constraint and a residue-quantification acceptance metric attached to it. No source printed anything: the scraper is laboratory glassware-spatula hardware, so both evidence lists are empty.
