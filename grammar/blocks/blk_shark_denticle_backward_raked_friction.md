---
id: blk_shark_denticle_backward_raked_friction
name: Shark denticle backward-raked friction skin
organism: Selachimorpha (sharks); Isurus oxyrinchus (shortfin mako) as the sized case
structure: Fields of tiny overlapping tooth-like scales set into the dermis, each
  a crown carrying three to seven longitudinal ridges on a buried trunk, tipped back
  along the body axis. Density reaches about 119-125 crowns per square millimetre
  on the mako abdomen, and crown morphology changes region to region.
function: Gives the animal a surface that is easy for water to pass over yet catching
  and abrasive when rubbed the other way, so it damps near-wall turbulence while swimming
  and resists scraping against substrate, prey and parasites.
mechanism: 'Each backward-inclined crown presents a shallow face to the easy direction
  and a raked ledge to the resisting one, so an array of them behaves like a low-amplitude
  ratchet; the crown ridges additionally split the boundary layer into streamwise
  vortices, thicken the viscous sublayer and damp Reynolds shear stress. Compactness
  matters more than height: printed 2 mm scales spaced at 0.75 of their width reduced
  skin friction by up to 30 per cent, and staggered non-aligned rows beat aligned
  rows by 13.83 versus 8.25 per cent.'
bio_scale_mm:
- 0.1573
- 0.8993
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Sharkskin-inspired scaled surfaces, six configurations with 2 and 4 mm scales varying
  spacing, packing compactness and tip geometry, three-dimensional printed (process
  not stated), Osman Xu Huang 2026
- Silicone rubber films carrying real denticle geometry, cast from 3D-printed moulds
  built from denticle microscopy data and bonded to an airfoil, printer process not
  stated, Yasuda et al. 2019
actuation:
- passive
- host_jaw
parameters:
- name: denticle_crown_length
  min: 0.1573
  max: 0.8993
  unit: mm
  note: Natural range across species, as tabulated in Gunawardhane 2025; sub-millimetre
    crowns are below FDM resolution, so a brick prints a magnified field
- name: crown_areal_density
  min: 118.8
  max: 125.35
  unit: per_mm2
  note: Mako tail abdomen and flank, Gunawardhane 2025; that paper's flank length
    reads 17.11 um against a 98.88 um width, which looks mis-printed, so only the
    widths and densities are trusted
- name: printed_tooth_height
  min: 1.0
  max: 4.0
  unit: mm
  note: 1.0 mm optimal in the CFD plus tow-test pair (Gunawardhane 2025); Osman 2026
    used and preferred 2 mm and tested 4 mm. Above about 2.1 mm the fluid benefit
    disappears
- name: tooth_pitch_over_width
  min: 0.75
  max: 1.0
  unit: ratio
  note: d = 0.75W fully compacted and d = W semi-compacted in Osman 2026; compact
    packing carried the 30 per cent friction reduction
- name: row_offset_layout
  min: 8.25
  max: 13.83
  unit: percent_drag_reduction
  note: Aligned versus staggered non-aligned rows on the same cylinder, Gunawardhane
    2025
- name: crown_ridge_count
  min: 3
  max: 7
  unit: count
  note: Three, five and seven ridge crowns simulated; seven gave the steadiest vectors,
    Gunawardhane 2025
- name: inter_tooth_spacing
  min: 0.1
  max: 0.3
  unit: mm
  note: 13.83, 12.23 and 12.05 per cent reduction for 0.1, 0.2 and 0.3 mm; the tight
    setting was called hard to print, which is exactly the FDM limit to design around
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
- doi: 10.1088/1748-3190/ad5c25
  arxiv: null
  title: Characterization of shark skin properties and biomimetic replication
  year: 2024
  resolved: true
- doi: 10.1149/2.0461909jes
  arxiv: null
  title: 'Manufacturing of Biomimetic Silicone Rubber Films for Experimental Fluid
    Mechanics: 3D Printed Shark Skin Molds'
  year: 2019
  resolved: true
