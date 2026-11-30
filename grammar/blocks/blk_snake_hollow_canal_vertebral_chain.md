---
id: blk_snake_hollow_canal_vertebral_chain
name: Snake hollow-canal vertebral chain
organism: Serpentes (snakes)
structure: 'A long chain of procoelous vertebrae, each with a ball-and-socket centrum,
  a dorsal neural arch that encloses the spinal cord in a continuous hollow canal,
  and lateral spines for muscle attachment. The notched-tube continuum wrist is the
  same design: one metal or polymer tube whose machined notches are the joints and
  whose bore is the canal.'
function: It lets a limbless body bend hard at a few joints at a time while still
  transmitting axial push and torsion, so a snake can drive itself into crevices and
  burrows only slightly wider than its body. The unbroken canal keeps the nerve cord
  and the blood supply working through the fully bent section.
mechanism: Bending localises in the compliant notch regions while the rest of the
  tube stays rigid, so a tendon pulled on the convex side closes notches there and
  opens them on the far side; the neutral-axis material path is never interrupted.
  Because the bore stays open, the same section can also carry a cable, a suction
  tube or a brush stem, which hinged-joint links with a solid rod cannot. Notches
  do not all deflect equally, so the section is not an arc of constant curvature and
  tendon force, capstan friction along the tendon and the material's nonlinear modulus
  have to be solved together.
bio_scale_mm:
- 1.5
- 25.0
print_scale_mm:
- 12.0
- 150.0
fdm_evidence: []
other_print_evidence:
- notched polyimide tube continuum joint with 3D-printed force-transmission blocks,
  printing process unstated, Gu 2026
actuation:
- tendon
- servo
- hydraulic
- passive
parameters:
- name: articulation_range_deg
  min: 145
  max: 178
  unit: deg
  note: cable-articulated notched Nitinol wrist with inner tube inside outer tube
    (Swarup 2022)
- name: actuation_cable_tension_N
  min: 9.6
  max: 12.4
  unit: N
  note: tension that produces 145-178 deg in that wrist; a printed TPU neck needs
    far less
- name: fatigue_life_cycles
  min: 700
  max: 1000
  unit: cycles
  note: fracture life at maximum articulation in the metal wrist; printed flexure
    must be re-measured
- name: outer_diameter_mm
  min: 2.14
  max: 2.14
  unit: mm
  note: smallest surgical notched tube in this seed (Gu 2026); below the FDM floor,
    so scale up
- name: bore_to_od_ratio
  min: 0.5
  max: 0.5
  unit: '-'
  note: 1.08 mm internal actuator inside a 2.14 mm notched tube; this open fraction
    is the snake-canal design target
- name: tip_position_error_pct_of_length
  min: 2.48
  max: 2.48
  unit: '%'
  note: 1.23 mm mean error on an about 50 mm notched continuum robot (Du 2025, derived
    length)
- name: print_neck_thickness_mm
  min: 1.2
  max: 4
  unit: mm
  note: 'my proposal, not a source value: notch neck for a 12-25 mm OD TPU chain'
- name: notch_columns_per_section
  min: 1
  max: 4
  unit: '-'
  note: one column per bend plane for a unidirectional wrist, two or four for bidirectional
    (Pacheco 2021 treats the unidirectional case)
references:
- doi: 10.3390/machines10060468
  arxiv: null
  title: Design and Modeling of a Bio-Inspired Compound Continuum Robot for Minimally
    Invasive Surgery
  year: 2022
  resolved: true
- doi: 10.1142/s2424905x21400043
  arxiv: null
  title: 'Beyond Constant Curvature: A New Mechanics Model for Unidirectional Notched-Tube
    Continuum Wrists'
  year: 2021
  resolved: true
- doi: 10.1109/tmrb.2022.3196837
  arxiv: null
  title: Design and Performance Evaluation of a Novel Compliant Wrist for Minimally
    Invasive Middle Ear Surgery
  year: 2022
  resolved: true
- doi: 10.1109/ismr69606.2026.11536507
  arxiv: null
  title: Design and Modeling of a Polymer-Based Hydraulic Continuum Robot for Minimally
    Invasive Surgery
  year: 2026
  resolved: true
- doi: 10.1109/tmech.2024.3441318
  arxiv: null
  title: A Sensor-Free Force Estimation Method for Notched Continuum Surgical Robot
  year: 2025
  resolved: true
