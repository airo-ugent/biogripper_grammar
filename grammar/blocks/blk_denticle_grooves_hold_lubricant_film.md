---
id: blk_denticle_grooves_hold_lubricant_film
name: Denticle grooves hold lubricant film
organism: Selachimorpha (sharks), denticle micro-grooves used as fluid reservoirs
structure: Simplified sharp-ridged grooves copied from the denticle crown and engraved
  into the rubbing face, arranged as a patterned band on the rotating member of a
  sliding pair so each groove is a shallow cavity open to the contact.
function: In the animal these grooves reduce drag while storing fluid and steadying
  the film over the skin; in the machine they were used to keep a lubricating film
  alive during start-stop and boundary-lubricated sliding, where an unlubricated face
  would tear its film and wear.
mechanism: 'The converging groove walls pump fluid and raise local hydrodynamic pressure,
  which lifts the faces apart: measured effects were greater opening force and higher
  liquid-film stiffness, meaning the gap resists closing, and the friction coefficient
  and wear rate under boundary lubrication both fell. For a wiping or scraping tool
  this is a way to hold cleaning fluid in the contact and slide a wet face over glass
  or tile without stick-slip.'
bio_scale_mm:
- 0.151
- 0.8993
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: groove_section
  min: null
  max: null
  unit: null
  note: Denticle-like sharp ridge, geometrically simplified to allow machining and
    simulation, Shang et al. 2026
- name: groove_depth
  min: null
  max: null
  unit: mm
  note: Not given in the abstract; must come from the paper before templating
- name: groove_pitch
  min: 0.1
  max: 0.3
  unit: mm
  note: Taken from the shark-skin riblet spacing sweep (Gunawardhane 2025), where
    the tightest pitch performed best; smaller spacing better suppressed vortex penetration
- name: ridge_height
  min: 0.5
  max: 2.0
  unit: mm
  note: Printed denticle ridge heights tested for the same crown shape, Gunawardhane
    2025
- name: height_over_pitch
  min: 0.4
  max: 0.5
  unit: ratio
  note: Reported optimum for denticle relief, Gunawardhane 2025
- name: opening_force
  min: null
  max: null
  unit: N
  note: Simulated outcome metric Shang et al. varied with groove geometry; values
    not in the abstract
- name: liquid_film_stiffness
  min: null
  max: null
  unit: N_per_mm
  note: The quantity the texture is meant to raise, Shang et al. 2026
- name: friction_coefficient
  min: null
  max: null
  unit: null
  note: Measured with a pin-on-disc style friction and wear rig under boundary lubrication;
    the improvement is reported qualitatively
references:
- doi: 10.1109/srse70977.2026.11694606
  arxiv: null
  title: Biomimetic Shark Skin Design on the Rotating Ring Surface of Turbopump Mechanical
    Seals and Its Lubrication Performance Analysis
  year: 2026
  resolved: true
- doi: 10.31705/ters2025.7
  arxiv: null
  title: Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction
  year: 2025
  resolved: true
- doi: 10.1155/2018/7854321
  arxiv: null
  title: The Study of Drag Reduction on Ships Inspired by Simplified Shark Skin Imitation
  year: 2018
  resolved: true
tags:
- wipe
- scrape
- conform
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'The only card in this seed whose evidence is true solid-contact friction (friction
  coefficient and wear rate measured on a rig) rather than fluid drag, so it is the
  closest fit to the class name. Overlaps blk_oil_retaining_mushroom_microstructure
  and blk_low_friction_shearing_mushroom_array (texture that holds oil and shears
  easily), plus blk_elongated_hexagonal_wet_drainage_pockets and the tree-frog and
  torrent-frog drainage pads, which move fluid out rather than holding a film in;
  the new content is the hydrodynamic-pumping groove with a measured anti-friction
  effect. Ibrahim 2018 is cited only as evidence that a simplified, macro-scaled riblet
  keeps working when geometry is coarse, which is the assumption behind printing this
  at gripper scale (about 3.8 per cent on CFD hull models, no experiment). No printed
  evidence at all: the grooves were laser-engraved in 9Cr18 steel, so both evidence
  lists are empty and confidence is capped at 0.45.'
provenance:
  query: printed shark skin denticles friction
  seed: g033
  source: s2
  worker: g033
  batch: 3
---

# Denticle grooves hold lubricant film

Organism: Selachimorpha (sharks), denticle micro-grooves used as fluid reservoirs.

Structure. Simplified sharp-ridged grooves copied from the denticle crown and engraved into the rubbing face, arranged as a patterned band on the rotating member of a sliding pair so each groove is a shallow cavity open to the contact.

Function. In the animal these grooves reduce drag while storing fluid and steadying the film over the skin; in the machine they were used to keep a lubricating film alive during start-stop and boundary-lubricated sliding, where an unlubricated face would tear its film and wear.

Mechanism. The converging groove walls pump fluid and raise local hydrodynamic pressure, which lifts the faces apart: measured effects were greater opening force and higher liquid-film stiffness, meaning the gap resists closing, and the friction coefficient and wear rate under boundary lubrication both fell. For a wiping or scraping tool this is a way to hold cleaning fluid in the contact and slide a wet face over glass or tile without stick-slip.

Scale: organism 0.151 to 0.8993 mm; proposed brick 30 to 80 mm.

References:
- Biomimetic Shark Skin Design on the Rotating Ring Surface of Turbopump Mechanical Seals and Its Lubrication Performance Analysis (2026), doi:10.1109/srse70977.2026.11694606
- Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction (2025), doi:10.31705/ters2025.7
- The Study of Drag Reduction on Ships Inspired by Simplified Shark Skin Imitation (2018), doi:10.1155/2018/7854321

Notes. The only card in this seed whose evidence is true solid-contact friction (friction coefficient and wear rate measured on a rig) rather than fluid drag, so it is the closest fit to the class name. Overlaps blk_oil_retaining_mushroom_microstructure and blk_low_friction_shearing_mushroom_array (texture that holds oil and shears easily), plus blk_elongated_hexagonal_wet_drainage_pockets and the tree-frog and torrent-frog drainage pads, which move fluid out rather than holding a film in; the new content is the hydrodynamic-pumping groove with a measured anti-friction effect. Ibrahim 2018 is cited only as evidence that a simplified, macro-scaled riblet keeps working when geometry is coarse, which is the assumption behind printing this at gripper scale (about 3.8 per cent on CFD hull models, no experiment). No printed evidence at all: the grooves were laser-engraved in 9Cr18 steel, so both evidence lists are empty and confidence is capped at 0.45.