tags:
- wipe
- scrape
- brush
- conform
- clean
confidence: 0.62
status: parked
restricted: false
notes: 'Overlaps blk_snake_scale and blk_caterpillar_asymmetric_friction_foot (both
  give directional friction from raked asperities) and blk_snake_overlapping_flake_low_friction;
  it is new because the asperities are moulded ridged crowns on a fish rather than
  keratin scales or larval feet, and because these sources supply a printed geometry
  table the snake bricks lack. Also overlaps blk_spinule_friction_on_shark_skin, where
  shark skin is the gripped surface instead of the brick face. print_scale_mm is our
  own choice: no source prints a gripper pad, so I sized it as a fingertip friction
  patch 25-60 mm carrying 1-4 mm teeth, and the tooth size itself comes from Osman''s
  2 mm and the textile paper''s 1 mm optimum. Confidence is geometry-limited rather
  than evidence-limited: a 0.1 mm pitch is beyond FDM in TPU, so a printed brick should
  keep 1-4 mm teeth at 0.75-1.0 pitch ratio. Class requirement of FDM evidence is
  NOT met by this seed.'
provenance:
  query: printed shark skin denticles friction
  seed: g033
  source: s2
  worker: g033
  batch: 3
---

# Shark denticle backward-raked friction skin

Organism: Selachimorpha (sharks); Isurus oxyrinchus (shortfin mako) as the sized case.

Structure. Fields of tiny overlapping tooth-like scales set into the dermis, each a crown carrying three to seven longitudinal ridges on a buried trunk, tipped back along the body axis. Density reaches about 119-125 crowns per square millimetre on the mako abdomen, and crown morphology changes region to region.

Function. Gives the animal a surface that is easy for water to pass over yet catching and abrasive when rubbed the other way, so it damps near-wall turbulence while swimming and resists scraping against substrate, prey and parasites.

Mechanism. Each backward-inclined crown presents a shallow face to the easy direction and a raked ledge to the resisting one, so an array of them behaves like a low-amplitude ratchet; the crown ridges additionally split the boundary layer into streamwise vortices, thicken the viscous sublayer and damp Reynolds shear stress. Compactness matters more than height: printed 2 mm scales spaced at 0.75 of their width reduced skin friction by up to 30 per cent, and staggered non-aligned rows beat aligned rows by 13.83 versus 8.25 per cent.

Scale: organism 0.1573 to 0.8993 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Sharkskin-inspired scaled surfaces, six configurations with 2 and 4 mm scales varying spacing, packing compactness and tip geometry, three-dimensional printed (process not stated), Osman Xu Huang 2026
- Silicone rubber films carrying real denticle geometry, cast from 3D-printed moulds built from denticle microscopy data and bonded to an airfoil, printer process not stated, Yasuda et al. 2019

References:
- Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction (2025), doi:10.31705/ters2025.7
- Experimental study of a zero-pressure-gradient turbulent boundary layer over a bioinspired surface with 3D-printed shark scales (2026), doi:10.1063/5.0301233
- Characterization of shark skin properties and biomimetic replication (2024), doi:10.1088/1748-3190/ad5c25
- Manufacturing of Biomimetic Silicone Rubber Films for Experimental Fluid Mechanics: 3D Printed Shark Skin Molds (2019), doi:10.1149/2.0461909jes

Notes. Overlaps blk_snake_scale and blk_caterpillar_asymmetric_friction_foot (both give directional friction from raked asperities) and blk_snake_overlapping_flake_low_friction; it is new because the asperities are moulded ridged crowns on a fish rather than keratin scales or larval feet, and because these sources supply a printed geometry table the snake bricks lack. Also overlaps blk_spinule_friction_on_shark_skin, where shark skin is the gripped surface instead of the brick face. print_scale_mm is our own choice: no source prints a gripper pad, so I sized it as a fingertip friction patch 25-60 mm carrying 1-4 mm teeth, and the tooth size itself comes from Osman's 2 mm and the textile paper's 1 mm optimum. Confidence is geometry-limited rather than evidence-limited: a 0.1 mm pitch is beyond FDM in TPU, so a printed brick should keep 1-4 mm teeth at 0.75-1.0 pitch ratio. Class requirement of FDM evidence is NOT met by this seed.
