---
id: blk_bore_wall_hugging_tube_scraper_lip
name: Bore-wall hugging tube scraper lip
organism: none, laboratory vial scraper tool tip on a 7-DoF manipulator
structure: A laboratory spatula-type scraper clamped to the robot flange, inserted
  into a narrow cylindrical vial so its edge bears on the inner wall; the tool centre
  point is defined at the scraper tip. The brick proposal is the same edge made as
  an outward-turned compliant lip on a printed sleeve.
function: Recovers crystallised powder that has stuck to the vial wall before transfer
  to an imaging plate, where recovering as much of an expensive sample as possible
  is the whole objective.
mechanism: 'Wall contact is held by feedback, not by a fixed path: the reward is penalised
  whenever the horizontal part of the scraper loses touch with the wall, so normal
  force is what the policy regulates. Motion is dominated by axial translation with
  a slow rotation, which the authors chose precisely because holding contact along
  a near-plane is easier than along a curved horizontal loop. Force/torque at the
  end-effector is the only usable sensor, since transparent glass and white crystals
  defeat vision.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: action_step
  min: 0.5
  max: 0.5
  unit: mm
  note: the 0.05 cm real-robot action limit in Table I; sets the positional resolution
    a printed lip must tolerate
- name: lateral_push_limit
  min: 20
  max: 20
  unit: mm
  note: penalty fires when the simulated vial centre shifts 2 cm; bounds the admissible
    wall-normal push
- name: bore_diameter
  min: 8
  max: 30
  unit: mm
  note: proposed; the source does not report vial or scraper dimensions
- name: lip_radial_protrusion
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed overtravel of the compliant lip, matched to the 0.5 mm action quantum
- name: lip_edge_thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed
- name: lip_rake_angle
  min: 15
  max: 45
  unit: deg
  note: proposed leading-edge angle for a scraped-off cake
- name: helix_lead
  min: 2
  max: 8
  unit: mm/rev
  note: proposed axial advance per wall pass; the source describes vertical-plus-circular
    motion without numbers
- name: wall_contact_force
  min: null
  max: null
  unit: N
  note: not reported in the fetched portion (first 20k characters, intro through reward
    function)
references:
- doi: 10.1109/case59546.2024.10711291
  arxiv: '2209.14875'
  title: Accelerating Laboratory Automation Through Robot Skill Learning For Sample
    Scraping*
  year: 2024
  resolved: true
tags:
- scrape
- reach
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'This card does NOT meet the class rule ''printed TPU bristles, hooks and scrapers
  (FDM evidence required)'': the scraper is a commercial laboratory tool and nothing
  in the fetched text mentions printing by any process, so both evidence lists are
  empty. It is offered for the one idea that is hard to get elsewhere - how to keep
  a scraping edge loaded against a concave inner wall by passive radial compliance
  plus force feedback, which is exactly the inside-of-a-tube case for this gripper
  library. bio_scale_mm [8, 25] is an assumption about sample-vial bore scale, not
  a reported figure; print_scale_mm [15, 45] is a sleeve/segment length that still
  clears a bore. Reference year: the hit record carries year 2022, the fetched page
  is arXiv:2209.14875v2 dated 17 Mar 2024 and the venue is CASE 2024, so I cite 2024.
  Overlap: only loose with tip_nail_scoop (flat pinch lip, this is a radial lip in
  a bore) and with pad_bristle (a lip, not bristles). No embedded instruction in the
  fetched text; the paper''s own footnote about a benchmark link is ordinary author
  text, not an instruction to us.'
provenance:
  query: scraping robot residue
  seed: rp026b
  source: s2
  worker: rp026b
  batch: 4
---

# Bore-wall hugging tube scraper lip

Organism: none, laboratory vial scraper tool tip on a 7-DoF manipulator.

Structure. A laboratory spatula-type scraper clamped to the robot flange, inserted into a narrow cylindrical vial so its edge bears on the inner wall; the tool centre point is defined at the scraper tip. The brick proposal is the same edge made as an outward-turned compliant lip on a printed sleeve.

Function. Recovers crystallised powder that has stuck to the vial wall before transfer to an imaging plate, where recovering as much of an expensive sample as possible is the whole objective.

Mechanism. Wall contact is held by feedback, not by a fixed path: the reward is penalised whenever the horizontal part of the scraper loses touch with the wall, so normal force is what the policy regulates. Motion is dominated by axial translation with a slow rotation, which the authors chose precisely because holding contact along a near-plane is easier than along a curved horizontal loop. Force/torque at the end-effector is the only usable sensor, since transparent glass and white crystals defeat vision.

Scale: organism 8 to 25 mm; proposed brick 15 to 45 mm.

References:
- Accelerating Laboratory Automation Through Robot Skill Learning For Sample Scraping* (2024), doi:10.1109/case59546.2024.10711291

Notes. This card does NOT meet the class rule 'printed TPU bristles, hooks and scrapers (FDM evidence required)': the scraper is a commercial laboratory tool and nothing in the fetched text mentions printing by any process, so both evidence lists are empty. It is offered for the one idea that is hard to get elsewhere - how to keep a scraping edge loaded against a concave inner wall by passive radial compliance plus force feedback, which is exactly the inside-of-a-tube case for this gripper library. bio_scale_mm [8, 25] is an assumption about sample-vial bore scale, not a reported figure; print_scale_mm [15, 45] is a sleeve/segment length that still clears a bore. Reference year: the hit record carries year 2022, the fetched page is arXiv:2209.14875v2 dated 17 Mar 2024 and the venue is CASE 2024, so I cite 2024. Overlap: only loose with tip_nail_scoop (flat pinch lip, this is a radial lip in a bore) and with pad_bristle (a lip, not bristles). No embedded instruction in the fetched text; the paper's own footnote about a benchmark link is ordinary author text, not an instruction to us.
