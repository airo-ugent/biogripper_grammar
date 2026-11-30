---
id: blk_bistable_mid_wing_four_plate_node
name: Bistable mid-wing four-plate node
organism: Dermaptera (earwig hindwing marginal area)
structure: The squama, the ulnary area and the inner and outer apical areas form four
  plates whose four fold lines meet in one central elastic zone - a single-node, one-degree-of-freedom
  pyramid in the outer (marginal) part of the hindwing.
function: Switches the marginal area between the taut unfolded state and the folded
  state without any actuation inside the wing, and holds whichever state it has landed
  in. Its rotation is also what starts the opening sequence that the fan then follows.
mechanism: 'The angles between the plates sum to about 350 degrees, so a fully flat
  configuration is geometrically impossible and the node is permanently pre-strained;
  the soft central zone (resilin, 0.4-1.5 MPa) puts two potential-energy minima on
  either side of a snap-through barrier. Copy it with rigid printed panels and soft
  creases, using the angle deficit as the knob that sets barrier height and pre-load.
  Saito 2020 list in-flight reinforcement and snap-through stabilising mechanisms
  among this wing''s engineering assets, which is the same effect: the node carries
  load instead of collapsing once it is in the taut well.'
bio_scale_mm:
- 4.0
- 15.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Multistable bioinspired origami earwig wing showing open and closed stable states
  with fast morphing on the closing transition, activated 3D printed (process and
  material not stated in the record; Binder 2025 describe the underlying model as
  bilayer shape-memory-polymer creases), Rojas 2022
- Bistable hinge designed with 'accessible additive manufacturing techniques', one
  commonly used elastic material characterised for it (process and material not named
  in the text read), Binder 2025
actuation:
- passive
- tendon
- pneumatic
- host_jaw
parameters:
- name: plate_count
  min: 4
  max: 4
  unit: count
  note: squama, ulnary area, inner and outer apical areas (Binder 2025)
- name: fold_line_count
  min: 4
  max: 4
  unit: count
  note: four fold lines meeting in the central elastic area; 1 node, 1 degree of freedom
- name: plate_angle_sum
  min: 350
  max: 350
  unit: deg
  note: the resulting 10 deg deficit is what makes the node bistable (Binder 2025)
- name: central_zone_modulus
  min: 0.4
  max: 1.5
  unit: MPa
  note: resilin in the central elastic area (Binder 2025)
- name: crease_angle_deficit
  min: 5
  max: 15
  unit: deg
  note: proposed template sweep bracketing the biological 10 deg deficit
- name: panel_thickness
  min: 1.2
  max: 3
  unit: mm
  note: PROPOSED FDM wall for a fingertip node; no source value for this mechanism
references:
- doi: 10.3390/biomimetics11010009
  arxiv: null
  title: 'Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding'
  year: 2025
  resolved: true
- doi: 10.1073/pnas.2005769117
  arxiv: null
  title: 'Earwig fan designing: Biomimetic and evolutionary biology applications'
  year: 2020
  resolved: true
- doi: 10.6084/m9.figshare.21205744
  arxiv: null
  title: Supplementary Video 4 - Folding and unfolding of biomimetic Earwig wing from
    Multistable bioinspired origami with reprogrammable self-folding
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: shares the tip_bistable brick (blk_venus_flytrap) role - a snap-through
  tip - but the mechanism differs enough to be a second template: a rigid-origami
  node with an angle deficit and one DoF, tunable by deficit angle and panel/crease
  stiffness rather than by shell curvature, and it is bistable in both directions
  (holds folded AND holds taut) where a flytrap-style shell mainly holds one. Use
  as a scraper/wipe blade that snaps flat against a wall and pops back when it finds
  an edge. print_scale_mm: no printed size is published; 25-70 mm is a fingertip blade
  (Ishiguro''s printed fan panels are 86-125 mm for a wing, bigger than a gripper
  needs). Doubt: the two print records do not name process or material, so the FDM
  column stays empty; the snap-through barrier energy is not in the portion of Binder
  2025 available (its text file stops in Methods), so the sizing numbers would have
  to come from the full paper. The figshare entry is a supplementary video/dataset,
  i.e. low evidentiary weight, used here only as a print record.'
provenance:
  query: earwig wing folding
  seed: s198
  source: openalex
  worker: s198
  batch: 1
---

# Bistable mid-wing four-plate node

Organism: Dermaptera (earwig hindwing marginal area).

Structure. The squama, the ulnary area and the inner and outer apical areas form four plates whose four fold lines meet in one central elastic zone - a single-node, one-degree-of-freedom pyramid in the outer (marginal) part of the hindwing.

Function. Switches the marginal area between the taut unfolded state and the folded state without any actuation inside the wing, and holds whichever state it has landed in. Its rotation is also what starts the opening sequence that the fan then follows.

Mechanism. The angles between the plates sum to about 350 degrees, so a fully flat configuration is geometrically impossible and the node is permanently pre-strained; the soft central zone (resilin, 0.4-1.5 MPa) puts two potential-energy minima on either side of a snap-through barrier. Copy it with rigid printed panels and soft creases, using the angle deficit as the knob that sets barrier height and pre-load. Saito 2020 list in-flight reinforcement and snap-through stabilising mechanisms among this wing's engineering assets, which is the same effect: the node carries load instead of collapsing once it is in the taut well.

Scale: organism 4 to 15 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- Multistable bioinspired origami earwig wing showing open and closed stable states with fast morphing on the closing transition, activated 3D printed (process and material not stated in the record; Binder 2025 describe the underlying model as bilayer shape-memory-polymer creases), Rojas 2022
- Bistable hinge designed with 'accessible additive manufacturing techniques', one commonly used elastic material characterised for it (process and material not named in the text read), Binder 2025

References:
- Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding (2025), doi:10.3390/biomimetics11010009
- Earwig fan designing: Biomimetic and evolutionary biology applications (2020), doi:10.1073/pnas.2005769117
- Supplementary Video 4 - Folding and unfolding of biomimetic Earwig wing from Multistable bioinspired origami with reprogrammable self-folding (2022), doi:10.6084/m9.figshare.21205744

Notes. Overlap: shares the tip_bistable brick (blk_venus_flytrap) role - a snap-through tip - but the mechanism differs enough to be a second template: a rigid-origami node with an angle deficit and one DoF, tunable by deficit angle and panel/crease stiffness rather than by shell curvature, and it is bistable in both directions (holds folded AND holds taut) where a flytrap-style shell mainly holds one. Use as a scraper/wipe blade that snaps flat against a wall and pops back when it finds an edge. print_scale_mm: no printed size is published; 25-70 mm is a fingertip blade (Ishiguro's printed fan panels are 86-125 mm for a wing, bigger than a gripper needs). Doubt: the two print records do not name process or material, so the FDM column stays empty; the snap-through barrier energy is not in the portion of Binder 2025 available (its text file stops in Methods), so the sizing numbers would have to come from the full paper. The figshare entry is a supplementary video/dataset, i.e. low evidentiary weight, used here only as a print record.
