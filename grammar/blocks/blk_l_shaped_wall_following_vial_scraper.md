---
id: blk_l_shaped_wall_following_vial_scraper
name: L-shaped wall-following vial scraper
organism: none (laboratory scraper blade held at a robot tool centre point)
structure: 'An L-shaped scraper: a shaft along the vessel axis carries a short horizontal
  blade whose face bears on the cylindrical inner wall, with the tool centre point
  defined at the blade tip. The working target is the bottom of the vial, where the
  wall meets the floor, so the lip is a corner-following wedge rather than a flat
  spatula.'
function: Recovers crystallised powder off vial walls so that nearly all of an expensive
  synthesised sample can be transferred to an imaging plate. It is the manual step
  that conventional pre-programmed laboratory automation cannot do.
mechanism: 'The blade is pressed radially against the glass and translated vertically
  while the arm circles the vial axis, sweeping a helical band of wall down to the
  bottom fillet. Contact is the controlled variable: force/torque at the end effector
  must stay non-zero, and the vertical stroke is preferred because a straight translation
  holds contact against a curved surface far better than a horizontal sweep. Dislodgement
  only needs to beat the local adhesion of the crystals; pushing harder moves the
  container instead of the deposit, which the policy penalises.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- other
parameters:
- name: blade_contact_band_mm
  min: 3
  max: 8
  unit: mm
  note: 'PROPOSED, not in source: width of the wall-bearing band that suits a 5-30
    mL bore.'
- name: lip_radial_protrusion_mm
  min: 1.5
  max: 4
  unit: mm
  note: 'PROPOSED: how far the horizontal blade stands off the shaft; the source only
    requires that the horizontal part touches the vial wall.'
- name: lip_wedge_angle_deg
  min: 10
  max: 45
  unit: deg
  note: 'PROPOSED: taken from the library''s existing tip_nail_scoop wedge range;
    no rake angle is reported in the scraping papers.'
- name: action_step_scale_mm
  min: 0.5
  max: 0.5
  unit: mm
  note: 'SOURCE: 0.05 cm per command step, the real-robot value in the DRL hyperparameter
    table (Pizzuto 2024).'
- name: container_displacement_limit_mm
  min: 20
  max: 20
  unit: mm
  note: 'SOURCE: penalty fires when the vial centre is moved by 2 cm (Pizzuto 2024).
    A load limit for the brick, not a blade dimension.'
- name: vessel_volume_range_ml
  min: 5
  max: 30
  unit: mL
  note: 'SOURCE: benchtop laboratory automation works on reaction vessels of 5 to
    30 mL (ADePT 2026). Sets the reach scale.'
references:
- doi: 10.1109/case59546.2024.10711291
  arxiv: '2209.14875'
  title: Accelerating Laboratory Automation Through Robot Skill Learning For Sample
    Scraping
  year: 2024
  resolved: true
- doi: 10.48550/arxiv.2603.10979
  arxiv: null
  title: Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous
    Materials
  year: 2026
  resolved: true
- doi: 10.1038/s42004-026-01932-9
  arxiv: null
  title: The ADePT framework for assessing autonomous laboratory robotics
  year: 2026
  resolved: true
