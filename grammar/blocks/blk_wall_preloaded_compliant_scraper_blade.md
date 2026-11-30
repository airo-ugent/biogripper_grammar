---
id: blk_wall_preloaded_compliant_scraper_blade
name: Wall-preloaded compliant scraper blade
organism: 'None reported (Homo sapiens tool use: a chemist scraping adhered crystals
  off a glass vial wall with a laboratory spatula)'
structure: 'A thin laboratory scraper: a narrow blade with a working edge, offset
  from the shank that the jaw grips, so the edge can be pressed square onto the inside
  of a cylindrical vessel while the body clears the mouth. Only the blade deflects;
  the shank stays rigid in the gripper.'
function: It strips powder and crystals that adhere to the wall of a narrow vessel
  so the sample can be recovered; a rigid picker cannot do this without shoving the
  vessel around or breaking the glass.
mechanism: The stroke is decomposed into a lateral normal preload against the wall,
  a torque about a horizontal axis that supplies the tangential scraping action, and
  an axial sweep; a near-planar vertical path held wall contact far better than a
  circular one. Because the blade bends, the wrench measured at the wrist is not the
  wrench at the tip, so a compliant scraper brick needs either a stiff backing or
  force inference at the edge. The visuo-tactile line of work drives the same task
  from a minimal contact state (contact present or not, the line of contact, and the
  applied wrench) rather than from the tool's geometry, which is why a curved edge
  that makes contact along a line is easier to control than a point contact.
bio_scale_mm:
- 20.0
- 20.0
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
- name: Allowed container displacement before the stroke is unsafe
  min: 20
  max: 20
  unit: mm
  note: the real-robot reward penalises shifting the vial centre by 2 cm; for an in-bore
    printed scraper this is the ceiling on lateral preload
- name: Per-command tip step
  min: 0.5
  max: 0.5
  unit: mm
  note: 0.05 cm action cap reported for the hardware policy in arXiv 2209.14875
- name: Outer wrench rate inside inner impedance rate
  min: 10
  max: 500
  unit: Hz
  note: adaptive force command at 10 Hz over a 500 Hz Cartesian impedance loop (arXiv
    2603.10979); the printed blade's own stiffness sets what is actually usable
- name: Blade compliance
  min: null
  max: null
  unit: null
  note: never quantified; the sources state only that standard laboratory spatulas
    are compliant and bendable and that this deformation breaks the wrist-to-tip force
    correspondence
- name: Printed blade or web thickness
  min: 1.6
  max: 4
  unit: mm
  note: my proposal for a PETG or TPU blade that bends under a few newtons of preload
    yet still takes a stroke; not a source value
- name: Edge radius matched to the bore
  min: null
  max: null
  unit: mm
  note: match the workpiece inner radius so contact is a line, not a point; no vial
    or tool dimensions appear in the text I could read
- name: Stroke geometry
  min: null
  max: null
  unit: null
  note: axial sweep with continuous wall contact; plane-like vertical translation
    beat a circular sweep in the source's reward shaping
references:
- doi: null
  arxiv: '2209.14875'
  title: Accelerating Laboratory Automation Through Robot Skill Learning For Sample
    Scraping
  year: 2022
  resolved: true
- doi: null
  arxiv: '2603.10979'
  title: Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous
    Materials
  year: 2026
  resolved: true
- doi: null
  arxiv: '2210.03836'
  title: Learning the Dynamics of Compliant Tool-Environment Interaction for Visuo-Tactile
    Contact Servoing
  year: 2022
  resolved: true
