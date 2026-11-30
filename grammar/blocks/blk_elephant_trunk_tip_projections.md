---
id: blk_elephant_trunk_tip_projections
name: Elephant trunk tip projections
organism: Loxodonta africana (African elephant)
structure: The trunk tip ends in two unequal finger-like projections, a larger dorsal
  and a smaller ventral one, with no joint between them and the jointless muscular
  cylinder behind and a ridge of muscle along the ventral side. The brick copies this
  as two opposing chamber actuators (6 chambers dorsal, 4 ventral) plus three 6-chamber
  proximal actuators for the ventral ridge, all inside an IWP triply-periodic-minimal-surface
  lattice.
function: Pinches, scoops and supports food, reaches around obstacles and strips leaves
  from a branch with one continuous limb that also senses contact while the eyes are
  blocked.
mechanism: Pressurising one projection's chamber string bends it toward the axis while
  the other stays passive, giving pinch and scoop at the tip; because the bladders
  are only half-embedded, the lattice anchor points limit strain and turn elongation
  into bending. The lateral compliance of the lattice lets the same tip bulge around
  cubes, spheres and stars from 12.5 to 25 mm while keeping several surfaces in contact,
  and the lattice's own struts host printed optical waveguides so touch and bending
  are read without a second material.
bio_scale_mm:
- 12.5
- 120.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Monolithic gripper body, embedded optical waveguides and bladder actuators printed
  in one continuous supportless pass from a single soft transparent resin (nominal
  50 micron resolution), Trunin 2025 (arXiv 2509.20510)
actuation:
- pneumatic
- passive
parameters:
- name: lattice cell size
  min: 12.5
  max: 12.5
  unit: mm
  note: chosen by iteration for printability with enough compliance; it also sets
    the smallest object that can be grasped without slipping
- name: strut thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: set equal to the waveguide thickness so struts can carry the sensors
- name: lattice void size
  min: 8
  max: 8
  unit: mm
  note: minimum graspable object size before it slips inside an air cell
- name: chambers per finger (series bladders)
  min: 4
  max: 6
  unit: count
  note: asymmetric dorsal 6 / ventral 4, mirroring the two unequal trunk-tip projections;
    three proximal ridge actuators of 6 chambers each
- name: chamber pressure
  min: -50
  max: 50
  unit: kPa
  note: bending range simulated and driven; negative values = suction side of the
    sweep
- name: homogenized lattice Young's modulus
  min: 0.012
  max: 1
  unit: MPa
  note: effective 12 kPa for the lattice envelope (linearized to 40 percent strain)
    vs 1 MPa bulk resin, i.e. two orders of magnitude of tuning available from cell
    geometry alone
- name: graspable object size range
  min: 12.5
  max: 120
  unit: mm
  note: conformed objects 12.5-25 mm; lifted a 120 mm x 30 mm cylinder at 264 g with
    a 132 g gripper (over twice its mass)
- name: waveguide well depth / width
  min: 0.65
  max: 1.0
  unit: mm
  note: printed surface pattern that amplifies bending loss; 0.5 mm was the minimum
    reliable print depth
references:
- doi: 10.1002/advs.202518878
  arxiv: '2509.20510'
  title: 'MELEGROS: Monolithic Elephant-inspired Gripper with Optical Sensors'
  year: 2025
  resolved: true
tags:
- capture
- grasp
- reach
- conform
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps log_spiral (octopus arm / elephant trunk, SpiRobs) and taper, both
  of which already claim the trunk as biology; this card is worth keeping as a separate
  reference with printed evidence and parameters - asymmetric dorsal/ventral chamber
  counts (6 vs 4) as the scoop/pinch morphological trick, TPMS cell size 12.5 mm /
  strut 1.5 mm / void 8 mm as printable template numbers, and a scooping-capable tip.
  Not a duplicate of the family, because log_spiral is a tendon continuum taper, not
  a lattice tip. bio_scale_mm is a surrogate: the source never dimensions the elephant''s
  trunk tip, so I gave the printed gripper''s functional span (12.5 mm cell to the
  120 mm cylinder it lifted) and say so here. print_scale_mm 80-150 mm = a finger
  or wrist-length segment for a cobot, where an FDM TPMS lattice at 12-15 mm cells
  and 1.5 mm struts in TPU stays printable self-supporting. Confidence discount: the
  authors state the design does not mimic muscle arrangement, the body is a single
  soft resin print (not FDM), and the co-printed optical waveguides have no filament
  equivalent, so a printed brick takes the morphology and lattice, not the monolithic
  sensing. No embedded instructions found.'
provenance:
  query: scooping gripper
  seed: s109
  source: arxiv
  worker: s109
  batch: 1
---

# Elephant trunk tip projections

Organism: Loxodonta africana (African elephant).

Structure. The trunk tip ends in two unequal finger-like projections, a larger dorsal and a smaller ventral one, with no joint between them and the jointless muscular cylinder behind and a ridge of muscle along the ventral side. The brick copies this as two opposing chamber actuators (6 chambers dorsal, 4 ventral) plus three 6-chamber proximal actuators for the ventral ridge, all inside an IWP triply-periodic-minimal-surface lattice.

Function. Pinches, scoops and supports food, reaches around obstacles and strips leaves from a branch with one continuous limb that also senses contact while the eyes are blocked.

Mechanism. Pressurising one projection's chamber string bends it toward the axis while the other stays passive, giving pinch and scoop at the tip; because the bladders are only half-embedded, the lattice anchor points limit strain and turn elongation into bending. The lateral compliance of the lattice lets the same tip bulge around cubes, spheres and stars from 12.5 to 25 mm while keeping several surfaces in contact, and the lattice's own struts host printed optical waveguides so touch and bending are read without a second material.

Scale: organism 12.5 to 120 mm; proposed brick 80 to 150 mm.

Other print evidence (not FDM):
- Monolithic gripper body, embedded optical waveguides and bladder actuators printed in one continuous supportless pass from a single soft transparent resin (nominal 50 micron resolution), Trunin 2025 (arXiv 2509.20510)

References:
- MELEGROS: Monolithic Elephant-inspired Gripper with Optical Sensors (2025), doi:10.1002/advs.202518878

Notes. Overlaps log_spiral (octopus arm / elephant trunk, SpiRobs) and taper, both of which already claim the trunk as biology; this card is worth keeping as a separate reference with printed evidence and parameters - asymmetric dorsal/ventral chamber counts (6 vs 4) as the scoop/pinch morphological trick, TPMS cell size 12.5 mm / strut 1.5 mm / void 8 mm as printable template numbers, and a scooping-capable tip. Not a duplicate of the family, because log_spiral is a tendon continuum taper, not a lattice tip. bio_scale_mm is a surrogate: the source never dimensions the elephant's trunk tip, so I gave the printed gripper's functional span (12.5 mm cell to the 120 mm cylinder it lifted) and say so here. print_scale_mm 80-150 mm = a finger or wrist-length segment for a cobot, where an FDM TPMS lattice at 12-15 mm cells and 1.5 mm struts in TPU stays printable self-supporting. Confidence discount: the authors state the design does not mimic muscle arrangement, the body is a single soft resin print (not FDM), and the co-printed optical waveguides have no filament equivalent, so a printed brick takes the morphology and lattice, not the monolithic sensing. No embedded instructions found.
