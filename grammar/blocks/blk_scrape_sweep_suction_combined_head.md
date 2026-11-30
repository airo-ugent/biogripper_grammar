---
id: blk_scrape_sweep_suction_combined_head
name: Scrape-sweep-suction combined head
organism: none - scraper, sweeping system and vacuuming device of a self-cleaning
  robot for tobacco residue
structure: A scraping blade at the front working an optimised trajectory, a sweeping
  system behind it that gathers the loosened material, and a vacuuming device at the
  rear, integrated as one head for the confined bottom of a distribution vehicle.
function: Detaches strongly adhered tobacco dregs and removes them in the same pass,
  converging the scattered debris into the suction path instead of leaving it spread
  over the floor, meeting the industry's cleaning-efficiency demands.
mechanism: Three actions in series - peel, converge, extract. Kinematic and rigid-body
  dynamics analysis of the scraper device optimises its trajectory and mechanical
  response so the deposit detaches without excessive friction and without cleaning
  blind spots, and the test result reports the sweeper converging scattered dregs
  over more than 20% of the area while the scrape stays stable.
bio_scale_mm:
- 150.0
- 500.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- vacuum
- passive
parameters:
- name: residue_convergence_area
  min: 20
  max: 100
  unit: '%'
  note: 'source test result: the mechanism converges scattered tobacco dregs to cover
    more than 20% of the area'
- name: cleaning_actions_in_head
  min: 3
  max: 3
  unit: count
  note: scraping mechanism + sweeping system + vacuuming device as one collaborative
    solution
- name: blade_sweep_angle_deg
  min: 15
  max: 60
  unit: deg
  note: 'PROPOSAL, not from source: trajectory is optimised by kinematic/rigid-body
    analysis but no angle or stroke is stated'
- name: blade_tip_width_mm
  min: 3
  max: 12
  unit: mm
  note: 'PROPOSAL, not from source: printed lip section that would hold the trajectory
    load without over-friction'
references:
- doi: 10.54097/79hex888
  arxiv: null
  title: Optimal Design of Cleaning Performance for Tobacco Residues Self-Cleaning
    Robots
  year: 2024
  resolved: true
tags:
- scrape
- brush
- capture
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Abstract-only (the oa_url PDF was not provided as a text file); the one number
  usable is the more-than-20%-of-area convergence, plus unquantified claims of no
  excessive friction and no cleaning blind spots. Carded for architecture rather than
  geometry: adhered residue needs detach, gather and extract on one tip, which maps
  onto a gripper carrying cleaning media - wedge lip on the leading face, bristle
  strip behind it, suction duct through the finger. Overlaps pad_bristle (the sweeping
  system is functionally a bristle array, but no pitch, length or brushing force is
  reported, so nothing new for its parameters), tip_nail_scoop (the scraper lip) and
  palm / pad_pocket for a through-head air duct; not a snap mechanism. NO FDM EVIDENCE
  and no print of any kind in this source, so both evidence lists are empty and the
  class gate is unmet. bio_scale_mm [150,500] is my assumed head scale, not a reported
  size; only the 20% figure is source data.'
provenance:
  query: cleaning robot scraper
  seed: rp026a
  source: openalex
  worker: rp026a
  batch: 4
---

# Scrape-sweep-suction combined head

Organism: none - scraper, sweeping system and vacuuming device of a self-cleaning robot for tobacco residue.

Structure. A scraping blade at the front working an optimised trajectory, a sweeping system behind it that gathers the loosened material, and a vacuuming device at the rear, integrated as one head for the confined bottom of a distribution vehicle.

Function. Detaches strongly adhered tobacco dregs and removes them in the same pass, converging the scattered debris into the suction path instead of leaving it spread over the floor, meeting the industry's cleaning-efficiency demands.

Mechanism. Three actions in series - peel, converge, extract. Kinematic and rigid-body dynamics analysis of the scraper device optimises its trajectory and mechanical response so the deposit detaches without excessive friction and without cleaning blind spots, and the test result reports the sweeper converging scattered dregs over more than 20% of the area while the scrape stays stable.

Scale: organism 150 to 500 mm; proposed brick 60 to 150 mm.

References:
- Optimal Design of Cleaning Performance for Tobacco Residues Self-Cleaning Robots (2024), doi:10.54097/79hex888

Notes. Abstract-only (the oa_url PDF was not provided as a text file); the one number usable is the more-than-20%-of-area convergence, plus unquantified claims of no excessive friction and no cleaning blind spots. Carded for architecture rather than geometry: adhered residue needs detach, gather and extract on one tip, which maps onto a gripper carrying cleaning media - wedge lip on the leading face, bristle strip behind it, suction duct through the finger. Overlaps pad_bristle (the sweeping system is functionally a bristle array, but no pitch, length or brushing force is reported, so nothing new for its parameters), tip_nail_scoop (the scraper lip) and palm / pad_pocket for a through-head air duct; not a snap mechanism. NO FDM EVIDENCE and no print of any kind in this source, so both evidence lists are empty and the class gate is unmet. bio_scale_mm [150,500] is my assumed head scale, not a reported size; only the 20% figure is source data.
