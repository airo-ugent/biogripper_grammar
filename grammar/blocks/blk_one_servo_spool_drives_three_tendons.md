---
id: blk_one_servo_spool_drives_three_tendons
name: One servo spool drives three tendons
organism: No organism named in source; converging flexor bundles sharing one carpal
  passage is the anatomical look-alike (scout analogy)
structure: A 45 mm diameter gripper base carrying one 9 g, 180 degree micro-servo
  (TS90A) with a custom 14 mm printed spool, plus an inner bore concentric with the
  outer diameter that houses a 5.5 mm outer-diameter endoscope. Three 8 pound-test
  fishing-line tendons run out to the fingers, converge at a single point, and join
  as one line wound on the spool.
function: It packs actuation, vision and tendon routing into a palm small enough to
  enter a blackberry canopy and isolate one berry in a cluster, while the concentric
  bore keeps a fixed transform between arm base and camera. One retraction command
  closes all three fingers evenly.
mechanism: Servo rotation takes up the joined line, so every tendon retracts by the
  same amount and the fingers load the fruit uniformly. Spool diameter sets how much
  line a given servo angle consumes, and 14 mm was chosen to span a wide open posture
  to a tight grasp. Fingers mount at 22 mm radius, outside the camera's 80 degree
  cone, so the ring can close without leaving the field of view.
bio_scale_mm:
- 17.0
- 31.0
print_scale_mm:
- 45.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 14 mm diameter tendon spool, custom 3D printed in PLA (process stated only as "3D
  printed") - Qiu et al. 2023 (arXiv 2302.03099)
actuation:
- servo
- tendon
parameters:
- name: base_diameter
  min: 45
  max: 45
  unit: mm
  note: set by fitting camera, sensor and servo together in the smallest canopy-safe
    palm
- name: spool_diameter
  min: 14
  max: 14
  unit: mm
  note: chosen for enough line take-up to go from wide open to tight grasp
- name: servo_travel
  min: 180
  max: 180
  unit: deg
  note: TS90A rotary micro-servo
- name: servo_mass
  min: 9
  max: 9
  unit: g
  note: micro-servo mass; the whole gripper is small-form-factor by requirement
- name: tendon_rated_load
  min: 8
  max: 8
  unit: lbf
  note: 8 lb fishing line, chosen for flexibility and abrasion resistance to improve
    fatigue life
- name: tendon_count_converging
  min: 3
  max: 3
  unit: count
  note: three finger tendons joined into one line at the spool
- name: sensor_bore_diameter
  min: 5.5
  max: 5.5
  unit: mm
  note: endoscope outer diameter, in a lumen concentric with the base
- name: finger_mount_radius
  min: 22
  max: 22
  unit: mm
  note: keeps the finger body clear of the sensor lumen and camera field
references:
- doi: null
  arxiv: '2302.03099'
  title: Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry
    Harvesting
  year: 2023
  resolved: true
tags:
- reach
- grasp
- capture
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: routing overlaps blk_converging_palmar_flexor_tendon_routing, blk_carpal_tunnel_shared_flexor_tendon_routing,
  blk_equal_displacement_tendon_coupling_slider and blk_non_stretch_branching_tendon_coupling;
  the spool overlaps blk_ratcheting_tensioning_spool, blk_clutch_spool_soft_synergy_drive
  and the plain spool actuator brick. New content for the class: a printed palm blank
  whose diameter is dictated by co-locating one micro-servo, one shared spool and
  a concentric sight/tendon bore, with the finger circle pushed to 22 mm so it stays
  out of the sensor cone. bio_scale_mm is the source-reported fruit the base must
  isolate (17-31 mm Rubus berry); print_scale_mm keeps the as-built 45 mm base and
  allows 60 mm for a cobot-scale bore. Doubt: convergence at one point gives equal
  displacement, not force proportioning, so an off-centre berry takes the whole load;
  a differential spool would be the improvement. PROCESS: only PLA parts are described
  as 3D printed, without naming the process.'
provenance:
  query: servo-driven soft gripper
  seed: v016
  source: arxiv
  worker: v016
  batch: 2
---

# One servo spool drives three tendons

Organism: No organism named in source; converging flexor bundles sharing one carpal passage is the anatomical look-alike (scout analogy).

Structure. A 45 mm diameter gripper base carrying one 9 g, 180 degree micro-servo (TS90A) with a custom 14 mm printed spool, plus an inner bore concentric with the outer diameter that houses a 5.5 mm outer-diameter endoscope. Three 8 pound-test fishing-line tendons run out to the fingers, converge at a single point, and join as one line wound on the spool.

Function. It packs actuation, vision and tendon routing into a palm small enough to enter a blackberry canopy and isolate one berry in a cluster, while the concentric bore keeps a fixed transform between arm base and camera. One retraction command closes all three fingers evenly.

Mechanism. Servo rotation takes up the joined line, so every tendon retracts by the same amount and the fingers load the fruit uniformly. Spool diameter sets how much line a given servo angle consumes, and 14 mm was chosen to span a wide open posture to a tight grasp. Fingers mount at 22 mm radius, outside the camera's 80 degree cone, so the ring can close without leaving the field of view.

Scale: organism 17 to 31 mm; proposed brick 45 to 60 mm.

Other print evidence (not FDM):
- 14 mm diameter tendon spool, custom 3D printed in PLA (process stated only as "3D printed") - Qiu et al. 2023 (arXiv 2302.03099)

References:
- Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry Harvesting (2023), arXiv:2302.03099

Notes. OVERLAP: routing overlaps blk_converging_palmar_flexor_tendon_routing, blk_carpal_tunnel_shared_flexor_tendon_routing, blk_equal_displacement_tendon_coupling_slider and blk_non_stretch_branching_tendon_coupling; the spool overlaps blk_ratcheting_tensioning_spool, blk_clutch_spool_soft_synergy_drive and the plain spool actuator brick. New content for the class: a printed palm blank whose diameter is dictated by co-locating one micro-servo, one shared spool and a concentric sight/tendon bore, with the finger circle pushed to 22 mm so it stays out of the sensor cone. bio_scale_mm is the source-reported fruit the base must isolate (17-31 mm Rubus berry); print_scale_mm keeps the as-built 45 mm base and allows 60 mm for a cobot-scale bore. Doubt: convergence at one point gives equal displacement, not force proportioning, so an off-centre berry takes the whole load; a differential spool would be the improvement. PROCESS: only PLA parts are described as 3D printed, without naming the process.
