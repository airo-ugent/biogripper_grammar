---
id: blk_octopus_helical_muscle_tunic
name: Octopus helical muscle tunic
organism: Octopoda (octopus arm, muscular hydrostat)
structure: 'The arm has no skeleton: a constant-volume mass of longitudinal muscle
  is sheathed by crossed sheets of transverse and helical muscle fibres, with the
  skin as a tension layer. A printed analogue is a short tube of elastomer reinforced
  by a mesh of fine cords wound at a fixed angle, with air let in through a buried
  1 mm tube.'
function: The animal holds or changes arm stiffness without shortening the arm, so
  it can push into a burrow or hold a load while its diameter and length stay put.
mechanism: 'At the inextensional (ideal) winding angle the reinforcement cannot lengthen,
  so pressurising the core raises wall tension and hardness while contraction is nil:
  the device''s own equation and FEM put that angle at 54.7 degrees, and it was measured
  as near-zero contraction. On a finger this swaps the contact patch and surface friction
  without moving anything - their pad contact area fell from 684 to 302 mm2 as pressure
  went from 0 to 0.15 MPa.'
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- 'Nagase et al. 2011: stiffness-change device cast from room-temperature-vulcanised
  silicone in moulds whose spiral-convex core sets the 54.7 deg fibre groove (mould
  process not stated), 16 Kevlar cords of 104 um, 1.5 mm wall, 20 mm outer diameter
  x 50 mm; ABS-resin finger frame, process not stated'
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: fibre_angle_deg
  min: 40.0
  max: 70.0
  unit: deg
  note: winding angle theta0; 54.7 deg gives zero contraction so pressure changes
    stiffness only (their eq.10 and FEM at 40, 45, 50, 54.7, 60, 65, 70 deg)
- name: wall_thickness_mm
  min: 1.5
  max: 1.5
  unit: mm
  note: silicone wall of the sleeve
- name: outer_dia_mm
  min: 20.0
  max: 20.0
  unit: mm
  note: device outer diameter, initial state
- name: segment_length_mm
  min: 50.0
  max: 50.0
  unit: mm
  note: one stiffness-change segment; their finger is human-finger sized
- name: fibre_count
  min: 16.0
  max: 16.0
  unit: null
  note: cords in the mesh laid into the mould groove
- name: fibre_dia_um
  min: 104.0
  max: 104.0
  unit: um
  note: Kevlar cord diameter
- name: supply_pressure_MPa
  min: 0.1
  max: 0.2
  unit: MPa
  note: 0.1-0.2 MPa in hand tests; 0.2 MPa in FEM because of error at higher pressure
- name: contact_area_mm2
  min: 302.0
  max: 684.0
  unit: mm^2
  note: finger contact patch at 0.15 MPa vs 0 MPa (human hand 721 mm2); the knob that
    trades patch size against pressure for wiping
references:
- doi: 10.1088/0964-1726/20/10/105015
  arxiv: null
  title: Design of a variable-stiffness robotic hand using pneumatic soft rubber actuators
  year: 2011
  resolved: true
tags:
- stiffen
- conform
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Adds the one thing the other stiffness bricks lack: hardness changes with
  no motion, which is what a wiping or scraping pad needs (soft at touchdown, hard
  mid-stroke). Overlaps: pad_plain and pad_pocket could take this sleeve as a tunable
  backing; log_spiral is the same animal''s taper geometry, this is its muscle sheath,
  so the two are complementary. Abstraction warning: Nagase et al. 2011 never names
  an organism and credits the McKibben artificial muscle; the octopus muscular-hydrostat
  mapping and the bio scale are mine, not the source''s. The only build evidence is
  silicone cast in moulds, so an FDM version must carry the 54.7 deg reinforcement
  itself (printed helical ribs or lay-in thread); a plain TPU sleeve will simply shorten
  when pressurised, which is why confidence is only 0.5.'
provenance:
  query: variable stiffness mechanism tendon-driven soft robot
  seed: s043
  source: s2
  worker: s043
  batch: 1
---

# Octopus helical muscle tunic

Organism: Octopoda (octopus arm, muscular hydrostat).

Structure. The arm has no skeleton: a constant-volume mass of longitudinal muscle is sheathed by crossed sheets of transverse and helical muscle fibres, with the skin as a tension layer. A printed analogue is a short tube of elastomer reinforced by a mesh of fine cords wound at a fixed angle, with air let in through a buried 1 mm tube.

Function. The animal holds or changes arm stiffness without shortening the arm, so it can push into a burrow or hold a load while its diameter and length stay put.

Mechanism. At the inextensional (ideal) winding angle the reinforcement cannot lengthen, so pressurising the core raises wall tension and hardness while contraction is nil: the device's own equation and FEM put that angle at 54.7 degrees, and it was measured as near-zero contraction. On a finger this swaps the contact patch and surface friction without moving anything - their pad contact area fell from 684 to 302 mm2 as pressure went from 0 to 0.15 MPa.

Scale: organism 10 to 100 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Nagase et al. 2011: stiffness-change device cast from room-temperature-vulcanised silicone in moulds whose spiral-convex core sets the 54.7 deg fibre groove (mould process not stated), 16 Kevlar cords of 104 um, 1.5 mm wall, 20 mm outer diameter x 50 mm; ABS-resin finger frame, process not stated

References:
- Design of a variable-stiffness robotic hand using pneumatic soft rubber actuators (2011), doi:10.1088/0964-1726/20/10/105015

Notes. Adds the one thing the other stiffness bricks lack: hardness changes with no motion, which is what a wiping or scraping pad needs (soft at touchdown, hard mid-stroke). Overlaps: pad_plain and pad_pocket could take this sleeve as a tunable backing; log_spiral is the same animal's taper geometry, this is its muscle sheath, so the two are complementary. Abstraction warning: Nagase et al. 2011 never names an organism and credits the McKibben artificial muscle; the octopus muscular-hydrostat mapping and the bio scale are mine, not the source's. The only build evidence is silicone cast in moulds, so an FDM version must carry the 54.7 deg reinforcement itself (printed helical ribs or lay-in thread); a plain TPU sleeve will simply shorten when pressurised, which is why confidence is only 0.5.
