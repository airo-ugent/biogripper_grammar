---
id: blk_open_lattice_tendon_self_routing
name: Open-lattice tendon self-routing
organism: Loxodonta africana (African elephant) trunk, rebuilt as a filled lattice
structure: A trunk-shaped shell packed with a triply periodic minimal-surface lattice
  - 25 mm unit cells and 2 mm struts measured at mid-length - printed as one compliant
  body with solid 8 mm plates at its extremes. Six Kevlar tendons sleeved in silicone
  lie loose inside the open cells, the oblique ones on the ventral side and the longitudinal
  ones dorsally, symmetric about the sagittal plane, with no printed channel or guide
  around them.
function: In the animal, dozens of thousands of fascicles are grouped into a handful
  of longitudinal, transverse, radial and deep/superficial oblique bands, and the
  relative orientation of those few groups is enough to produce out-of-plane bending;
  the robot borrows the layout and achieves elephant-like reach plus whole-body grasping
  of differently shaped objects from only six motors.
mechanism: Pulling a ventral oblique tendon bends and twists at once, so non-planar
  reach is bought from tendon placement rather than from extra actuators. The lattice
  holds the silicone sleeves near their nominal path by contact alone, and the structure's
  inherent damping swallows the energy released when a tendon slips, so routing friction
  barely changes the achieved pose. A pre-compression of about 7 percent of the body
  length at rest takes up tendon slack and is what makes left and right behave as
  a pair.
bio_scale_mm:
- 130.0
- 1700.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence:
- tapered TPMS-lattice continuum body with six tendons laid through the cells without
  any printed channel, Kevlar fibre in silicone tubing, body printed in Elastic DL160A
  elastomeric resin on a vat-photopolymerisation printer (LC Magna, 510 x 280 x 350
  mm build), Naselli/Nardin/Joe et al. 2026 (arXiv 2607.07622)
actuation:
- tendon
- passive
parameters:
- name: lattice unit cell size
  min: 8
  max: 25
  unit: mm
  note: source 25 mm; 8 mm is my scaled-brick lower bound so a 40-150 mm brick still
    holds several cells
- name: strut diameter
  min: 2
  max: 2
  unit: mm
  note: measured at the strut midpoint in the source
- name: relative volume of lattice
  min: 11
  max: 11
  unit: '%'
  note: 0.0013 m^3 of material in a 0.0116 m^3 bounding trunk; mass fell from a would-be
    12 kg to 1.36 kg
- name: apparent compressive modulus
  min: 6
  max: 6
  unit: kPa
  note: homogenised lattice; the biological trunk's apparent modulus is estimated
    at 938 kPa, so this lattice is far softer than the animal
- name: apparent tensile modulus
  min: 25
  max: 25
  unit: kPa
  note: compression and tension differ by about 4x, i.e. the lattice is mechanically
    asymmetric in extension
- name: tendon count
  min: 6
  max: 6
  unit: count
  note: left/right pairs of superficial oblique, deep oblique and longitudinal routes,
    mimicking groups that exceed 50 percent of trunk volume
- name: resting pre-compression
  min: 7
  max: 7
  unit: '% of length'
  note: sets left/right symmetry and removes tendon slack
references:
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
tags:
- reach
- wrap
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the body itself repeats blk_elephant_trunk_tapered_tpms_lattice_body
  (same paper), and the muscle-group layout repeats blk_elephant_trunk_cross_hatched_muscle
  and the ''route'' brick; what I add is the brick-relevant claim that tendons need
  no channel - the lattice cells are the routing, and structural damping makes the
  resulting friction harmless - plus the concrete cell/strut/relative-density numbers.
  No FDM entry: the print is elastomeric resin by vat photopolymerisation, not filament.
  My FDM confidence rests on bulk TPU being 1-10 MPa (the source''s own range for
  soft materials) versus the 6-25 kPa apparent modulus of this lattice, so an FDM
  brick must recover the softness by shrinking relative density, not by copying the
  11 percent volume fraction at a coarser strut. Size caveat: the source part is 850
  mm, an order of magnitude above a gripper brick, and it explicitly notes prior lattice
  trunk work only reached about 30 cm (module arm) and about 20 cm (small-scale biomimetic
  actuator placement).'
provenance:
  query: tapered continuum robot
  seed: c003
  source: arxiv
  worker: c003
  batch: 2
---

# Open-lattice tendon self-routing

Organism: Loxodonta africana (African elephant) trunk, rebuilt as a filled lattice.

Structure. A trunk-shaped shell packed with a triply periodic minimal-surface lattice - 25 mm unit cells and 2 mm struts measured at mid-length - printed as one compliant body with solid 8 mm plates at its extremes. Six Kevlar tendons sleeved in silicone lie loose inside the open cells, the oblique ones on the ventral side and the longitudinal ones dorsally, symmetric about the sagittal plane, with no printed channel or guide around them.

Function. In the animal, dozens of thousands of fascicles are grouped into a handful of longitudinal, transverse, radial and deep/superficial oblique bands, and the relative orientation of those few groups is enough to produce out-of-plane bending; the robot borrows the layout and achieves elephant-like reach plus whole-body grasping of differently shaped objects from only six motors.

Mechanism. Pulling a ventral oblique tendon bends and twists at once, so non-planar reach is bought from tendon placement rather than from extra actuators. The lattice holds the silicone sleeves near their nominal path by contact alone, and the structure's inherent damping swallows the energy released when a tendon slips, so routing friction barely changes the achieved pose. A pre-compression of about 7 percent of the body length at rest takes up tendon slack and is what makes left and right behave as a pair.

Scale: organism 130 to 1700 mm; proposed brick 40 to 150 mm.

Other print evidence (not FDM):
- tapered TPMS-lattice continuum body with six tendons laid through the cells without any printed channel, Kevlar fibre in silicone tubing, body printed in Elastic DL160A elastomeric resin on a vat-photopolymerisation printer (LC Magna, 510 x 280 x 350 mm build), Naselli/Nardin/Joe et al. 2026 (arXiv 2607.07622)

References:
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622

Notes. Overlap: the body itself repeats blk_elephant_trunk_tapered_tpms_lattice_body (same paper), and the muscle-group layout repeats blk_elephant_trunk_cross_hatched_muscle and the 'route' brick; what I add is the brick-relevant claim that tendons need no channel - the lattice cells are the routing, and structural damping makes the resulting friction harmless - plus the concrete cell/strut/relative-density numbers. No FDM entry: the print is elastomeric resin by vat photopolymerisation, not filament. My FDM confidence rests on bulk TPU being 1-10 MPa (the source's own range for soft materials) versus the 6-25 kPa apparent modulus of this lattice, so an FDM brick must recover the softness by shrinking relative density, not by copying the 11 percent volume fraction at a coarser strut. Size caveat: the source part is 850 mm, an order of magnitude above a gripper brick, and it explicitly notes prior lattice trunk work only reached about 30 cm (module arm) and about 20 cm (small-scale biomimetic actuator placement).
