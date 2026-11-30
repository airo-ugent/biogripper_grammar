---
id: blk_mixed_translational_revolute_flexure_rcc
name: Mixed translational-revolute flexure RCC body
organism: none — engineered monolithic flexure body (no organism in seed s146)
structure: 'A single elastic body carrying the tool, connected to the flange by an
  array of flexure hinges of two kinds: translational hinges, which deflect sideways
  without a distinct pivot, and revolute hinges, which bend about a pivot line. Their
  layout comes from topology optimisation rather than from the standard RCC catalogue.'
function: It corrects position and angle error in a contact task with no sensors,
  no feedback and no elastomer. The printed prototype completed insertions at up to
  4 mm misalignment and 9° angular deviation while minimising contact force.
mechanism: Each hinge is soft in one mode and stiff in the others, so giving lateral
  translation and tilt separate paths built from the two hinge types lets their stiffnesses
  be tuned independently and places the remote centre near the tool tip where the
  surfaces meet. A simulation study of a flexure-based device built from a set of
  flexural hinges shows the lateral and angular misalignment it can actually manage
  depends on the friction coefficient of the contacting surfaces, so the pad's own
  friction is part of the compliance budget. Because the hinges are the body, travel
  is bounded by the material's strain rather than by a bonded pad interface.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 45.0
- 85.0
fdm_evidence: []
other_print_evidence:
- Compliant part of the RCC prototype 'manufactured through three-dimensional (3D)
  printing' — process and material not stated, Liu & Hung 2025
actuation:
- passive
parameters:
- name: lateral_travel_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: source reports successful insertion at up to 4 mm misalignment
- name: angular_travel_deg
  min: 1.0
  max: 9.0
  unit: deg
  note: source reports up to 9° angular deviation — larger than the shear-pad device's
    4°, at the cost of a different stiffness pattern
- name: hinge_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; sets hinge stiffness and the print resolution limit, so it is
    the main template knob
- name: hinge_count
  min: null
  max: null
  unit: null
  note: not reported; the abstract says only that translational and revolute hinge
    concepts are combined
- name: body_outer_diameter_mm
  min: 45.0
  max: 85.0
  unit: mm
  note: proposed print envelope; no dimensions reported
- name: contact_friction_coefficient
  min: 0.2
  max: 1.0
  unit: null
  note: proposed sweep, not a reported range — the simulation study shows manageable
    misalignment is a function of it, with a held microfibre cloth as the high end
- name: remote_centre_offset_mm
  min: null
  max: null
  unit: mm
  note: not reported; distance from the flange face to the intended compliance centre,
    which for wiping should sit at the pad's contact point
references:
- doi: 10.1115/1.4068756
  arxiv: null
  title: Topology Optimization of a Remote Center Compliance Device for Peg-in-Hole
    Assembly Operations
  year: 2025
  resolved: true
- doi: 10.1016/j.promfg.2017.07.121
  arxiv: null
  title: Virtual Prototyping of a Flexure-based RCC Device for Automated Assembly
  year: 2017
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Best fit for a one-piece printed brick: no bonding step, no elastomer, prints
  as a single part, and it is the only card here with a second independent reference.
  Directly sources the card-less `flexure` brick (registry biology ''none (compliant-mechanism
  hinge)'') at mount scale, and overlaps the `wrist`/`dxl_wrist` family as a passive
  alternative — recommend the curator treat all three cards as one proposed `rcc_mount`
  brick rather than three. Caveats: the abstract does not name which physical hinge
  shapes (blade, corner-filling, circular) implement the translational and revolute
  types, so my structure text unpacks the two terms only; the topology-optimised layout
  is not reproducible from the abstract and a template would hand-place the hinges.
  9° tilt across a 45-85 mm body puts high strain in the throats, so PLA is likely
  to yield and TPU 95A is the sensible first print. fdm_evidence empty: both sources
  say ''3D printing'' without naming a filament process, and I did not fetch the papers
  (no search or fetch available to this worker). Other title-only leads in this seed
  that could support a friction/torque-tuning variant but carry no abstract here:
  Sturges & Laowattana 1996 ''Design of an Orthogonal Compliance for Polygonal Peg
  Insertion'' (doi:10.1115/1.2826840), Ciblak & Lipkin 1996 ''Remote Center of Compliance
  Reconsidered'', Sethi 2015 ''Design and Development of Instrumented Remote Centre
  Compliance'', Hartisch & Haninger 2021 ''Co-design of Environmental Compliance for
  High-speed Contact Tasks''.'
provenance:
  query: remote center compliance device design
  seed: s146
  source: s2
  worker: s146
  batch: 1
---

# Mixed translational-revolute flexure RCC body

Organism: none — engineered monolithic flexure body (no organism in seed s146).

Structure. A single elastic body carrying the tool, connected to the flange by an array of flexure hinges of two kinds: translational hinges, which deflect sideways without a distinct pivot, and revolute hinges, which bend about a pivot line. Their layout comes from topology optimisation rather than from the standard RCC catalogue.

Function. It corrects position and angle error in a contact task with no sensors, no feedback and no elastomer. The printed prototype completed insertions at up to 4 mm misalignment and 9° angular deviation while minimising contact force.

Mechanism. Each hinge is soft in one mode and stiff in the others, so giving lateral translation and tilt separate paths built from the two hinge types lets their stiffnesses be tuned independently and places the remote centre near the tool tip where the surfaces meet. A simulation study of a flexure-based device built from a set of flexural hinges shows the lateral and angular misalignment it can actually manage depends on the friction coefficient of the contacting surfaces, so the pad's own friction is part of the compliance budget. Because the hinges are the body, travel is bounded by the material's strain rather than by a bonded pad interface.

Scale: organism 0 to 0 mm; proposed brick 45 to 85 mm.

Other print evidence (not FDM):
- Compliant part of the RCC prototype 'manufactured through three-dimensional (3D) printing' — process and material not stated, Liu & Hung 2025

References:
- Topology Optimization of a Remote Center Compliance Device for Peg-in-Hole Assembly Operations (2025), doi:10.1115/1.4068756
- Virtual Prototyping of a Flexure-based RCC Device for Automated Assembly (2017), doi:10.1016/j.promfg.2017.07.121

Notes. Best fit for a one-piece printed brick: no bonding step, no elastomer, prints as a single part, and it is the only card here with a second independent reference. Directly sources the card-less `flexure` brick (registry biology 'none (compliant-mechanism hinge)') at mount scale, and overlaps the `wrist`/`dxl_wrist` family as a passive alternative — recommend the curator treat all three cards as one proposed `rcc_mount` brick rather than three. Caveats: the abstract does not name which physical hinge shapes (blade, corner-filling, circular) implement the translational and revolute types, so my structure text unpacks the two terms only; the topology-optimised layout is not reproducible from the abstract and a template would hand-place the hinges. 9° tilt across a 45-85 mm body puts high strain in the throats, so PLA is likely to yield and TPU 95A is the sensible first print. fdm_evidence empty: both sources say '3D printing' without naming a filament process, and I did not fetch the papers (no search or fetch available to this worker). Other title-only leads in this seed that could support a friction/torque-tuning variant but carry no abstract here: Sturges & Laowattana 1996 'Design of an Orthogonal Compliance for Polygonal Peg Insertion' (doi:10.1115/1.2826840), Ciblak & Lipkin 1996 'Remote Center of Compliance Reconsidered', Sethi 2015 'Design and Development of Instrumented Remote Centre Compliance', Hartisch & Haninger 2021 'Co-design of Environmental Compliance for High-speed Contact Tasks'.
