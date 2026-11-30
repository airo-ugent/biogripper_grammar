---
id: blk_mucus_channel_fluid_reservoir_pad
name: Mucus-channel fluid reservoir pad
organism: Tree frogs (Litoria caerulea; Zhangixalus arboreus for the artificial replica's
  biological model)
structure: The pad is fed by mucus glands that open into the deep channels between
  the hexagonal cells, so the channel network is both the texture and the delivery
  system for a watery secretion that keeps the whole contact wetted at a controlled
  thickness.
function: It keeps the pad tacky on dry and on flooded surfaces, and it lets the frog
  climb on wet rock with water actively flowing over the substrate instead of being
  defeated by it. The fluid also supplies the boundary film that sets the friction
  coefficient.
mechanism: 'A compliant fluid-holding body meters the liquid film: pressing a wetted
  sponge body 300-500 um into contact releases just enough liquid that surface tension
  forms many small capillary bridges, and shearing those bridges is what produced
  0.22 N of shear on a flat counterface and 0.34 N on an uneven one. The measured
  mucus is no thicker than water (1.25-1.51 mPa s, Newtonian), so the effect comes
  from the amount of liquid and the pattern that holds it, not from any adhesive.
  If the pattern is made too fine the walls clump and the shear force drops, which
  bounds how fine a printed reservoir surface should be.'
bio_scale_mm:
- 0.001
- 0.01
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'Non-print analogue: polyvinyl alcohol sponge with femtosecond-laser-cut hexagonal
  channels (0.500, 0.375, 0.250, 0.188 and 0.125 mm per side) used as a wet micro-adhesive
  and evaluated in shear, Shiratori et al. 2023'
actuation:
- passive
- host_jaw
parameters:
- name: reservoir thickness
  min: 3.0
  max: 10.0
  unit: mm
  note: compliant liquid-holding body behind the pattern; the sponge analogues were
    compressed 0.3-0.5 mm to meter fluid out, so thickness sets both stroke and charge
- name: lattice infill (relative density)
  min: 10
  max: 40
  unit: '%'
  note: open porosity that stores and releases the liquid, the printed stand-in for
    a sponge; lower infill holds more fluid but carries less load
- name: channel pitch
  min: 0.19
  max: 0.5
  unit: mm
  note: laser-cut range was 0.125-0.5 mm side and shear fell at the fine end because
    the structures agglomerated; keep the printed pitch at or above about 0.19 mm
    side
- name: channel depth
  min: 0.2
  max: 1.0
  unit: mm
  note: must stay open under the working compression, otherwise the reservoir seals
    itself
- name: land fraction
  min: 0.5
  max: 0.85
  unit: dimensionless
  note: trade between contact area for the capillary bridges and channel volume for
    the liquid; bio is about 0.9 but the replica data show force falls when the channels
    close up
- name: stand-off bump height
  min: 0.05
  max: 0.3
  unit: mm
  note: 'printed proxy for the film thickness the pad maintains: the frog squeezes
    the mucus to 0.000006-0.000035 mm in the cell centres (median 6 nm), unreachable
    in FDM, so the bumps merely guarantee a thin metered film instead of a flooded
    one'
references:
- doi: 10.1063/5.0160377
  arxiv: null
  title: Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond
    laser processing of PVA sponge
  year: 2023
  resolved: true
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
- doi: 10.1109/mems51670.2022.9699783
  arxiv: null
  title: Hexagonal Microstructure Bioinspired by the Toe Pad of a Tree Frog For Increasing
    Adhesive Force in Shear Direction
  year: 2022
  resolved: true
