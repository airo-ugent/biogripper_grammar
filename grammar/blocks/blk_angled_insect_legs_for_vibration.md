---
id: blk_angled_insect_legs_for_vibration
name: Angled insect legs for vibration traction
organism: Insecta (hexapod walking legs, no species named in the source), inclined
  legs and their tarsal contact points
structure: Rigid 3D-printed legs carried under a body shaken by two parallel piezoelectric
  bimorph plates, set at an angle to the vibration axis so the legs, not the plates,
  touch the ground. A differential pair of bimorphs with calibrated drive signals
  replaces any joint motor.
function: Turns high-frequency out-of-plane shaking into a one-way slide, so a 7.4
  g insect-scale robot travels forwards or backwards and turns on glass with no articulation
  at all, and can run about 6.7 h untethered.
mechanism: An inclined compliant leg slips in one direction and digs in the other,
  so each vibration cycle nets a step; the direction is chosen by which of the two
  flexural modes is excited, near 70 kHz for one way and near 100 kHz for the other.
  Two modes on the same legs therefore give bidirectional drive, and differential
  excitation of the two bimorphs steers.
bio_scale_mm:
- 5.0
- 29.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Insect-scale robot legs, described only as 3D printed with no process or material
  given in the abstract, Ramírez-Palma 2024
actuation:
- other
- passive
parameters:
- name: leg_inclination_deg
  min: null
  max: null
  unit: deg
  note: inclination to the vibration axis is what sets traction direction; no value
    in the abstract
- name: body_footprint_mm
  min: 17
  max: 29
  unit: mm
  note: assembled robot 29 x 17 x 18 mm
- name: robot_mass_g
  min: 7.4
  max: 7.4
  unit: g
  note: fully assembled, battery and microcontroller included
- name: bimorph_mode_freq_kHz
  min: 70
  max: 100
  unit: kHz
  note: two flexural modes; each drives the opposite travel direction
- name: piezo_plate_size_mm
  min: 0.6
  max: 15
  unit: mm
  note: ceramic plates 15 x 1.5 x 0.6 mm, 0.1 g each, optimised electrode layout
- name: speed_mm_s
  min: 0
  max: 70
  unit: mm/s
  note: maximum on a glass surface
- name: turn_rate_deg_s
  min: 0
  max: 190
  unit: deg/s
  note: differential drive of the two parallel bimorphs
- name: power_mW
  min: 50
  max: 50
  unit: mW
  note: consumption; cost of transport 10, estimated 6.7 h continuous operation
references:
- doi: 10.3390/robotics13090135
  arxiv: null
  title: Vibration Propulsion in Untethered Insect-Scale Robots with Piezoelectric
    Bimorphs and 3D-Printed Legs
  year: 2024
  resolved: true
- doi: 10.3897/nhcm.2.154351
  arxiv: null
  title: 'Insect insights: case studies using 3D-printed specimen models as a tool
    for accessibility, education and outreach in a Natural History Museum'
  year: 2025
  resolved: true
tags:
- wipe
- reach
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Overlaps `pad_scales` (snake ventral scales, anisotropic friction) and `pad_tread`
  (layer-ridge directional friction face): the new element is that directionality
  is switched by exciting one of two resonant modes of the same printed legs rather
  than by changing surface relief, which is a control trick a vibrating wiping head
  could copy. Weaknesses to weigh before templating: only the abstract was available
  (no full text), so leg geometry, inclination, print process and filament are unverified,
  and the drive is ultrasonic piezoelectric, outside the tendon/servo/pneumatic set
  this gripper uses. bio_scale_mm [5, 29] is the printed robot''s body and leg envelope,
  the only size the source reports for the insect-inspired unit; no insect specimen
  was measured. I cite the museum paper here because it carries a directly relevant
  fabrication caution from its own FDM/SLA comparison: FDM struggles with thin structures
  like insect legs, which break or print poorly, so an insect-leg brick face is better
  built with thicker roots (cf. pad_bristle''s existing thin-wall PLA findings). That
  paper printed whole scanned specimens on an Elegoo Saturn 1 in water-washable resin
  at 300% or more scale, giving 5-8 cm replicas, 80% thin support density, base exposure
  30 s and exposure 2.5 s, 30 specimens in 3.5 h; it contains no animal mechanism
  of its own, so it is not carded separately.'
provenance:
  query: 3D printed insect claw
  seed: c022
  source: s2
  worker: c022
  batch: 4
---

# Angled insect legs for vibration traction

Organism: Insecta (hexapod walking legs, no species named in the source), inclined legs and their tarsal contact points.

Structure. Rigid 3D-printed legs carried under a body shaken by two parallel piezoelectric bimorph plates, set at an angle to the vibration axis so the legs, not the plates, touch the ground. A differential pair of bimorphs with calibrated drive signals replaces any joint motor.

Function. Turns high-frequency out-of-plane shaking into a one-way slide, so a 7.4 g insect-scale robot travels forwards or backwards and turns on glass with no articulation at all, and can run about 6.7 h untethered.

Mechanism. An inclined compliant leg slips in one direction and digs in the other, so each vibration cycle nets a step; the direction is chosen by which of the two flexural modes is excited, near 70 kHz for one way and near 100 kHz for the other. Two modes on the same legs therefore give bidirectional drive, and differential excitation of the two bimorphs steers.

Scale: organism 5 to 29 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Insect-scale robot legs, described only as 3D printed with no process or material given in the abstract, Ramírez-Palma 2024

References:
- Vibration Propulsion in Untethered Insect-Scale Robots with Piezoelectric Bimorphs and 3D-Printed Legs (2024), doi:10.3390/robotics13090135
- Insect insights: case studies using 3D-printed specimen models as a tool for accessibility, education and outreach in a Natural History Museum (2025), doi:10.3897/nhcm.2.154351

Notes. Overlaps `pad_scales` (snake ventral scales, anisotropic friction) and `pad_tread` (layer-ridge directional friction face): the new element is that directionality is switched by exciting one of two resonant modes of the same printed legs rather than by changing surface relief, which is a control trick a vibrating wiping head could copy. Weaknesses to weigh before templating: only the abstract was available (no full text), so leg geometry, inclination, print process and filament are unverified, and the drive is ultrasonic piezoelectric, outside the tendon/servo/pneumatic set this gripper uses. bio_scale_mm [5, 29] is the printed robot's body and leg envelope, the only size the source reports for the insect-inspired unit; no insect specimen was measured. I cite the museum paper here because it carries a directly relevant fabrication caution from its own FDM/SLA comparison: FDM struggles with thin structures like insect legs, which break or print poorly, so an insect-leg brick face is better built with thicker roots (cf. pad_bristle's existing thin-wall PLA findings). That paper printed whole scanned specimens on an Elegoo Saturn 1 in water-washable resin at 300% or more scale, giving 5-8 cm replicas, 80% thin support density, base exposure 30 s and exposure 2.5 s, 30 specimens in 3.5 h; it contains no animal mechanism of its own, so it is not carded separately.
