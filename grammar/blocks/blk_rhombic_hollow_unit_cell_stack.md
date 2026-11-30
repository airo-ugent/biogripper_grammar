---
id: blk_rhombic_hollow_unit_cell_stack
name: Rhombic hollow unit-cell stack
organism: Hippocampus (seahorse tail); boxed hollow plate-stack analogue
structure: A seahorse tail is a stack of interlocking hollow plated segments that
  bends in two planes yet resists twist; the robotic analogue is a chain of hollow
  rhombic unit cells, each modelled as a parallel set of conjoined thin plates. The
  printed version has a 1.25 mm square cross-section and 3.75 mm wrist length, with
  three tendon channels spaced about the circumference plus a central channel for
  an integrated two-jaw gripper.
function: 'For the animal the plated box is armour that still flexes: it transmits
  muscle pull along the tail and resists crushing and torsion. In the printed wrist
  the same geometry delivers local high curvature, a radius of 2.1-2.3 mm and 90 deg
  of bend about each axis, at a scale where almost no other mechanism works.'
mechanism: Bending is elastic deformation of the thin plate walls, while torsion must
  shear those same wide, thin plates, so torsional stiffness is a byproduct of the
  thickness-to-width-to-length ratio rather than of extra material. Three tendons
  spaced evenly around the circumference, or two antagonistic pairs in the orthogonal
  axes in the characterisation build, are pulled from linear actuators to bend in
  any plane. The prismatic extruded cell is what makes the geometry printable, by
  two-photon polymerisation at the millimetre scale and, I propose, by FDM at 20-60
  mm.
bio_scale_mm:
- 3.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Tendon-driven continuum wrist with integrated gripper, semi-rigid IP-Q photoresin
  (E approx. 5 GPa, nu approx. 0.35), two-photon polymerisation on a Nanoscribe Photonic
  Pro GT, 25 um tungsten tendons capped with two-part silver epoxy. Kuntz et al. 2023
actuation:
- tendon
- passive
parameters:
- name: unit_cell_side_mm
  min: 1.25
  max: 20
  unit: mm
  note: source value is the printed mm-scale cell; upper bound is my scaled FDM brick
- name: stack_length_mm
  min: 3.75
  max: 45
  unit: mm
  note: 3.75 mm wrist over 5.47 mm total device in the source
- name: min_curvature_radius_mm
  min: 2.1
  max: 2.3
  unit: mm
  note: measured at the 1.25 mm cell; roughly 2 cell sides, so keep the ratio when
    scaling
- name: bend_angle_deg
  min: 90
  max: 90
  unit: deg
  note: achieved in all four directions; the 90 deg limit was imposed by the experiment,
    not by the structure
- name: bending_tendon_count
  min: 3
  max: 4
  unit: count
  note: three evenly spaced gives any-plane bending, four gives two antagonistic orthogonal
    pairs
- name: wall_thickness_to_width_ratio
  min: null
  max: null
  unit: null
  note: the stated source of torsional stiffness; not dimensioned in the text, and
    the knob a template must sweep
- name: tendon_channel_diameter_mm
  min: 0.025
  max: 1.5
  unit: mm
  note: scales with cell side; friction in these channels is the reported hysteresis
    source
- name: central_gripper_channel
  min: 1
  max: 1
  unit: count
  note: one central tendon bends the simply supported ends of a centre plate to close
    two jaws
references:
- doi: null
  arxiv: '2302.07252'
  title: Toward a Millimeter-Scale Tendon-Driven Continuum Wrist with Integrated Gripper
    for Microsurgical Applications
  year: 2023
  resolved: true
tags:
- conform
- reach
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Deliberate overlap card: repeats the mechanism of brick `wrist` / `taper`
  and adds two things - printed evidence that a hollow rhombic/boxed unit-cell stack
  with three circumferential tendons bends 90 deg in any plane, and the design argument
  that torsional stiffness falls out of the plate thickness-to-width ratio. Honest
  caveats for the curator: this source does not mention seahorses at all, so the biological
  framing is mine, and the geometry is credited in the paper to Childs and Rucker
  2021 (Frontiers in Robotics and AI 8:629871), which I did not retrieve and therefore
  do not cite as a reference - that paper is the lead for whether the shape is itself
  bio-inspired. Only resin 2PP evidence, no FDM. Scaling risk: at 20+ mm an FDM version
  needs internally bridged hollow cells and the same channel friction will be worse
  in absolute terms.'
provenance:
  query: tendon-driven wrist
  seed: s149
  source: arxiv
  worker: s149
  batch: 1
---

# Rhombic hollow unit-cell stack

Organism: Hippocampus (seahorse tail); boxed hollow plate-stack analogue.

Structure. A seahorse tail is a stack of interlocking hollow plated segments that bends in two planes yet resists twist; the robotic analogue is a chain of hollow rhombic unit cells, each modelled as a parallel set of conjoined thin plates. The printed version has a 1.25 mm square cross-section and 3.75 mm wrist length, with three tendon channels spaced about the circumference plus a central channel for an integrated two-jaw gripper.

Function. For the animal the plated box is armour that still flexes: it transmits muscle pull along the tail and resists crushing and torsion. In the printed wrist the same geometry delivers local high curvature, a radius of 2.1-2.3 mm and 90 deg of bend about each axis, at a scale where almost no other mechanism works.

Mechanism. Bending is elastic deformation of the thin plate walls, while torsion must shear those same wide, thin plates, so torsional stiffness is a byproduct of the thickness-to-width-to-length ratio rather than of extra material. Three tendons spaced evenly around the circumference, or two antagonistic pairs in the orthogonal axes in the characterisation build, are pulled from linear actuators to bend in any plane. The prismatic extruded cell is what makes the geometry printable, by two-photon polymerisation at the millimetre scale and, I propose, by FDM at 20-60 mm.

Scale: organism 3 to 20 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Tendon-driven continuum wrist with integrated gripper, semi-rigid IP-Q photoresin (E approx. 5 GPa, nu approx. 0.35), two-photon polymerisation on a Nanoscribe Photonic Pro GT, 25 um tungsten tendons capped with two-part silver epoxy. Kuntz et al. 2023

References:
- Toward a Millimeter-Scale Tendon-Driven Continuum Wrist with Integrated Gripper for Microsurgical Applications (2023), arXiv:2302.07252

Notes. Deliberate overlap card: repeats the mechanism of brick `wrist` / `taper` and adds two things - printed evidence that a hollow rhombic/boxed unit-cell stack with three circumferential tendons bends 90 deg in any plane, and the design argument that torsional stiffness falls out of the plate thickness-to-width ratio. Honest caveats for the curator: this source does not mention seahorses at all, so the biological framing is mine, and the geometry is credited in the paper to Childs and Rucker 2021 (Frontiers in Robotics and AI 8:629871), which I did not retrieve and therefore do not cite as a reference - that paper is the lead for whether the shape is itself bio-inspired. Only resin 2PP evidence, no FDM. Scaling risk: at 20+ mm an FDM version needs internally bridged hollow cells and the same channel friction will be worse in absolute terms.
