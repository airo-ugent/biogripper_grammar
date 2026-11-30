---
id: blk_bore_following_scraper_lip
name: Bore-following scraper lip
organism: none; laboratory spatula scraper blade, its horizontal wall-contact face
structure: A thin horizontal face at the tip of a bent metal shank bears on the inside
  of a cylindrical wall. The face is narrow enough that a vertical stroke keeps contact
  plane-like instead of curved.
function: Strips adhered crystals and powder off glass so they fall to the bottom
  of the vial for recovery, which is what makes sample loss in polymorph screening
  acceptable.
mechanism: 'A commanded force presses the lip radially on the bore while a torque
  about the tool''s lateral axis loads the edge tangentially, so material shears off
  rather than burnishes. Losing wall contact is penalised outright, and shifting the
  vessel 2 cm is penalised as unsafe. The tool, not the robot, is the main compliance:
  spatulas bend, so wrist wrench is not tip wrench.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: contact_band_width
  min: 8
  max: 20
  unit: mm
  note: width of the face that must stay in wall contact; no source value, proposed
- name: edge_thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed, same band as library tip_nail_scoop edge_mm
- name: contact_face_curvature
  min: null
  max: null
  unit: flat or bore-matched
  note: source prefers plane-like contact over curved translation, so a flat band
    with swap-in matched-radius inserts beats a printed cylindrical shell
- name: commanded_normal_force
  min: null
  max: null
  unit: N
  note: the learned RL action in arXiv 2603.10979; excerpt ends before experiments
    so no bounds reported, measure on first print
- name: commanded_scrape_torque
  min: null
  max: null
  unit: N.m
  note: tangential action axis in arXiv 2603.10979; bounds not reported
- name: action_step
  min: 0.5
  max: 5
  unit: mm
  note: 0.5 mm is the real-robot per-step scale listed as 0.05 cm in arXiv 2209.14875
    Table I; upper value proposed
- name: allowed_vessel_shift
  min: 20
  max: 20
  unit: mm
  note: sim penalty fires at this vessel-centre displacement; use as the ceiling on
    pushing load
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
tags:
- scrape
- clean
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Reported values: policy at 10 Hz, Cartesian impedance loop at 500 Hz, learned
  wrench beats a fixed-wrench baseline by 10.9% average over five material setups
  (arXiv 2603.10979); action scale 0.05 cm real robot, contact-loss penalty -1, vessel-shift
  penalty -0.1 at 2 cm (arXiv 2209.14875). Material is modelled as spheres each with
  a Perlin-noise dislodgement force threshold, so the load the edge must beat varies
  across the wall, which argues for a bending lip not a rigid blade. Both full texts
  are cut at 20k characters before their experiments, so this seed gives no removal
  fraction, no newtons and no tool geometry: bio_scale_mm 10-40 mm is my estimate
  of a spatula blade in a vial-scale bore, and print_scale_mm 25-70 mm is chosen to
  reach into jars and tubes with a cobot fingertip, not from any printed build. No
  source here printed anything, so the class gate FDM evidence decides is NOT met
  by k001. Overlap: tip_nail_scoop owns the convex scoop-under lip; this adds the
  concave-bore case plus its force-control parameters.'
provenance:
  query: robot scraping
  seed: k001
  source: arxiv
  worker: k001
  batch: 4
---

# Bore-following scraper lip

Organism: none; laboratory spatula scraper blade, its horizontal wall-contact face.

Structure. A thin horizontal face at the tip of a bent metal shank bears on the inside of a cylindrical wall. The face is narrow enough that a vertical stroke keeps contact plane-like instead of curved.

Function. Strips adhered crystals and powder off glass so they fall to the bottom of the vial for recovery, which is what makes sample loss in polymorph screening acceptable.

Mechanism. A commanded force presses the lip radially on the bore while a torque about the tool's lateral axis loads the edge tangentially, so material shears off rather than burnishes. Losing wall contact is penalised outright, and shifting the vessel 2 cm is penalised as unsafe. The tool, not the robot, is the main compliance: spatulas bend, so wrist wrench is not tip wrench.

Scale: organism 10 to 40 mm; proposed brick 25 to 70 mm.

References:
- Accelerating Laboratory Automation Through Robot Skill Learning For Sample Scraping (2022), arXiv:2209.14875
- Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous Materials (2026), arXiv:2603.10979

Notes. Reported values: policy at 10 Hz, Cartesian impedance loop at 500 Hz, learned wrench beats a fixed-wrench baseline by 10.9% average over five material setups (arXiv 2603.10979); action scale 0.05 cm real robot, contact-loss penalty -1, vessel-shift penalty -0.1 at 2 cm (arXiv 2209.14875). Material is modelled as spheres each with a Perlin-noise dislodgement force threshold, so the load the edge must beat varies across the wall, which argues for a bending lip not a rigid blade. Both full texts are cut at 20k characters before their experiments, so this seed gives no removal fraction, no newtons and no tool geometry: bio_scale_mm 10-40 mm is my estimate of a spatula blade in a vial-scale bore, and print_scale_mm 25-70 mm is chosen to reach into jars and tubes with a cobot fingertip, not from any printed build. No source here printed anything, so the class gate FDM evidence decides is NOT met by k001. Overlap: tip_nail_scoop owns the convex scoop-under lip; this adds the concave-bore case plus its force-control parameters.