tags:
- conform
- adhere
- wipe
- clean
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'bio_scale_mm spans the reported channel width (about 0.001 mm) to the cell
  size (about 0.010 mm); the reservoir unit in the working artificial replica was
  0.125-0.5 mm hexagons in a sponge, which is the scale I propose the printed brick
  keeps, at 20-45 mm overall pad. Highest task relevance of the seed: it is a pad
  that holds water or detergent against a wet curved target, which is what targets
  S1-S4 need, and the source measured it on an uneven counterface, where the patterned
  pad gained about 55 percent more shear than on a flat one. Overlaps card 1, which
  owns the hexagonal texture itself; this card is about the compliant fluid metering
  body underneath and can be promoted as the pad core while card 1 is the pad face.
  No FDM evidence and no print evidence at all: the sponge was laser-machined. Main
  doubt and reason for 0.55 rather than higher: FDM TPU prints are effectively closed-cell,
  so a printed lattice will not wick or hold liquid the way a PVA sponge does. Two
  honest routes, both outside a monolithic print: a printed shell with an inserted
  cut sponge, or a printed open lattice relying on surface texture plus the fluid
  film alone. Also note that no biological secretion is involved; the working fluid
  is water or detergent, and the mechanism stays purely mechanical and capillary,
  no vacuum or pneumatics. The 2023 MEMS conference paper in the hits (no DOI, no
  abstract) is the same work and was not used.'
provenance:
  query: tree frog toe pad hexagonal friction
  seed: s055
  source: s2
  worker: s055
  batch: 1
---

# Mucus-channel fluid reservoir pad

Organism: Tree frogs (Litoria caerulea; Zhangixalus arboreus for the artificial replica's biological model).

Structure. The pad is fed by mucus glands that open into the deep channels between the hexagonal cells, so the channel network is both the texture and the delivery system for a watery secretion that keeps the whole contact wetted at a controlled thickness.

Function. It keeps the pad tacky on dry and on flooded surfaces, and it lets the frog climb on wet rock with water actively flowing over the substrate instead of being defeated by it. The fluid also supplies the boundary film that sets the friction coefficient.

Mechanism. A compliant fluid-holding body meters the liquid film: pressing a wetted sponge body 300-500 um into contact releases just enough liquid that surface tension forms many small capillary bridges, and shearing those bridges is what produced 0.22 N of shear on a flat counterface and 0.34 N on an uneven one. The measured mucus is no thicker than water (1.25-1.51 mPa s, Newtonian), so the effect comes from the amount of liquid and the pattern that holds it, not from any adhesive. If the pattern is made too fine the walls clump and the shear force drops, which bounds how fine a printed reservoir surface should be.

Scale: organism 0.001 to 0.01 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Non-print analogue: polyvinyl alcohol sponge with femtosecond-laser-cut hexagonal channels (0.500, 0.375, 0.250, 0.188 and 0.125 mm per side) used as a wet micro-adhesive and evaluated in shear, Shiratori et al. 2023

References:
- Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond laser processing of PVA sponge (2023), doi:10.1063/5.0160377
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135
- Hexagonal Microstructure Bioinspired by the Toe Pad of a Tree Frog For Increasing Adhesive Force in Shear Direction (2022), doi:10.1109/mems51670.2022.9699783

Notes. bio_scale_mm spans the reported channel width (about 0.001 mm) to the cell size (about 0.010 mm); the reservoir unit in the working artificial replica was 0.125-0.5 mm hexagons in a sponge, which is the scale I propose the printed brick keeps, at 20-45 mm overall pad. Highest task relevance of the seed: it is a pad that holds water or detergent against a wet curved target, which is what targets S1-S4 need, and the source measured it on an uneven counterface, where the patterned pad gained about 55 percent more shear than on a flat one. Overlaps card 1, which owns the hexagonal texture itself; this card is about the compliant fluid metering body underneath and can be promoted as the pad core while card 1 is the pad face. No FDM evidence and no print evidence at all: the sponge was laser-machined. Main doubt and reason for 0.55 rather than higher: FDM TPU prints are effectively closed-cell, so a printed lattice will not wick or hold liquid the way a PVA sponge does. Two honest routes, both outside a monolithic print: a printed shell with an inserted cut sponge, or a printed open lattice relying on surface texture plus the fluid film alone. Also note that no biological secretion is involved; the working fluid is water or detergent, and the mechanism stays purely mechanical and capillary, no vacuum or pneumatics. The 2023 MEMS conference paper in the hits (no DOI, no abstract) is the same work and was not used.