tags:
- reach
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps vertebra (brittle-star ossicle) and intervertebral (boss-and-recess
  lock) on the link-chain idea, and flexure/dxl_wrist on the hinge, but adds what
  those cards do not carry: the OPEN central lumen as a first-class constraint (a
  bendy column you can still push a brush stem, cable or suction line through) and
  measured notched-tube numbers (articulation angle, cable tension, fatigue cycles,
  lumen/OD ratio). The 06 full text is explicit that hinged-joint continuum robots
  were built ''by imitating the bones of snakes'', which is the biological licence
  for this card. Weaknesses: bio_scale_mm is my own estimate for small-to-medium snakes
  because no source in this seed reports anatomy dimensions; print_scale_mm chosen
  from the wrist/segment envelope (12-25 mm OD, up to 150 mm long) rather than the
  2.14 mm surgical originals, which are below any FDM floor; the scaled invariants
  I kept are the bore/OD ratio and the total articulation angle. Confidence reflects
  that a TPU notch chain is easy to print but will not return like Nitinol, so a printed
  brick needs an elastic antagonist (return_strip) or a tendon pre-load.'
provenance:
  query: notched tube continuum wrist minimally invasive
  seed: s143
  source: s2
  worker: s143
  batch: 1
---

# Snake hollow-canal vertebral chain

Organism: Serpentes (snakes).

Structure. A long chain of procoelous vertebrae, each with a ball-and-socket centrum, a dorsal neural arch that encloses the spinal cord in a continuous hollow canal, and lateral spines for muscle attachment. The notched-tube continuum wrist is the same design: one metal or polymer tube whose machined notches are the joints and whose bore is the canal.

Function. It lets a limbless body bend hard at a few joints at a time while still transmitting axial push and torsion, so a snake can drive itself into crevices and burrows only slightly wider than its body. The unbroken canal keeps the nerve cord and the blood supply working through the fully bent section.

Mechanism. Bending localises in the compliant notch regions while the rest of the tube stays rigid, so a tendon pulled on the convex side closes notches there and opens them on the far side; the neutral-axis material path is never interrupted. Because the bore stays open, the same section can also carry a cable, a suction tube or a brush stem, which hinged-joint links with a solid rod cannot. Notches do not all deflect equally, so the section is not an arc of constant curvature and tendon force, capstan friction along the tendon and the material's nonlinear modulus have to be solved together.

Scale: organism 1.5 to 25 mm; proposed brick 12 to 150 mm.

Other print evidence (not FDM):
- notched polyimide tube continuum joint with 3D-printed force-transmission blocks, printing process unstated, Gu 2026

References:
- Design and Modeling of a Bio-Inspired Compound Continuum Robot for Minimally Invasive Surgery (2022), doi:10.3390/machines10060468
- Beyond Constant Curvature: A New Mechanics Model for Unidirectional Notched-Tube Continuum Wrists (2021), doi:10.1142/s2424905x21400043
- Design and Performance Evaluation of a Novel Compliant Wrist for Minimally Invasive Middle Ear Surgery (2022), doi:10.1109/tmrb.2022.3196837
- Design and Modeling of a Polymer-Based Hydraulic Continuum Robot for Minimally Invasive Surgery (2026), doi:10.1109/ismr69606.2026.11536507
- A Sensor-Free Force Estimation Method for Notched Continuum Surgical Robot (2025), doi:10.1109/tmech.2024.3441318

Notes. Overlaps vertebra (brittle-star ossicle) and intervertebral (boss-and-recess lock) on the link-chain idea, and flexure/dxl_wrist on the hinge, but adds what those cards do not carry: the OPEN central lumen as a first-class constraint (a bendy column you can still push a brush stem, cable or suction line through) and measured notched-tube numbers (articulation angle, cable tension, fatigue cycles, lumen/OD ratio). The 06 full text is explicit that hinged-joint continuum robots were built 'by imitating the bones of snakes', which is the biological licence for this card. Weaknesses: bio_scale_mm is my own estimate for small-to-medium snakes because no source in this seed reports anatomy dimensions; print_scale_mm chosen from the wrist/segment envelope (12-25 mm OD, up to 150 mm long) rather than the 2.14 mm surgical originals, which are below any FDM floor; the scaled invariants I kept are the bore/OD ratio and the total articulation angle. Confidence reflects that a TPU notch chain is easy to print but will not return like Nitinol, so a printed brick needs an elastic antagonist (return_strip) or a tendon pre-load.
