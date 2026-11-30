---
id: blk_von_mises_truss_latched_by_a_shape
name: Von Mises truss latched by a shape-memory strip
organism: None (engineered bistable truss; the source names no organism)
structure: A two-bar bistable truss with a bracket for rigidity, printed compliant
  joints for the rotational degrees of freedom and flexible beams setting the boundary
  condition, with a thin symmetric pair of shape-memory-polymer strips mounted beneath
  the pin as the driver.
function: It is a linear actuator and force amplifier that deploys a structure from
  flat to a 3D load-carrying shape on a temperature change alone, then stays in that
  shape as a rigid static member with no power.
mechanism: The strip is heated past its glass transition, pre-strained by exactly
  the truss stroke, cooled to lock the strain in, and assembled; re-heating makes
  it recover and pushes the truss over its snap-through barrier. Past the trigger
  point both the strip and the released truss force act the same way, which is the
  amplification, and equilibrium sits just short of full stroke because the truss
  is asymmetric. On cooling the strip returns to its glassy state and stiffens the
  whole unit, so the deployed state carries load; a chain of strips of different thickness
  fires in sequence, thinnest first.
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Bistable truss members (rigid and compliant materials), microstructured compliant
  joints and shape-memory strips, printed as multi-material 3D-printed photopolymer
  parts with minimal support; the extracted text names the process only as multi-material
  3D printing and cites PolyJet for the shape-memory-resin route, Chen & Shea 2017
actuation:
- other
- passive
parameters:
- name: shape-memory strip thickness
  min: null
  max: null
  unit: mm
  note: the tuning knob for activation force and hence the activation-time sequence;
    the source's interval and step sizes were lost in extraction
- name: strip amplitude and geometry
  min: null
  max: null
  unit: mm
  note: parametric strip that can give either expansion or contraction
- name: stroke length
  min: null
  max: null
  unit: mm
  note: equals the bistable travel and must match the programmed pre-strain
- name: joint length and stiffness
  min: null
  max: null
  unit: mm
  note: the source states the truss activation force depends on joint length and stiffness;
    joints are printed in the flexible material with internal microstructure to grade
    them
- name: actuators in series
  min: 1
  max: 3
  unit: count
  note: three serially connected units are demonstrated; the shared pin doubles as
    the next frame, raising expansion ratio
- name: activation temperature
  min: null
  max: null
  unit: degC
  note: above the strip Tg; the rigid and compliant truss materials are chosen to
    have lower Tg (values lost in extraction) so they stay stable at activation
- name: deployment time in warm water
  min: null
  max: 3
  unit: min
  note: '''under three minutes'' for both synclastic and anticlastic structures'
- name: sustained load, deployed hot vs cooled
  min: null
  max: null
  unit: N
  note: two load cases are reported with the apex masses lost in extraction; the cooled
    case is stiffer because the glassy strip acts as a static member
references:
- doi: null
  arxiv: '1711.00452'
  title: An Autonomous Programmable Actuator and Shape Reconfigurable Structures using
    Bistability and Shape Memory Polymers
  year: 2017
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'No library overlap for the thermal half: the snap-through bricks (blk_impact_latched_bistable_arch_gripper,
  blk_vertebral_spine_snap_through_energy_amplifier, blk_fdm_small_scale_bistable_arch_latch)
  are all mechanically triggered, and this is the only hit in the seed where the state
  change is triggered by temperature, a distinct actuation route for a cleaning brick
  that must lock mid-cycle without wiring. It is also the clearest stiffness contrast
  in the seed (soft and switching while hot, rigid and load-bearing once cooled).
  bio_scale_mm mirrors print_scale_mm: no organism in the source. Residual risk: nothing
  here is filament - the printed evidence is multi-material photopolymer, and the
  process is not named beyond ''multi-material 3D printing'' in the extracted text
  - so reproducing the truss in PLA/PETG is my extrapolation while reproducing the
  strip is not FDM at all; confidence 0.5 reflects a printable truss plus a driver
  never printed in filament. actuation ''other'' is the heat trigger (hot air or warm
  water; the demo used submersion), where a gripper version would use an SMA wire
  or cartridge heater. No embedded instructions.'
provenance:
  query: printed bistable mechanism
  seed: j007
  source: arxiv
  worker: j007
  batch: 3
---

# Von Mises truss latched by a shape-memory strip

Organism: None (engineered bistable truss; the source names no organism).

Structure. A two-bar bistable truss with a bracket for rigidity, printed compliant joints for the rotational degrees of freedom and flexible beams setting the boundary condition, with a thin symmetric pair of shape-memory-polymer strips mounted beneath the pin as the driver.

Function. It is a linear actuator and force amplifier that deploys a structure from flat to a 3D load-carrying shape on a temperature change alone, then stays in that shape as a rigid static member with no power.

Mechanism. The strip is heated past its glass transition, pre-strained by exactly the truss stroke, cooled to lock the strain in, and assembled; re-heating makes it recover and pushes the truss over its snap-through barrier. Past the trigger point both the strip and the released truss force act the same way, which is the amplification, and equilibrium sits just short of full stroke because the truss is asymmetric. On cooling the strip returns to its glassy state and stiffens the whole unit, so the deployed state carries load; a chain of strips of different thickness fires in sequence, thinnest first.

Scale: organism 30 to 70 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Bistable truss members (rigid and compliant materials), microstructured compliant joints and shape-memory strips, printed as multi-material 3D-printed photopolymer parts with minimal support; the extracted text names the process only as multi-material 3D printing and cites PolyJet for the shape-memory-resin route, Chen & Shea 2017

References:
- An Autonomous Programmable Actuator and Shape Reconfigurable Structures using Bistability and Shape Memory Polymers (2017), arXiv:1711.00452

Notes. No library overlap for the thermal half: the snap-through bricks (blk_impact_latched_bistable_arch_gripper, blk_vertebral_spine_snap_through_energy_amplifier, blk_fdm_small_scale_bistable_arch_latch) are all mechanically triggered, and this is the only hit in the seed where the state change is triggered by temperature, a distinct actuation route for a cleaning brick that must lock mid-cycle without wiring. It is also the clearest stiffness contrast in the seed (soft and switching while hot, rigid and load-bearing once cooled). bio_scale_mm mirrors print_scale_mm: no organism in the source. Residual risk: nothing here is filament - the printed evidence is multi-material photopolymer, and the process is not named beyond 'multi-material 3D printing' in the extracted text - so reproducing the truss in PLA/PETG is my extrapolation while reproducing the strip is not FDM at all; confidence 0.5 reflects a printable truss plus a driver never printed in filament. actuation 'other' is the heat trigger (hot air or warm water; the demo used submersion), where a gripper version would use an SMA wire or cartridge heater. No embedded instructions.
