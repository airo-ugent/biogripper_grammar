---
id: blk_transverse_ring_stack_with_trabeculae
name: Transverse ring stack with trabeculae
organism: Octopus arm musculature (O. rubescens histology, O. vulgaris force-length
  data)
structure: Sheets of transverse muscle, each only two or three fibres thick, stacked
  along the arm with alternating orthogonal fibre directions and projecting thin muscular
  strips, the trabeculae, out through the surrounding longitudinal bundles to the
  outer connective-tissue wall, with a passive nerve cord taking about a tenth of
  the cross-section at the centre.
function: Squeezing the rings radially makes the arm longer and thinner at almost
  constant volume, and firing transverse and longitudinal muscle together makes it
  rigid enough to push and pry with, so the same organ extends, braces and recovers
  without any rigid part.
mechanism: The tissue is nearly incompressible, so radial compression has nowhere
  to go but axially, which is elongation. Because the sheets alternate fibre direction
  and can slip past one another, the squeeze stays transversely isotropic and confined
  to its own axial station instead of dragging the whole arm, which is what allows
  a localised bend or a local stiffening. The trabeculae fan the radial load across
  the full section so the longitudinal bundles are squeezed and not just the core,
  and co-activating both directions locks the volume and raises stiffness.
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- hydraulic
- passive
parameters:
- name: transverse ring pitch
  min: 1.1
  max: 1.1
  unit: mm
  note: 'Derived: 180 transverse rods over a 200 mm model arm. A printed version should
    open this to several mm or adjacent rings will not act independently.'
- name: transverse sheet thickness
  min: 2
  max: 3
  unit: fibres
  note: Sheets are two to three fibres thick and orthogonal-alternating, which lets
    them slide past each other; the FDM analogue is alternating infill direction between
    soft nodes.
- name: transverse-muscle area share
  min: 20
  max: 20
  unit: percent
  note: Part of the 10 / 50 / 20 / 20 nerve-cord, longitudinal, transverse, oblique
    budget.
- name: longitudinal-muscle area share
  min: 50
  max: 50
  unit: percent
  note: The half of the section that gets squeezed and that sets shortening force.
- name: tethers per ring to the outer wall
  min: 8
  max: 12
  unit: count
  note: Not stated numerically; inferred from the eight longitudinal bundles the trabeculae
    infiltrate. A printed ring stack needs at least that many radial bridges or it
    bulges between rings.
- name: working length range, longitudinal over transverse
  min: null
  max: null
  unit: ratio
  note: Tekinalp state longitudinal muscles operate over a much wider length range
    than transverse ones (Zullo force-length fits) but give no printable ratio; the
    design consequence is more allowable strain in the longitudinal equivalent than
    in the rings.
- name: co-activation stiffness gain
  min: null
  max: null
  unit: ratio
  note: Unquantified in the texts read. Mazzolai 2012 report matching the biological
    model in compliance, elongation and force with soft materials and actuators, again
    without a transferable number.
references:
- doi: 10.48550/arxiv.2304.08413
  arxiv: null
  title: Topology, dynamics, and control of an octopus-analog muscular hydrostat
  year: 2023
  resolved: true
- doi: 10.1038/s41598-020-77873-7
  arxiv: null
  title: Octopus arms exhibit exceptional flexibility
  year: 2020
  resolved: true
- doi: 10.1088/1748-3182/7/2/025005
  arxiv: null
  title: 'Soft-robotic arm inspired by the octopus: II. From artificial requirements
    to innovative technological solutions'
  year: 2012
  resolved: true
- doi: 10.1088/1748-3182/6/3/036002
  arxiv: null
  title: An octopus-bioinspired solution to movement and manipulation for soft robots
  year: 2011
  resolved: true
tags:
- stiffen
- grasp
- wrap
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: serves the same need as jamming_string (blk_beaded_string) but by
  constant-volume antagonism instead of fibrous jamming, and it is the enabler for
  the bend localisation in the first two cards, which is why its mechanism is transverse
  resistance to longitudinal compression. Lane Kennedy 2020 state the three biological
  rules plainly: elongation from transverse, shortening from longitudinal, stiffening
  from co-activation. Calisti 2011 (silicone arm with embedded cables doing push-based
  locomotion and grasping) and Mazzolai 2012 (requirements mapped to materials, mechanisms
  and actuators) are the engineering-side corroboration that a soft antagonistic stack
  can push against the world; neither is a print record. Print scale: a 30-80 mm stack
  of printed rings inside a TPU skin as one segment brick, sized to sit between a
  joint and a tip pad, chosen from gripper geometry rather than from the 200 mm animal
  arm. Doubt: alternating orthogonal infill is native to FDM, but the incompressible
  core must be a second material or a sealed fluid, hence hydraulic from the intramuscular-pressure
  model rather than from any printed build; tendon squeeze without a core is the fallback
  and loses the elongation half of the mechanism.'
provenance:
  query: octopus arm bending wrapping kinematics
  seed: s002
  source: openalex
  worker: s002
  batch: 1
---

# Transverse ring stack with trabeculae

Organism: Octopus arm musculature (O. rubescens histology, O. vulgaris force-length data).

Structure. Sheets of transverse muscle, each only two or three fibres thick, stacked along the arm with alternating orthogonal fibre directions and projecting thin muscular strips, the trabeculae, out through the surrounding longitudinal bundles to the outer connective-tissue wall, with a passive nerve cord taking about a tenth of the cross-section at the centre.

Function. Squeezing the rings radially makes the arm longer and thinner at almost constant volume, and firing transverse and longitudinal muscle together makes it rigid enough to push and pry with, so the same organ extends, braces and recovers without any rigid part.

Mechanism. The tissue is nearly incompressible, so radial compression has nowhere to go but axially, which is elongation. Because the sheets alternate fibre direction and can slip past one another, the squeeze stays transversely isotropic and confined to its own axial station instead of dragging the whole arm, which is what allows a localised bend or a local stiffening. The trabeculae fan the radial load across the full section so the longitudinal bundles are squeezed and not just the core, and co-activating both directions locks the volume and raises stiffness.

Scale: organism 24 to 200 mm; proposed brick 30 to 80 mm.

References:
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413
- Octopus arms exhibit exceptional flexibility (2020), doi:10.1038/s41598-020-77873-7
- Soft-robotic arm inspired by the octopus: II. From artificial requirements to innovative technological solutions (2012), doi:10.1088/1748-3182/7/2/025005
- An octopus-bioinspired solution to movement and manipulation for soft robots (2011), doi:10.1088/1748-3182/6/3/036002

Notes. OVERLAP: serves the same need as jamming_string (blk_beaded_string) but by constant-volume antagonism instead of fibrous jamming, and it is the enabler for the bend localisation in the first two cards, which is why its mechanism is transverse resistance to longitudinal compression. Lane Kennedy 2020 state the three biological rules plainly: elongation from transverse, shortening from longitudinal, stiffening from co-activation. Calisti 2011 (silicone arm with embedded cables doing push-based locomotion and grasping) and Mazzolai 2012 (requirements mapped to materials, mechanisms and actuators) are the engineering-side corroboration that a soft antagonistic stack can push against the world; neither is a print record. Print scale: a 30-80 mm stack of printed rings inside a TPU skin as one segment brick, sized to sit between a joint and a tip pad, chosen from gripper geometry rather than from the 200 mm animal arm. Doubt: alternating orthogonal infill is native to FDM, but the incompressible core must be a second material or a sealed fluid, hence hydraulic from the intramuscular-pressure model rather than from any printed build; tendon squeeze without a core is the fallback and loses the elongation half of the mechanism.
