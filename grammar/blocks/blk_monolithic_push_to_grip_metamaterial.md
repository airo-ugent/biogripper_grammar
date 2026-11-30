---
id: blk_monolithic_push_to_grip_metamaterial
name: Monolithic push-to-grip metamaterial actuator
organism: none (machine-optimised single-piece lattice actuator, scored against a
  human pair of pliers as reference)
structure: A single printed block of a triangular or amorphous beam lattice, typically
  a few hundred bonds (172 to 885 in the study), from which the optimiser keeps or
  deletes members so a pair of input nodes and a pair of output nodes are linked by
  a load path with no joints, pins or assembly.
function: Press one face and the opposite face moves in a chosen direction, or two
  jaws close symmetrically on an object. For this library it turns the host jaw's
  simple closing stroke into a routed motion, such as a lateral advance for a scraper
  lip or a symmetric grip on a cleaning head, inside one printed part.
mechanism: 'Efficiency is raised by Monte Carlo removal and reinsertion of beams against
  a discrete-element model, so the surviving network deforms collectively rather than
  hinging at a few pivots, and the stress maps show broad internal stress in machine
  designs against concentrated pivot stress in human ones. The response is nonlinear
  by design: at small input displacement the amorphous lattice is compression-dominated
  and beats the triangular one, then local buckling switches it to bending-dominated
  so a small push yields a large output displacement. Under force input the output
  saturates at high load stiffness, and above the tested input force the machine design
  loses efficiency to buckling.'
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- single-piece optimised orthogonal and anti-parallel actuators, shown as 3D printed
  realisations beside the simulations, filament and process not named in the accessible
  text, Bonfanti 2020
actuation:
- host_jaw
- servo
- passive
parameters:
- name: bonds_Nb
  min: 172
  max: 885
  unit: count
  note: six lattice sizes; optimisation time scales as Nb to the 2.97 and structures
    near 700 bonds were found in under about a day
- name: printed_footprint_mm
  min: 25
  max: 60
  unit: mm
  note: axis extents in millimetres of the printed realisations in Figs. 1-3, read
    off the figure axes rather than quoted in the body text
- name: input_displacement_pct
  min: 1
  max: 100
  unit: '%'
  note: the protocol fixes input at 1 percent of the lattice side; larger inputs probe
    the buckling nonlinearity
- name: force_efficiency_pct
  min: 22
  max: 50
  unit: '%'
  note: human-designed pliers 22 percent against machine-generated 50 percent at kext
    10 and Fext 0.01, i.e. more than double the reference
- name: output_spring_stiffness_kext
  min: 0.01
  max: 10
  unit: normalised
  note: gauge springs placed in contact with the gripping nodes; efficiency saturates
    at large kext for a given input force
- name: input_force_Fext
  min: 0.0001
  max: 0.01
  unit: normalised
  note: flat for the human pliers over this range, slightly rising for the machine
    design, then falling above 0.01 as struts buckle
- name: displacement_efficiency
  min: null
  max: null
  unit: '%'
  note: stated only as able to approach and exceed the human-designed value; no single
    number, so do not template to a target from this source
- name: input_output_geometry
  min: null
  max: null
  unit: '-'
  note: two protocols, orthogonal input-to-output and anti-parallel handles closing
    an anti-parallel jaw; the second is the gripping case
references:
- doi: 10.1038/s41467-020-17947-2
  arxiv: null
  title: Automatic design of mechanical metamaterial actuators
  year: 2020
  resolved: true
- doi: 10.1080/17452759.2023.2224300
  arxiv: null
  title: 'Fused Filament Fabrication of cellular, lattice and porous mechanical metamaterials:
    a review'
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- lock
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'bio_scale_mm carries the printed device size because the organism is none:
  the optimised realisations are drawn on millimetre axes spanning roughly 25 to 60
  mm, so a 30-70 mm brick is the same class of part and needs no rescaling. NO FDM
  CLAIM: the accessible text says 3D printing and 3D printed realisations without
  naming a process or filament, so the print sits in other_print_evidence. The 2023
  FFF review is attached only as evidence that cellular lattices of hundreds of struts
  are routinely made by fused filament and that topology governs their effective properties;
  it is not a mechanism source. The gripping case is simulated, not printed and measured,
  so 22 versus 50 percent is a model result and the printed parts are the displacement
  actuators. No snap force, snap time or energy barrier appears in this source, which
  is why it is carded under motion routing rather than under the snap-ribbon measurement
  target. OVERLAP: no existing brick routes jaw motion inside one printed body; the
  closest are coupler and dxl_joint, both of which need assembly and a servo, so this
  is a new option and not a restatement. Doubt: an optimised lattice is an opaque
  geometry, so print orientation rather than the CAD will decide which struts survive
  and therefore the input-output direction.'
provenance:
  query: multistable mechanical metamaterial fused deposition modeling
  seed: s013
  source: openalex
  worker: s013
  batch: 4
---

# Monolithic push-to-grip metamaterial actuator

Organism: none (machine-optimised single-piece lattice actuator, scored against a human pair of pliers as reference).

Structure. A single printed block of a triangular or amorphous beam lattice, typically a few hundred bonds (172 to 885 in the study), from which the optimiser keeps or deletes members so a pair of input nodes and a pair of output nodes are linked by a load path with no joints, pins or assembly.

Function. Press one face and the opposite face moves in a chosen direction, or two jaws close symmetrically on an object. For this library it turns the host jaw's simple closing stroke into a routed motion, such as a lateral advance for a scraper lip or a symmetric grip on a cleaning head, inside one printed part.

Mechanism. Efficiency is raised by Monte Carlo removal and reinsertion of beams against a discrete-element model, so the surviving network deforms collectively rather than hinging at a few pivots, and the stress maps show broad internal stress in machine designs against concentrated pivot stress in human ones. The response is nonlinear by design: at small input displacement the amorphous lattice is compression-dominated and beats the triangular one, then local buckling switches it to bending-dominated so a small push yields a large output displacement. Under force input the output saturates at high load stiffness, and above the tested input force the machine design loses efficiency to buckling.

Scale: organism 25 to 60 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- single-piece optimised orthogonal and anti-parallel actuators, shown as 3D printed realisations beside the simulations, filament and process not named in the accessible text, Bonfanti 2020

References:
- Automatic design of mechanical metamaterial actuators (2020), doi:10.1038/s41467-020-17947-2
- Fused Filament Fabrication of cellular, lattice and porous mechanical metamaterials: a review (2023), doi:10.1080/17452759.2023.2224300

Notes. bio_scale_mm carries the printed device size because the organism is none: the optimised realisations are drawn on millimetre axes spanning roughly 25 to 60 mm, so a 30-70 mm brick is the same class of part and needs no rescaling. NO FDM CLAIM: the accessible text says 3D printing and 3D printed realisations without naming a process or filament, so the print sits in other_print_evidence. The 2023 FFF review is attached only as evidence that cellular lattices of hundreds of struts are routinely made by fused filament and that topology governs their effective properties; it is not a mechanism source. The gripping case is simulated, not printed and measured, so 22 versus 50 percent is a model result and the printed parts are the displacement actuators. No snap force, snap time or energy barrier appears in this source, which is why it is carded under motion routing rather than under the snap-ribbon measurement target. OVERLAP: no existing brick routes jaw motion inside one printed body; the closest are coupler and dxl_joint, both of which need assembly and a servo, so this is a new option and not a restatement. Doubt: an optimised lattice is an opaque geometry, so print orientation rather than the CAD will decide which struts survive and therefore the input-output direction.