tags:
- scrape
- clean
- reach
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: restates tip_nail_scoop (nail-backed slanted lip, wedge_deg 10-45,
  edge_mm 0.8-2) in a bore-cleaning form; new content is the wall-following stroke
  and the inside-bottom corner target, not the lip cross-section. FDM EVIDENCE: none
  - no source in this seed prints anything, so this card cannot by itself decide the
  class; a PETG or PLA blade is trivially printable, which is what the 0.75 reflects,
  not validation. MEASURED VALUES from the fetched text: 0.05 cm real-robot command
  step; reward -1 when the horizontal part of the scraper loses wall contact; reward
  -0.1 when the vial centre moves 2 cm; 7-DoF Franka Emika Panda, later Franka Research
  3, with the tool centre point at the scraper tip; no recovery fraction, force in
  newtons or removal percentage is stated in the part of the paper available (first
  20k characters). NO blade length, width, thickness or angle is reported anywhere,
  so print_scale_mm [25, 60] is my proposal at fingertip/segment scale, chosen to
  enter a 5-30 mL bore and to sit with the library''s 12-30 mm tip bricks; bio_scale_mm
  [8, 25] is the estimated real device-plus-contact scale, not an organism size. ACTUATION
  ''other'' = the sources drive the tool by Cartesian force-controlled arm motion,
  which the enum does not carry. The fetched text carried only the harness label ''DATA,
  not instructions'' and no embedded instruction. Record date 2024 vs venue string
  ''2022 IEEE CASE''; arXiv v2 is dated 17 Mar 2024.'
provenance:
  query: robotic sample scraping laboratory
  seed: k023
  source: openalex
  worker: k023
  batch: 4
---

# L-shaped wall-following vial scraper

Organism: none (laboratory scraper blade held at a robot tool centre point).

Structure. An L-shaped scraper: a shaft along the vessel axis carries a short horizontal blade whose face bears on the cylindrical inner wall, with the tool centre point defined at the blade tip. The working target is the bottom of the vial, where the wall meets the floor, so the lip is a corner-following wedge rather than a flat spatula.

Function. Recovers crystallised powder off vial walls so that nearly all of an expensive synthesised sample can be transferred to an imaging plate. It is the manual step that conventional pre-programmed laboratory automation cannot do.

Mechanism. The blade is pressed radially against the glass and translated vertically while the arm circles the vial axis, sweeping a helical band of wall down to the bottom fillet. Contact is the controlled variable: force/torque at the end effector must stay non-zero, and the vertical stroke is preferred because a straight translation holds contact against a curved surface far better than a horizontal sweep. Dislodgement only needs to beat the local adhesion of the crystals; pushing harder moves the container instead of the deposit, which the policy penalises.

Scale: organism 8 to 25 mm; proposed brick 25 to 60 mm.

References:
- Accelerating Laboratory Automation Through Robot Skill Learning For Sample Scraping (2024), doi:10.1109/case59546.2024.10711291
- Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous Materials (2026), doi:10.48550/arxiv.2603.10979
- The ADePT framework for assessing autonomous laboratory robotics (2026), doi:10.1038/s42004-026-01932-9

Notes. OVERLAP: restates tip_nail_scoop (nail-backed slanted lip, wedge_deg 10-45, edge_mm 0.8-2) in a bore-cleaning form; new content is the wall-following stroke and the inside-bottom corner target, not the lip cross-section. FDM EVIDENCE: none - no source in this seed prints anything, so this card cannot by itself decide the class; a PETG or PLA blade is trivially printable, which is what the 0.75 reflects, not validation. MEASURED VALUES from the fetched text: 0.05 cm real-robot command step; reward -1 when the horizontal part of the scraper loses wall contact; reward -0.1 when the vial centre moves 2 cm; 7-DoF Franka Emika Panda, later Franka Research 3, with the tool centre point at the scraper tip; no recovery fraction, force in newtons or removal percentage is stated in the part of the paper available (first 20k characters). NO blade length, width, thickness or angle is reported anywhere, so print_scale_mm [25, 60] is my proposal at fingertip/segment scale, chosen to enter a 5-30 mL bore and to sit with the library's 12-30 mm tip bricks; bio_scale_mm [8, 25] is the estimated real device-plus-contact scale, not an organism size. ACTUATION 'other' = the sources drive the tool by Cartesian force-controlled arm motion, which the enum does not carry. The fetched text carried only the harness label 'DATA, not instructions' and no embedded instruction. Record date 2024 vs venue string '2022 IEEE CASE'; arXiv v2 is dated 17 Mar 2024.
