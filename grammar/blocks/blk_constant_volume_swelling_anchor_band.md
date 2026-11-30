---
id: blk_constant_volume_swelling_anchor_band
name: Constant-volume swelling anchor band
organism: Oligochaeta (Lumbricus terrestris) metamere hydrostat with setae; modelled
  in a metameric robot
structure: A sealed segment ringed with backward-raked bristles, its fluid kept from
  crossing to neighbours by septa, so the segment can only change shape at constant
  volume.
function: When the longitudinal muscles shorten the metamere it swells radially and
  its setae dig in, anchoring that segment while the rest of the body recovers during
  crawling and burrowing.
mechanism: Axial shortening is traded for radial expansion, so the normal force on
  the bristles rises with internal pressure and the anchoring force self-amplifies.
  A dynamic model using a modified anisotropic Coulomb law for bristle-ground contact,
  plus that amplification factor and a lateral-friction correction for the lifting
  head segment, matches measured gaits where kinematic models with ideal anchoring
  over-predict propulsion. The upshot for a brick is that grip force and pressurisation
  share one variable.
bio_scale_mm:
- 4.0
- 10.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
- tendon
parameters:
- name: axial shortening strain
  min: 15
  max: 45
  unit: '%'
  note: stroke range used by the printed bristle-skin crawler; in a constant-volume
    segment that shortening becomes the radial expansion that loads the bristles
- name: radial expansion amplification factor
  min: null
  max: null
  unit: '-'
  note: the model needs it to fit experiment; the abstract gives no value
- name: segments per chain
  min: 2
  max: 6
  unit: count
  note: metameric bodies anchor in alternating segments, which is also the minimum
    for a self-tightening band
- name: surface inclination
  min: 0
  max: null
  unit: deg
  note: the friction-controlled worm crawls horizontal and inclined platforms; upper
    bound not reported
- name: internal pressure
  min: null
  max: null
  unit: kPa
  note: not reported; anchoring force scales with it, and that single-knob coupling
    is the reason to print this brick
references:
- doi: 10.1177/02783649251344324
  arxiv: null
  title: Dynamic modeling and analysis for planar peristaltic locomotion of a metameric
    earthworm-like robot
  year: 2025
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
tags:
- wrap
- lock
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_radial_expansion_burrow_anchor_2, blk_peristaltic_dual_anchor_segment_chain
  and blk_crossed_helical_fibre_expansion_sleeve; it adds a modelled, experimentally-fitted
  design rule - anchoring force self-amplifies with radial expansion, so a bristle
  band over a pipe or inside a bore tightens itself as the actuator pulls, and actuator
  force is not the only grip knob. The 2025 source is modelling and experimentation
  on its own robot, not a bio measurement and not a print, hence empty evidence lists;
  the printed-bristle strain range is borrowed from Tirado 2024 and flagged as such.
  Organism scale is an estimate for a Lumbricus metamere (not reported). Transfer
  risk: a gripper version needs a sealed fluid chamber and the paper''s amplification
  is for a crawler''s ground contact, not a grasp, so this is a candidate brick rather
  than a tested one.'
provenance:
  query: earthworm setae anisotropic friction
  seed: b039
  source: s2
  worker: b039
  batch: 3
---

# Constant-volume swelling anchor band

Organism: Oligochaeta (Lumbricus terrestris) metamere hydrostat with setae; modelled in a metameric robot.

Structure. A sealed segment ringed with backward-raked bristles, its fluid kept from crossing to neighbours by septa, so the segment can only change shape at constant volume.

Function. When the longitudinal muscles shorten the metamere it swells radially and its setae dig in, anchoring that segment while the rest of the body recovers during crawling and burrowing.

Mechanism. Axial shortening is traded for radial expansion, so the normal force on the bristles rises with internal pressure and the anchoring force self-amplifies. A dynamic model using a modified anisotropic Coulomb law for bristle-ground contact, plus that amplification factor and a lateral-friction correction for the lifting head segment, matches measured gaits where kinematic models with ideal anchoring over-predict propulsion. The upshot for a brick is that grip force and pressurisation share one variable.

Scale: organism 4 to 10 mm; proposed brick 30 to 90 mm.

References:
- Dynamic modeling and analysis for planar peristaltic locomotion of a metameric earthworm-like robot (2025), doi:10.1177/02783649251344324
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb

Notes. Overlaps blk_radial_expansion_burrow_anchor_2, blk_peristaltic_dual_anchor_segment_chain and blk_crossed_helical_fibre_expansion_sleeve; it adds a modelled, experimentally-fitted design rule - anchoring force self-amplifies with radial expansion, so a bristle band over a pipe or inside a bore tightens itself as the actuator pulls, and actuator force is not the only grip knob. The 2025 source is modelling and experimentation on its own robot, not a bio measurement and not a print, hence empty evidence lists; the printed-bristle strain range is borrowed from Tirado 2024 and flagged as such. Organism scale is an estimate for a Lumbricus metamere (not reported). Transfer risk: a gripper version needs a sealed fluid chamber and the paper's amplification is for a crawler's ground contact, not a grasp, so this is a candidate brick rather than a tested one.
