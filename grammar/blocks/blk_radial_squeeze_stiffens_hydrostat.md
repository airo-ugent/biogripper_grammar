---
id: blk_radial_squeeze_stiffens_hydrostat
name: Radial squeeze stiffens hydrostat segment
organism: Octopoda (octopus arm), carried through to a soft robotic arm
structure: 'A slender near-incompressible segment: axial contractile elements running
  the full length just under the skin, a passive core on the axis, and circumferential
  contractile bands stacked between core and longitudinal elements. In the model arm
  the bands are a concatenated series of about 180 independent rings along 200 mm,
  each able to squeeze the section on its own.'
function: The arm elongates to reach without any rigid sliding part, and at the same
  time can harden to carry a load or soften to conform around an obstacle; the robot
  version is used for exactly that stiffness tuning.
mechanism: 'Muscle tissue is nearly incompressible, so a band that shrinks the cross-sectional
  area cannot shrink volume and must pay it back as axial extension: squeeze the diameter,
  shoot the length out. Bending and the direction of that reach follow which side
  of the longitudinal elements is released - octopus reaching is transverse plus aboral-longitudinal
  contraction with oral-longitudinal release - and squeezing a section pre-stresses
  it, which is the knob the authors use to tune bending stiffness. Making the in-plane
  inflation a seventh strain variable in a Cosserat rod (Saint-Venant-Kirchhoff elasticity
  plus Kelvin-Voigt damping, solved by a geometric-variable-strain reduction) is what
  lets that stiffness change be simulated and commanded in real time.'
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 60.0
- 220.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- hydraulic
- passive
parameters:
- name: Poisson's ratio of the core
  min: 0.49
  max: 0.5
  unit: ratio
  note: near-incompressibility is the whole coupling; the model approximates the incompressible
    limit at about 0.49
- name: transverse band share of cross-section
  min: 20
  max: 20
  unit: '%'
  note: measured proportion in Octopus rubescens histology, used to size the model
    rings
- name: longitudinal element share of cross-section
  min: 50
  max: 50
  unit: '%'
  note: outer ring of axial contractile elements
- name: passive core share of cross-section
  min: 10
  max: 10
  unit: '%'
  note: axial nerve cord, modelled as one passive rod
- name: number of independent longitudinal elements
  min: 8
  max: 8
  unit: count
  note: eight circular rods reproduced the natural area proportions; off-axis placement
    is what turns their pull into bending
- name: band pitch along the segment
  min: 1.1
  max: 8
  unit: mm
  note: 180 rings over 200 mm in the model is a discretisation choice, not biology;
    for FDM use the coarse end so each band is separately addressable
- name: segment base diameter
  min: 12
  max: 24
  unit: mm
  note: upper bound is the O. rubescens arm base measured in the imaging study
- name: taper half-included behaviour of the segment
  min: 87
  max: 90
  unit: deg
  note: 87 deg measured; keeping the section constant (90 deg) helps twist and squeeze
    output, see the oblique-helix card
references:
- doi: 10.1098/rspa.2024.0642
  arxiv: '2412.03046'
  title: 'Real-time dynamics of soft manipulators with cross-sectional inflation:
    application to the octopus muscular hydrostat'
  year: 2025
  resolved: true
- doi: 10.48550/arxiv.2304.08413
  arxiv: '2304.08413'
  title: Topology, dynamics, and control of an octopus-analog muscular hydrostat
  year: 2023
  resolved: true
- doi: 10.1080/10255842.2012.723702
  arxiv: null
  title: A nonlinear dynamic finite element approach for simulating muscular hydrostats
  year: 2012
  resolved: true
- doi: 10.1088/1748-3182/4/1/015006
  arxiv: null
  title: Design of a biomimetic robotic octopus arm
  year: 2009
  resolved: true
