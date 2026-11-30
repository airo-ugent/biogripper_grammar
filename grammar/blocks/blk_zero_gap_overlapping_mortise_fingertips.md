---
id: blk_zero_gap_overlapping_mortise_fingertips
name: Zero-gap overlapping mortise fingertips
organism: none (mortise-and-tenon joint geometry used by the source for two flat wedge
  fingertips; no biological mechanism)
structure: Two flat, sharp wedge-shaped fingertips carried on torsional springs at
  the ends of underactuated fingers, each inner face fitted with a cast elastomer
  pad. The mating faces are shaped as mortise and tenon so that, closed, the two tips
  slide past each other and cross the centreline with essentially zero residual gap.
function: 'No organism: it pinches thin and flat surgical instruments off a tray and
  holds them for handover, grasping 10 of 12 tools autonomously with a camera in the
  loop, and it copes with table shocks and collisions without bending the tool.'
mechanism: A motor-driven trapezoidal lead screw (2 mm pitch) pushes a four-bar linkage,
  which is self-holding, so the jaw position is maintained without a holding torque.
  Compression springs let each finger flatten onto the surface first, then the torsional-spring
  fingertips rotate so the pads squeeze the thin object; because the wedges cross
  the axis, the grip is a geometric interlock that the object cannot slip out of sideways,
  while the pads supply the contact area.
bio_scale_mm:
- 8.3
- 19.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Fingertips, fingers, base linkage, chassis and sensor/arm connectors printed on
  a 3D Systems ProJet HD 3000 in acrylic resin VisiJet M3 Crystal (E = 1.463 GPa),
  Kim 2022
- Soft fingertip pads cast from Dragon Skin 20 elastomer into a 3D-printed mould by
  replica moulding, Kim 2022
actuation:
- servo
- passive
- host_jaw
parameters:
- name: fingertip_overlap_mm
  min: 0
  max: null
  unit: mm
  note: design target is zero gap with the tips crossing the centreline; the overlap
    length is not tabulated in the excerpt
- name: gripper_opening_angle_deg
  min: 90
  max: 124.4
  unit: deg
  note: closed and open angles of the assembled prototype
- name: finger_spring_stiffness
  min: 1.5
  max: 1.5
  unit: N/mm
  note: compression spring, free length 19 mm, coil 5.5 mm, wire 0.59 mm
- name: tip_torsional_spring_torque
  min: 35
  max: 35
  unit: N.mm
  note: torsional spring, free length 8.3 mm, coil 5 mm, wire 0.88 mm
- name: leadscrew_pitch_mm
  min: 2
  max: 2
  unit: mm
  note: trapezoidal rolled C45 steel screw, 10 mm diameter; pitch small enough to
    be non-back-drivable, i.e. self-locking
- name: pad_elongation_at_break
  min: 620
  max: 620
  unit: '%'
  note: Dragon Skin 20 pad, tensile stress 3.8 MPa
- name: rigid_body_modulus_GPa
  min: 1.463
  max: 1.463
  unit: GPa
  note: printed acrylic resin of fingers and fingertips
- name: grasp_speed_mm_s
  min: 3.21
  max: 3.21
  unit: mm/s
  note: autonomous grasping speed; 15.81 s per grasp, prototype mass 298.73 g
references:
- doi: 10.1007/s11012-022-01594-6
  arxiv: null
  title: 'SurgGrip: a compliant 3D printed gripper for vision-based grasping of surgical
    thin instruments'
  year: 2022
  resolved: true
