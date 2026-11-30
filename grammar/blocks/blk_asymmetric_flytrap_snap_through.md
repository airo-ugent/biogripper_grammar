---
id: blk_asymmetric_flytrap_snap_through
name: Asymmetric flytrap snap-through hysteresis
organism: Dionaea muscipula (Venus flytrap), trap lobe curvature relative to the midrib
structure: Doubly curved lobes whose open and closed states differ in mean curvature
  and stored elastic energy, built from an inner epidermis, a near-neutral middle
  layer and an outer epidermis.
function: Gives an all-or-none closure that is fast and a reopening orders of magnitude
  slower, so a captured insect stays sealed with no holding energy.
mechanism: 'Closing and reopening reach the same snap-through from opposite sides
  of an asymmetric energy landscape: the shallower barrier snaps, the deeper one creeps,
  and the extra stored energy in the closed state is what makes reopening slow. Lobe
  slenderness (length over thickness) decides whether reopening is smooth outward
  bending or a second, small snap-through.'
bio_scale_mm:
- 30.0
- 45.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- host_jaw
parameters:
- name: closing_time_ms
  min: 100
  max: 500
  unit: ms
  note: biological snap closure, measured at 500 fps
- name: reopening_time_h
  min: 28
  max: 31
  unit: h
  note: 'median: ~28 h normal traps, ~31 h larger traps; days after a feed'
- name: trap_length_mm
  min: 30
  max: 45
  unit: mm
  note: up to 30 mm reopen smoothly; up to 45 mm can add a snap on opening
- name: wall_taper_ratio
  min: 1.0
  max: 1.44
  unit: '-'
  note: base/tip wall ratio; the FDM lobe card uses 1.30/0.90 = 1.44
- name: inner_layer_strain_fraction
  min: 0
  max: 0.2
  unit: '-'
  note: 'best three-layer fit: inner epidermis contracts by 20% of the outer expansion'
- name: slenderness_length_over_thickness
  min: null
  max: null
  unit: '-'
  note: governs smooth versus snapping reopening; dependency stated, values not given
references:
- doi: 10.1038/s41598-024-82156-6
  arxiv: null
  title: Asymmetric-bifurcation snapping, all-or-none motion of Venus flytrap
  year: 2025
  resolved: true
- doi: 10.1007/978-3-032-07448-5_16
  arxiv: null
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    It to a 3D-Printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
tags:
- lock
- capture
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: second facet of tip_bistable (flytrap snap), kept separate because
  the transferable rule is the asymmetry of the two barriers, not the lobe shape.
  Zeng 2025 is abstract only (no full text supplied): 500 fps 3D laser profiling of
  open/closed lobe mean-curvature differences, and analysis of lobe length, width,
  height and thickness against closing time; the quantitative curves are in figures
  I could not read, and no energy-barrier value is given. Wermelink 2025 supplies
  the reopening numbers (28 h / 31 h medians, 30 mm and 45 mm thresholds, slenderness
  switch) and the 20% inner-layer contraction from the finite-element fit. No source
  printed an intentionally asymmetric-barrier lobe, so both evidence lists are empty;
  the natural carrier is the FDM TPE lobe of card 1, tuned by one-sided wall thickening
  or a one-sided rib. For a cleaning gripper this is the knob for fast capture with
  slow gentle release, or a latch that resists back-drive when a scraper edge is pushed
  into a surface.'
provenance:
  query: Venus flytrap inspired 3D printed gripper
  seed: c029
  source: openalex
  worker: c029
  batch: 4
---

# Asymmetric flytrap snap-through hysteresis

Organism: Dionaea muscipula (Venus flytrap), trap lobe curvature relative to the midrib.

Structure. Doubly curved lobes whose open and closed states differ in mean curvature and stored elastic energy, built from an inner epidermis, a near-neutral middle layer and an outer epidermis.

Function. Gives an all-or-none closure that is fast and a reopening orders of magnitude slower, so a captured insect stays sealed with no holding energy.

Mechanism. Closing and reopening reach the same snap-through from opposite sides of an asymmetric energy landscape: the shallower barrier snaps, the deeper one creeps, and the extra stored energy in the closed state is what makes reopening slow. Lobe slenderness (length over thickness) decides whether reopening is smooth outward bending or a second, small snap-through.

Scale: organism 30 to 45 mm; proposed brick 40 to 90 mm.

References:
- Asymmetric-bifurcation snapping, all-or-none motion of Venus flytrap (2025), doi:10.1038/s41598-024-82156-6
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring It to a 3D-Printed Bistable Soft Robotic Demonstrator (2025), doi:10.1007/978-3-032-07448-5_16

Notes. OVERLAP: second facet of tip_bistable (flytrap snap), kept separate because the transferable rule is the asymmetry of the two barriers, not the lobe shape. Zeng 2025 is abstract only (no full text supplied): 500 fps 3D laser profiling of open/closed lobe mean-curvature differences, and analysis of lobe length, width, height and thickness against closing time; the quantitative curves are in figures I could not read, and no energy-barrier value is given. Wermelink 2025 supplies the reopening numbers (28 h / 31 h medians, 30 mm and 45 mm thresholds, slenderness switch) and the 20% inner-layer contraction from the finite-element fit. No source printed an intentionally asymmetric-barrier lobe, so both evidence lists are empty; the natural carrier is the FDM TPE lobe of card 1, tuned by one-sided wall thickening or a one-sided rib. For a cleaning gripper this is the knob for fast capture with slow gentle release, or a latch that resists back-drive when a scraper edge is pushed into a surface.
