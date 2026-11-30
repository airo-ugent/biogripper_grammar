---
id: blk_shark_riblet_ridge_cross_section_glide
name: Shark riblet ridge cross-section glide
organism: Selachimorpha (sharks), dermal denticle crown ridges; riblet analogues on
  swimwear
structure: 'The usable unit is not the whole tooth but the profile of a single crown
  ridge run long: blade (thin isosceles), sawtooth (right-angled) and scalloped (rounded)
  section, laid in rows with a pitch smaller than the turbulent eddies above them.'
function: Choosingly reduces the resistance a surface meets when it moves through
  or over a fluid film, which for the animal means less effort cruising and, for a
  wiping pad, means the hand moves the tool with less push while fluid stays between
  the faces.
mechanism: 'Ridges forbid spanwise motion of near-wall eddies, so the turbulent shear
  stress is paid over the ridge tops only and the viscous sublayer thickens; the optimum
  is a non-dimensional spacing of about 15-20 wall units. Section shape sets the trade-off:
  blade ribs gave the largest reduction, about 9.9 per cent, but no durability, while
  a scalloped rib settled at about 6.5 per cent and survives use; sawtooth sits between.
  Height near half the pitch, and 1.0 mm on a 0.1 mm pitch, performed best in these
  sources.'
bio_scale_mm:
- 0.151
- 0.1645
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: riblet_section
  min: null
  max: null
  unit: null
  note: blade, sawtooth, scalloped; durability rises as the tip is rounded, Gunawardhane
    2025
- name: blade_riblet_reduction
  min: 9.9
  max: 9.9
  unit: percent_drag_reduction
  note: Highest of the three sections, described as lacking long-term durability,
    Gunawardhane 2025
- name: scalloped_riblet_reduction
  min: 6.5
  max: 6.5
  unit: percent_drag_reduction
  note: Called the best reduction-versus-durability compromise, Gunawardhane 2025
- name: riblet_height
  min: 0.5
  max: 2.0
  unit: mm
  note: 0.5 and 1.0 mm kept the flow laminar, 1.5 mm disturbed it, 2.0 mm woke a wake,
    Gunawardhane 2025
- name: riblet_length
  min: 0.8
  max: 1.2
  unit: mm
  note: 1.0 mm optimal in a non-aligned layout, Gunawardhane 2025
- name: height_over_pitch
  min: 0.4
  max: 0.5
  unit: ratio
  note: Stated as ridge height about half the spacing between ridges, Gunawardhane
    2025
- name: non_dim_spacing
  min: 15
  max: 20
  unit: wall_units
  note: s+ window for the 30 per cent skin-friction case, Osman 2026
references:
- doi: 10.31705/ters2025.7
  arxiv: null
  title: Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction
  year: 2025
  resolved: true
- doi: 10.1063/5.0301233
  arxiv: null
  title: Experimental study of a zero-pressure-gradient turbulent boundary layer over
    a bioinspired surface with 3D-printed shark scales
  year: 2026
  resolved: true
tags:
- wipe
- scrape
- conform
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Split from card 1 on purpose: card 1 is a discrete backward-raked tooth field
  (anisotropic grip), this one is a continuous ribbed profile whose whole value is
  a low-friction glide face plus a durability ranking. Closest existing bricks are
  blk_fingertip_friction_ridge_grip_skin_2 and blk_friction_ridge_tactile_vibration_skin
  (ridges that raise friction) and the drainage/retention pads blk_elongated_hexagonal_wet_drainage_pockets
  and blk_tree_frog_hexagonal_drainage_pad; this seed contributes the section-shape
  trade-off, which no existing brick carries. No print evidence at all for the riblet
  section itself, hence an empty other_print_evidence. Confidence 0.45 because the
  reported optimum pitch of 0.1 mm is below FDM capability: the brick must print a
  magnified riblet (about 1 mm high on 2 mm pitch) and the fluid design rule then
  no longer transfers directly, so what is reproducible is the shape ordering, not
  the percentages. Class requirement of FDM evidence is NOT met.'
provenance:
  query: printed shark skin denticles friction
  seed: g033
  source: s2
  worker: g033
  batch: 3
---

# Shark riblet ridge cross-section glide

Organism: Selachimorpha (sharks), dermal denticle crown ridges; riblet analogues on swimwear.

Structure. The usable unit is not the whole tooth but the profile of a single crown ridge run long: blade (thin isosceles), sawtooth (right-angled) and scalloped (rounded) section, laid in rows with a pitch smaller than the turbulent eddies above them.

Function. Choosingly reduces the resistance a surface meets when it moves through or over a fluid film, which for the animal means less effort cruising and, for a wiping pad, means the hand moves the tool with less push while fluid stays between the faces.

Mechanism. Ridges forbid spanwise motion of near-wall eddies, so the turbulent shear stress is paid over the ridge tops only and the viscous sublayer thickens; the optimum is a non-dimensional spacing of about 15-20 wall units. Section shape sets the trade-off: blade ribs gave the largest reduction, about 9.9 per cent, but no durability, while a scalloped rib settled at about 6.5 per cent and survives use; sawtooth sits between. Height near half the pitch, and 1.0 mm on a 0.1 mm pitch, performed best in these sources.

Scale: organism 0.151 to 0.1645 mm; proposed brick 30 to 70 mm.

References:
- Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction (2025), doi:10.31705/ters2025.7
- Experimental study of a zero-pressure-gradient turbulent boundary layer over a bioinspired surface with 3D-printed shark scales (2026), doi:10.1063/5.0301233

Notes. Split from card 1 on purpose: card 1 is a discrete backward-raked tooth field (anisotropic grip), this one is a continuous ribbed profile whose whole value is a low-friction glide face plus a durability ranking. Closest existing bricks are blk_fingertip_friction_ridge_grip_skin_2 and blk_friction_ridge_tactile_vibration_skin (ridges that raise friction) and the drainage/retention pads blk_elongated_hexagonal_wet_drainage_pockets and blk_tree_frog_hexagonal_drainage_pad; this seed contributes the section-shape trade-off, which no existing brick carries. No print evidence at all for the riblet section itself, hence an empty other_print_evidence. Confidence 0.45 because the reported optimum pitch of 0.1 mm is below FDM capability: the brick must print a magnified riblet (about 1 mm high on 2 mm pitch) and the fluid design rule then no longer transfers directly, so what is reproducible is the shape ordering, not the percentages. Class requirement of FDM evidence is NOT met.
