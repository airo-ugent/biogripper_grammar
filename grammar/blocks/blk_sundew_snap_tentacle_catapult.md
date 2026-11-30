---
id: blk_sundew_snap_tentacle_catapult
name: Sundew snap-tentacle catapult
organism: Drosera glanduligera, Drosera allantostigma, Drosera rotundifolia (Droseraceae)
  — marginal snap-tentacles of the trap leaf
structure: Long rod-like marginal tentacles with a bilaterally symmetrical glandular
  head, standing around the rim of the leaf and distinguished from the surrounding
  glue tentacles by a localised hinge zone near the base. Pygmy and Australian species
  carry them nearly glueless, so retention is done by the rod itself.
function: A mechanical touch makes the rod fling a walking insect off the leaf margin,
  often landing it back-first, onto the sticky tentacles of the leaf centre within
  a tenth of a second; the loaded blade then curls and the slower tentacles lift the
  prey into the concave middle. It converts a touch event into a one-way delivery
  stroke rather than relying on adhesion alone.
mechanism: Volume and pressure change at the hinge zone works against the local elasticity
  of that tissue, and the rod snaps through past a critical angle; in D. glanduligera
  the stroke is tissue-destructive at the hinge and therefore irreversible, so the
  tentacle cannot reset. The snap-tentacles have the lowest response rate of the tentacle
  types, read as a safety gate against wasting an irreversible stroke, but the fastest
  angular velocity.
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rod_height_mm
  min: 8
  max: 25
  unit: mm
  note: biological tentacles read sub-mm to a few mm from the reported 0.5 mm and
    2 mm figure scale bars; upscaled to what a 0.4 mm nozzle can print as a trip-prone
    rod
- name: hinge_zone_diameter_mm
  min: 0.8
  max: 3
  unit: mm
  note: thinned zone localising the snap, the printed analogue of the biological hinge
    zone
- name: rod_diameter_mm
  min: 1.5
  max: 4.5
  unit: mm
  note: stiff shank above the hinge
- name: head_diameter_mm
  min: 2
  max: 8
  unit: mm
  note: bilaterally symmetrical head that carries the load at the far end of the arc
- name: initial_inclination_deg
  min: 10
  max: 70
  unit: deg
  note: outward lean before tripping; sets whether the rod delivers inward or merely
    deflects
- name: stroke_arc_deg
  min: 90
  max: 180
  unit: deg
  note: 'proposed, not reported: the hinge rotation that puts the tip across the blade'
- name: stroke_duration_ms
  min: 75
  max: 62000
  unit: ms
  note: 75 ms to full bend in D. glanduligera; start-to-end movement times of 20 s
    (D. allantostigma) and 62 s (D. rotundifolia) in the slower species
- name: array_pitch_mm
  min: 5
  max: 15
  unit: mm
  note: spacing around the rim of a fingertip pad
references:
- doi: 10.55360/cpn421.sh574
  arxiv: null
  title: 'Catapults into a deadly trap: The unique prey capture mechanism of Drosera
    glanduligera'
  year: 2013
  resolved: true
- doi: 10.3390/plants11233212
  arxiv: null
  title: Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera
    in Terms of Response Rate, Response Time, and Speed of Movement
  year: 2022
  resolved: true
tags:
- capture
- scrape
- clean
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'New to the library: no Drosera brick exists (grep of bricks.json for sundew/Drosera/tentacle
  returns only cephalopod tentacles). Overlaps tip_bistable / blk_venus_flytrap (same
  family, snap-triggered trap) but differs: a single hinged rod with a destructive
  one-way stroke, not a whole bistable shell; also overlaps blk_print_frozen_bilayer_pre_strain_snap
  (pre-stressed snap element). That FFF prestressed-bilayer tile is the library''s
  printing precedent for the stored-energy hinge; no sundew source printed anything,
  hence the empty evidence lists. print_scale_mm was chosen as a fingertip-pad-sized
  plate carrying 8-25 mm rods, inside the library''s 5-150 mm envelope. Biological
  stroke is one-shot and tissue-destructive, so a print that survives a thousand cycles
  copies the kinematics but not the irreversibility — the template should call the
  rod a consumable insert. Sizes are from figure scale bars, not explicit lengths
  (full text stops mid-methods). Measured ranges: angular velocity 0.65-7.38 deg/s,
  response time 9-51 s, response rate 15-78%.'
provenance:
  query: sundew tentacle prey capture bending
  seed: b020
  source: s2
  worker: b020
  batch: 3
---

# Sundew snap-tentacle catapult

Organism: Drosera glanduligera, Drosera allantostigma, Drosera rotundifolia (Droseraceae) — marginal snap-tentacles of the trap leaf.

Structure. Long rod-like marginal tentacles with a bilaterally symmetrical glandular head, standing around the rim of the leaf and distinguished from the surrounding glue tentacles by a localised hinge zone near the base. Pygmy and Australian species carry them nearly glueless, so retention is done by the rod itself.

Function. A mechanical touch makes the rod fling a walking insect off the leaf margin, often landing it back-first, onto the sticky tentacles of the leaf centre within a tenth of a second; the loaded blade then curls and the slower tentacles lift the prey into the concave middle. It converts a touch event into a one-way delivery stroke rather than relying on adhesion alone.

Mechanism. Volume and pressure change at the hinge zone works against the local elasticity of that tissue, and the rod snaps through past a critical angle; in D. glanduligera the stroke is tissue-destructive at the hinge and therefore irreversible, so the tentacle cannot reset. The snap-tentacles have the lowest response rate of the tentacle types, read as a safety gate against wasting an irreversible stroke, but the fastest angular velocity.

Scale: organism 0.5 to 3 mm; proposed brick 15 to 45 mm.

References:
- Catapults into a deadly trap: The unique prey capture mechanism of Drosera glanduligera (2013), doi:10.55360/cpn421.sh574
- Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera in Terms of Response Rate, Response Time, and Speed of Movement (2022), doi:10.3390/plants11233212

Notes. New to the library: no Drosera brick exists (grep of bricks.json for sundew/Drosera/tentacle returns only cephalopod tentacles). Overlaps tip_bistable / blk_venus_flytrap (same family, snap-triggered trap) but differs: a single hinged rod with a destructive one-way stroke, not a whole bistable shell; also overlaps blk_print_frozen_bilayer_pre_strain_snap (pre-stressed snap element). That FFF prestressed-bilayer tile is the library's printing precedent for the stored-energy hinge; no sundew source printed anything, hence the empty evidence lists. print_scale_mm was chosen as a fingertip-pad-sized plate carrying 8-25 mm rods, inside the library's 5-150 mm envelope. Biological stroke is one-shot and tissue-destructive, so a print that survives a thousand cycles copies the kinematics but not the irreversibility — the template should call the rod a consumable insert. Sizes are from figure scale bars, not explicit lengths (full text stops mid-methods). Measured ranges: angular velocity 0.65-7.38 deg/s, response time 9-51 s, response rate 15-78%.