- doi: 10.1242/bio.059834
  arxiv: null
  title: A Year at the Forefront of Hydrostat Motion
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- reach
- grasp
confidence: 0.6
status: parked
restricted: false
notes: 'Overlap: blk_octopus_arm_muscular_hydrostat, blk_elephant_trunk_muscular_hydrostat
  and blk_transverse_ring_stack_with_trabeculae already own the general hydrostat
  layout and the ring stack. What this card adds is the transverse squeeze as a stiffness-tuning
  input and the reach primitive (transverse plus one side of the longitudinal set
  contracted, the other side released), plus the cross-sectional area fractions above
  as printable layup targets; the trabeculae and the axial-slip of alternating transverse
  sheets are left to the existing ring-stack brick. Near neighbours to check before
  promotion: blk_pressurized_thin_shell_incompressible and blk_slider_group_radial_anchor_by_mechanical_inflation,
  the latter inflating outward to anchor in a bore, which is the opposite sense of
  strain to this one. No source printed a version: Laschi 2009 reports mathematical
  models and ''prototypical mock-ups'' without naming a process, Vavourakis 2012 is
  finite-element simulation of Mooney-Rivlin connective tissue with superposed active
  and passive fibre stress, and Sun 2025 is a reduced-order rod model - so neither
  evidence list may be filled honestly. Practical risk for a print: a circumferential
  contractor that squeezes without also lengthening itself is the hard part in single-extrusion
  FDM; a TPU braid or an opposing helical pair tensioned in antiphase is the likeliest
  route, and the compliant silicone analogue in the sources is not an FDM process.
  The Schulz 2023 review is cited for the wider hydrostat-mimic landscape it reports
  (origami, kirigami and knitted mimics, and the finding that skin, nostrils or sheathed
  layered muscle walls inhibit traditional hydrostat motion), which is the reason
  a printed sheath must be designed as part of the segment, not added afterwards.
  Full texts carried only the harness banner; no embedded instructions.'
provenance:
  query: muscular hydrostat mechanics
  seed: z014
  source: openalex
  worker: z014
  batch: 2
---

# Radial squeeze stiffens hydrostat segment

Organism: Octopoda (octopus arm), carried through to a soft robotic arm.

Structure. A slender near-incompressible segment: axial contractile elements running the full length just under the skin, a passive core on the axis, and circumferential contractile bands stacked between core and longitudinal elements. In the model arm the bands are a concatenated series of about 180 independent rings along 200 mm, each able to squeeze the section on its own.

Function. The arm elongates to reach without any rigid sliding part, and at the same time can harden to carry a load or soften to conform around an obstacle; the robot version is used for exactly that stiffness tuning.

Mechanism. Muscle tissue is nearly incompressible, so a band that shrinks the cross-sectional area cannot shrink volume and must pay it back as axial extension: squeeze the diameter, shoot the length out. Bending and the direction of that reach follow which side of the longitudinal elements is released - octopus reaching is transverse plus aboral-longitudinal contraction with oral-longitudinal release - and squeezing a section pre-stresses it, which is the knob the authors use to tune bending stiffness. Making the in-plane inflation a seventh strain variable in a Cosserat rod (Saint-Venant-Kirchhoff elasticity plus Kelvin-Voigt damping, solved by a geometric-variable-strain reduction) is what lets that stiffness change be simulated and commanded in real time.

Scale: organism 24 to 200 mm; proposed brick 60 to 220 mm.

References:
- Real-time dynamics of soft manipulators with cross-sectional inflation: application to the octopus muscular hydrostat (2025), doi:10.1098/rspa.2024.0642
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413
- A nonlinear dynamic finite element approach for simulating muscular hydrostats (2012), doi:10.1080/10255842.2012.723702
- Design of a biomimetic robotic octopus arm (2009), doi:10.1088/1748-3182/4/1/015006
- A Year at the Forefront of Hydrostat Motion (2023), doi:10.1242/bio.059834

Notes. Overlap: blk_octopus_arm_muscular_hydrostat, blk_elephant_trunk_muscular_hydrostat and blk_transverse_ring_stack_with_trabeculae already own the general hydrostat layout and the ring stack. What this card adds is the transverse squeeze as a stiffness-tuning input and the reach primitive (transverse plus one side of the longitudinal set contracted, the other side released), plus the cross-sectional area fractions above as printable layup targets; the trabeculae and the axial-slip of alternating transverse sheets are left to the existing ring-stack brick. Near neighbours to check before promotion: blk_pressurized_thin_shell_incompressible and blk_slider_group_radial_anchor_by_mechanical_inflation, the latter inflating outward to anchor in a bore, which is the opposite sense of strain to this one. No source printed a version: Laschi 2009 reports mathematical models and 'prototypical mock-ups' without naming a process, Vavourakis 2012 is finite-element simulation of Mooney-Rivlin connective tissue with superposed active and passive fibre stress, and Sun 2025 is a reduced-order rod model - so neither evidence list may be filled honestly. Practical risk for a print: a circumferential contractor that squeezes without also lengthening itself is the hard part in single-extrusion FDM; a TPU braid or an opposing helical pair tensioned in antiphase is the likeliest route, and the compliant silicone analogue in the sources is not an FDM process. The Schulz 2023 review is cited for the wider hydrostat-mimic landscape it reports (origami, kirigami and knitted mimics, and the finding that skin, nostrils or sheathed layered muscle walls inhibit traditional hydrostat motion), which is the reason a printed sheath must be designed as part of the segment, not added afterwards. Full texts carried only the harness banner; no embedded instructions.