tags:
- scrape
- conform
- reach
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'FDM GATE NOT MET and no organism: these are control/RL papers using off-the-shelf
  metal laboratory spatulae, so this card is a design-rule and parameter donor for
  an in-bore / concave-surface scraper brick, not a biological mechanism. I read the
  extracted texts (experiments/scout/batch-03/hits/p004/00.txt and 01.txt, plus the
  abstract of arXiv 2210.03836); both texts stop inside Section III, so a printed-tool
  mention further in either paper cannot be ruled out and I did not search further
  per instructions. bio_scale_mm 20 mm is the one length actually reported in the
  task setup (the penalised vial displacement), used as the scale of the compliant-contact
  zone; print_scale_mm 25-60 mm is my choice for a fingertip blade plus conforming
  shoe. Overlaps: blk_one_way_compliant_fingertip_edge (bricks.json:3055) and blk_metal_doped_hard_edge_compliant_base
  (bricks.json:2833) for the hard-edge-on-soft-body idea, blk_reef_scraper_repeated_bite_edge
  (bricks.json:3511) and blk_basally_anchored_multicuspid_scraping (bricks.json:4819)
  for scraping rows, and blk_bending_slender_probe_into_tight_bore (bricks.json:4849)
  / blk_friction_plug_anchor_in_a_tube (bricks.json:1999) for reaching inside a bore.
  The transferable findings are the preload-plus-axial-sweep decomposition, planar-over-circular
  contact, and the wrist-to-tip force mismatch that a compliant TPU scraper will reproduce.'
provenance:
  query: scraping robot
  seed: p004
  source: arxiv
  worker: p004
  batch: 3
---

# Wall-preloaded compliant scraper blade

Organism: None reported (Homo sapiens tool use: a chemist scraping adhered crystals off a glass vial wall with a laboratory spatula).

Structure. A thin laboratory scraper: a narrow blade with a working edge, offset from the shank that the jaw grips, so the edge can be pressed square onto the inside of a cylindrical vessel while the body clears the mouth. Only the blade deflects; the shank stays rigid in the gripper.

Function. It strips powder and crystals that adhere to the wall of a narrow vessel so the sample can be recovered; a rigid picker cannot do this without shoving the vessel around or breaking the glass.

Mechanism. The stroke is decomposed into a lateral normal preload against the wall, a torque about a horizontal axis that supplies the tangential scraping action, and an axial sweep; a near-planar vertical path held wall contact far better than a circular one. Because the blade bends, the wrench measured at the wrist is not the wrench at the tip, so a compliant scraper brick needs either a stiff backing or force inference at the edge. The visuo-tactile line of work drives the same task from a minimal contact state (contact present or not, the line of contact, and the applied wrench) rather than from the tool's geometry, which is why a curved edge that makes contact along a line is easier to control than a point contact.

Scale: organism 20 to 20 mm; proposed brick 25 to 60 mm.

References:
- Accelerating Laboratory Automation Through Robot Skill Learning For Sample Scraping (2022), arXiv:2209.14875
- Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous Materials (2026), arXiv:2603.10979
- Learning the Dynamics of Compliant Tool-Environment Interaction for Visuo-Tactile Contact Servoing (2022), arXiv:2210.03836

Notes. FDM GATE NOT MET and no organism: these are control/RL papers using off-the-shelf metal laboratory spatulae, so this card is a design-rule and parameter donor for an in-bore / concave-surface scraper brick, not a biological mechanism. I read the extracted texts (experiments/scout/batch-03/hits/p004/00.txt and 01.txt, plus the abstract of arXiv 2210.03836); both texts stop inside Section III, so a printed-tool mention further in either paper cannot be ruled out and I did not search further per instructions. bio_scale_mm 20 mm is the one length actually reported in the task setup (the penalised vial displacement), used as the scale of the compliant-contact zone; print_scale_mm 25-60 mm is my choice for a fingertip blade plus conforming shoe. Overlaps: blk_one_way_compliant_fingertip_edge (bricks.json:3055) and blk_metal_doped_hard_edge_compliant_base (bricks.json:2833) for the hard-edge-on-soft-body idea, blk_reef_scraper_repeated_bite_edge (bricks.json:3511) and blk_basally_anchored_multicuspid_scraping (bricks.json:4819) for scraping rows, and blk_bending_slender_probe_into_tight_bore (bricks.json:4849) / blk_friction_plug_anchor_in_a_tube (bricks.json:1999) for reaching inside a bore. The transferable findings are the preload-plus-axial-sweep decomposition, planar-over-circular contact, and the wrist-to-tip force mismatch that a compliant TPU scraper will reproduce.