tags:
- grasp
- lock
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: the wedge overlap with zero gap is a geometric interlock in the same
  family as blk_brittle_star_lock / the intervertebral brick (boss-and-recess), but
  planar and laterally non-slip, so it is a fingertip lock rather than a joint lock;
  the pad-on-rigid-core stack overlaps pad_plain and pad_pocket, and the printed-resin-with-cast-elastomer-pad
  hybrid is the recipe worth stealing for our pad bricks. Value added: (a) a hybrid
  print recipe where the stiff wedge is printed and the soft pad is cast into a printed
  mould, and (b) a self-locking drive route (fine-pitch lead screw plus springs) that
  holds thin tools without continuous torque. bio_scale_mm [8.3,19] is not a biological
  size - the source names no organism; it is the reported free length of the two compliant
  steel elements, the only component-scale numbers available, so treat it as the compliant-element
  scale. print_scale_mm [25,60] is my proposal for one pad-bearing fingertip brick
  on a cobot gripper, derived from the source''s whole-gripper scale (299 g on a UR5)
  rather than from a stated tip dimension. FDM GAP: the paper''s own print is PolyJet
  resin and the pad is moulded silicone, both far off our materials list; a PETG wedge
  with a TPU pad shell is printable, but no filament is soft enough to match Dragon
  Skin 20, so the printed substitute will be less conformable and the pad may have
  to stay cast. Reported maximum held load appears as 606.73 gs in the abstract, which
  I read as grams-equivalent and did not resolve in the text I have.'
provenance:
  query: bistable compliant mechanism gripper 3D printed
  seed: s030
  source: s2
  worker: s030
  batch: 1
---

# Zero-gap overlapping mortise fingertips

Organism: none (mortise-and-tenon joint geometry used by the source for two flat wedge fingertips; no biological mechanism).

Structure. Two flat, sharp wedge-shaped fingertips carried on torsional springs at the ends of underactuated fingers, each inner face fitted with a cast elastomer pad. The mating faces are shaped as mortise and tenon so that, closed, the two tips slide past each other and cross the centreline with essentially zero residual gap.

Function. No organism: it pinches thin and flat surgical instruments off a tray and holds them for handover, grasping 10 of 12 tools autonomously with a camera in the loop, and it copes with table shocks and collisions without bending the tool.

Mechanism. A motor-driven trapezoidal lead screw (2 mm pitch) pushes a four-bar linkage, which is self-holding, so the jaw position is maintained without a holding torque. Compression springs let each finger flatten onto the surface first, then the torsional-spring fingertips rotate so the pads squeeze the thin object; because the wedges cross the axis, the grip is a geometric interlock that the object cannot slip out of sideways, while the pads supply the contact area.

Scale: organism 8.3 to 19 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Fingertips, fingers, base linkage, chassis and sensor/arm connectors printed on a 3D Systems ProJet HD 3000 in acrylic resin VisiJet M3 Crystal (E = 1.463 GPa), Kim 2022
- Soft fingertip pads cast from Dragon Skin 20 elastomer into a 3D-printed mould by replica moulding, Kim 2022

References:
- SurgGrip: a compliant 3D printed gripper for vision-based grasping of surgical thin instruments (2022), doi:10.1007/s11012-022-01594-6

Notes. OVERLAP: the wedge overlap with zero gap is a geometric interlock in the same family as blk_brittle_star_lock / the intervertebral brick (boss-and-recess), but planar and laterally non-slip, so it is a fingertip lock rather than a joint lock; the pad-on-rigid-core stack overlaps pad_plain and pad_pocket, and the printed-resin-with-cast-elastomer-pad hybrid is the recipe worth stealing for our pad bricks. Value added: (a) a hybrid print recipe where the stiff wedge is printed and the soft pad is cast into a printed mould, and (b) a self-locking drive route (fine-pitch lead screw plus springs) that holds thin tools without continuous torque. bio_scale_mm [8.3,19] is not a biological size - the source names no organism; it is the reported free length of the two compliant steel elements, the only component-scale numbers available, so treat it as the compliant-element scale. print_scale_mm [25,60] is my proposal for one pad-bearing fingertip brick on a cobot gripper, derived from the source's whole-gripper scale (299 g on a UR5) rather than from a stated tip dimension. FDM GAP: the paper's own print is PolyJet resin and the pad is moulded silicone, both far off our materials list; a PETG wedge with a TPU pad shell is printable, but no filament is soft enough to match Dragon Skin 20, so the printed substitute will be less conformable and the pad may have to stay cast. Reported maximum held load appears as 606.73 gs in the abstract, which I read as grams-equivalent and did not resolve in the text I have.
